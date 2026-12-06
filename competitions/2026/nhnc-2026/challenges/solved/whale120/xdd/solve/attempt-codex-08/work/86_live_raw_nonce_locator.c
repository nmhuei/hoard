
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
static struct ent ents[32768];
static __thread int guard;
static int log_fd = -2;
static unsigned long seq_no;
static void *folio_name_ptr;
static int folio_alloc_count;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX86_LOG");
    if (!path || !*path) path = "/tmp/codex86_rawnonce.log";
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

static int is_folio_caller(void *caller) {
    Dl_info info;
    memset(&info, 0, sizeof(info));
    if (caller) dladdr(caller, &info);
    return info.dli_fname && strstr(base_name(info.dli_fname), "folio.so");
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

static int is_hex(unsigned char c) {
    return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f');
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

static void dump_live_hex32(const char *phase) {
    if (!folio_name_ptr) return;
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr || ents[i].size < 32 || ents[i].size > 4096) continue;
        unsigned char *p = (unsigned char *)ents[i].ptr;
        size_t max = ents[i].size > 256 ? 256 : ents[i].size;
        for (size_t off = 0; off + 32 <= max; off++) {
            int ok = 1;
            for (size_t j = 0; j < 32; j++) {
                if (!is_hex(p[off + j])) {
                    ok = 0;
                    break;
                }
            }
            if (!ok) continue;
            if (off > 0 && is_hex(p[off - 1])) continue;
            if (off + 32 < max && is_hex(p[off + 32])) continue;
            char dump[129];
            size_t start = off >= 24 ? off - 24 : 0;
            size_t n = ents[i].size - start;
            if (n > 64) n = 64;
            hex_dump(dump, sizeof(dump), p + start, n);
            long block_delta = (long)((char *)ents[i].ptr - (char *)folio_name_ptr);
            long value_delta = (long)((char *)ents[i].ptr + off - (char *)folio_name_ptr);
            char text[40];
            memcpy(text, p + off, 32);
            text[32] = 0;
            char line[512];
            unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
            snprintf(
                line,
                sizeof(line),
                "seq=%lu pid=%ld kind=hex32 phase=%s ptr=%p size=%zu off=%zu folio=%p block_delta=%ld value_delta=%ld text=%s around=%s\n",
                seq,
                (long)getpid(),
                phase,
                ents[i].ptr,
                ents[i].size,
                off,
                folio_name_ptr,
                block_delta,
                value_delta,
                text,
                dump
            );
            write_line(line);
        }
    }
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
            if (folio_alloc_count == 0) {
                folio_name_ptr = ret;
                char line[256];
                unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
                snprintf(line, sizeof(line), "seq=%lu pid=%ld kind=folio_first size=%zu ret=%p\n", seq, (long)getpid(), size, ret);
                write_line(line);
                dump_live_hex32("first_folio");
            }
            folio_alloc_count++;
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
        map_del(ptr);
        guard = 0;
    }
    if (real_fn) real_fn(ptr);
}
