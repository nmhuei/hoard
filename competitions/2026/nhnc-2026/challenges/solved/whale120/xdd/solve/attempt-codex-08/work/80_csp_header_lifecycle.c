
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>

struct ent { void *ptr; size_t size; };
struct fake_sapi_header { char *header; size_t header_len; };

static struct ent ents[16384];
static __thread int guard;
static int log_fd = -2;
static unsigned long seq_no;
static void *folio_name_ptr;
static int folio_alloc_count;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX80_LOG");
    if (!path || !*path) path = "/tmp/codex80_cspheader.log";
    log_fd = syscall(SYS_open, path, O_WRONLY | O_CREAT | O_APPEND, 0666);
    return log_fd;
}

static void write_line(const char *line) {
    int fd = get_log_fd();
    if (fd >= 0 && line) syscall(SYS_write, fd, line, strlen(line));
}

static const char *base_name(const char *s) {
    if (!s) return "?";
    const char *p = strrchr(s, '/');
    return p ? p + 1 : s;
}

static void caller_info(void *caller, const char **file_out, const char **sym_out) {
    Dl_info info;
    memset(&info, 0, sizeof(info));
    if (caller) dladdr(caller, &info);
    *file_out = base_name(info.dli_fname);
    *sym_out = info.dli_sname ? info.dli_sname : "?";
}

static int is_folio_caller(void *caller) {
    const char *file = "?";
    const char *sym = "?";
    caller_info(caller, &file, &sym);
    (void)sym;
    return strstr(file, "folio.so") != NULL;
}

static void map_del(void *ptr) {
    if (!ptr) return;
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (ents[i].ptr == ptr) {
            ents[i].ptr = NULL;
            ents[i].size = 0;
            return;
        }
    }
}

static void map_set(void *ptr, size_t size) {
    if (!ptr) return;
    map_del(ptr);
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr) {
            ents[i].ptr = ptr;
            ents[i].size = size;
            return;
        }
    }
}

static int has_token(const unsigned char *p, size_t n) {
    if (!p || !n) return 0;
    if (memmem(p, n, "Content-Security-Policy", 23)) return 1;
    if (memmem(p, n, "script-src", 10)) return 1;
    if (memmem(p, n, "nonce-", 6)) return 1;
    if (memmem(p, n, "X-Content-Type-Options", 22)) return 1;
    return 0;
}

static void hex_dump(char *out, size_t outsz, const unsigned char *p, size_t n) {
    static const char hx[] = "0123456789abcdef";
    if (!outsz) return;
    if (!p || outsz < 3) {
        out[0] = 0;
        return;
    }
    size_t maxn = (outsz - 1) / 2;
    if (n > maxn) n = maxn;
    for (size_t i = 0; i < n; i++) {
        out[i * 2] = hx[p[i] >> 4];
        out[i * 2 + 1] = hx[p[i] & 15];
    }
    out[n * 2] = 0;
}

static void describe_block(void *p, char *out, size_t outsz) {
    if (!p) {
        snprintf(out, outsz, "none");
        return;
    }
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr || !ents[i].size) continue;
        char *lo = (char *)ents[i].ptr;
        char *hi = lo + ents[i].size;
        if ((char *)p >= lo && (char *)p < hi) {
            long block_delta = folio_name_ptr ? (long)(lo - (char *)folio_name_ptr) : 0;
            long ptr_delta = folio_name_ptr ? (long)((char *)p - (char *)folio_name_ptr) : 0;
            snprintf(out, outsz, "%p:%zu:%ld:%ld", ents[i].ptr, ents[i].size, block_delta, ptr_delta);
            return;
        }
    }
    snprintf(out, outsz, "unmapped");
}

static void log_csp_event(const char *kind, const void *p, size_t n, void *caller) {
    if (!p || !n) return;
    size_t scan = n < 2048 ? n : 2048;
    if (!has_token((const unsigned char *)p, scan)) return;
    const char *file = "?";
    const char *sym = "?";
    caller_info(caller, &file, &sym);
    char block[128];
    char hex[385];
    describe_block((void *)p, block, sizeof(block));
    size_t dumpn = scan < 192 ? scan : 192;
    hex_dump(hex, sizeof(hex), (const unsigned char *)p, dumpn);
    char line[1024];
    unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
    snprintf(
        line,
        sizeof(line),
        "seq=%lu pid=%ld kind=%s ptr=%p len=%zu folio=%p block=%s caller_file=%s caller_sym=%s hex=%s\n",
        seq,
        (long)getpid(),
        kind,
        p,
        n,
        folio_name_ptr,
        block,
        file,
        sym,
        hex
    );
    write_line(line);
}

void *_emalloc(size_t size) {
    static void *(*real_fn)(size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_emalloc");
    void *ret = real_fn ? real_fn(size) : NULL;
    if (!guard) {
        guard = 1;
        map_set(ret, size);
        if (is_folio_caller(__builtin_return_address(0))) {
            if (folio_alloc_count >= 3) {
                folio_alloc_count = 0;
                folio_name_ptr = NULL;
            }
            if (folio_alloc_count == 0) folio_name_ptr = ret;
            folio_alloc_count++;
            char line[256];
            unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
            snprintf(line, sizeof(line), "seq=%lu pid=%ld kind=folio_emalloc idx=%d size=%zu ret=%p\n", seq, (long)getpid(), folio_alloc_count, size, ret);
            write_line(line);
        }
        guard = 0;
    }
    return ret;
}

void *_erealloc(void *ptr, size_t size) {
    static void *(*real_fn)(void *, size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_erealloc");
    void *ret = real_fn ? real_fn(ptr, size) : NULL;
    if (!guard) {
        guard = 1;
        log_csp_event("erealloc_old", ptr, size < 4096 ? size : 4096, __builtin_return_address(0));
        map_del(ptr);
        map_set(ret, size);
        guard = 0;
    }
    return ret;
}

void _efree(void *ptr) {
    static void (*real_fn)(void *);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_efree");
    if (!guard) {
        guard = 1;
        size_t size = 0;
        for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
            if (ents[i].ptr == ptr) {
                size = ents[i].size;
                break;
            }
        }
        if (size) log_csp_event("efree", ptr, size, __builtin_return_address(0));
        map_del(ptr);
        guard = 0;
    }
    if (real_fn) real_fn(ptr);
}

char *_estrndup(const char *s, size_t length) {
    static char *(*real_fn)(const char *, size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_estrndup");
    char *ret = real_fn ? real_fn(s, length) : NULL;
    if (!guard) {
        guard = 1;
        if (ret) map_set(ret, length + 1);
        log_csp_event("estrndup_src", s, length, __builtin_return_address(0));
        log_csp_event("estrndup_dst", ret, length, __builtin_return_address(0));
        guard = 0;
    }
    return ret;
}

void *memcpy(void *dest, const void *src, size_t n) {
    static void *(*real_fn)(void *, const void *, size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "memcpy");
    void *ret = real_fn ? real_fn(dest, src, n) : dest;
    if (!guard && n > 0 && n <= 8192) {
        guard = 1;
        log_csp_event("memcpy_src", src, n, __builtin_return_address(0));
        log_csp_event("memcpy_dst", dest, n, __builtin_return_address(0));
        guard = 0;
    }
    return ret;
}

void *memmove(void *dest, const void *src, size_t n) {
    static void *(*real_fn)(void *, const void *, size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "memmove");
    void *ret = real_fn ? real_fn(dest, src, n) : dest;
    if (!guard && n > 0 && n <= 8192) {
        guard = 1;
        log_csp_event("memmove_src", src, n, __builtin_return_address(0));
        log_csp_event("memmove_dst", dest, n, __builtin_return_address(0));
        guard = 0;
    }
    return ret;
}

int sapi_header_op(int op, void *sapi_header) {
    static int (*real_fn)(int, void *);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "sapi_header_op");
    if (!guard && sapi_header) {
        guard = 1;
        struct fake_sapi_header *h = (struct fake_sapi_header *)sapi_header;
        if (h->header && h->header_len > 0 && h->header_len < 8192) {
            log_csp_event("sapi_header_op", h->header, h->header_len, __builtin_return_address(0));
        }
        guard = 0;
    }
    return real_fn ? real_fn(op, sapi_header) : 0;
}

int sapi_add_header_ex(char *header_line, size_t header_line_len, unsigned char duplicate, unsigned char replace) {
    static int (*real_fn)(char *, size_t, unsigned char, unsigned char);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "sapi_add_header_ex");
    if (!guard && header_line && header_line_len < 8192) {
        guard = 1;
        log_csp_event("sapi_add_header_ex", header_line, header_line_len, __builtin_return_address(0));
        guard = 0;
    }
    return real_fn ? real_fn(header_line, header_line_len, duplicate, replace) : 0;
}

int sapi_send_headers(void) {
    static int (*real_fn)(void);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "sapi_send_headers");
    if (!guard) {
        guard = 1;
        char line[256];
        unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
        snprintf(line, sizeof(line), "seq=%lu pid=%ld kind=sapi_send_headers folio=%p\n", seq, (long)getpid(), folio_name_ptr);
        write_line(line);
        guard = 0;
    }
    return real_fn ? real_fn() : 0;
}
