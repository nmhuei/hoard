
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>

struct ent { void *ptr; size_t size; unsigned long seq; };
static struct ent ents[8192];
static __thread int guard;
static int log_fd = -2;
static unsigned long seq_no;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX76_LOG");
    if (!path || !*path) path = "/tmp/codex76_dump.log";
    log_fd = syscall(SYS_open, path, O_WRONLY | O_CREAT | O_APPEND, 0666);
    return log_fd;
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

static size_t map_get(void *ptr) {
    if (!ptr) return 0;
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (ents[i].ptr == ptr) return ents[i].size;
    }
    return 0;
}

static void map_del(void *ptr) {
    if (!ptr) return;
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (ents[i].ptr == ptr) {
            ents[i].ptr = NULL;
            ents[i].size = 0;
            ents[i].seq = 0;
            return;
        }
    }
}

static void map_set(void *ptr, size_t size, unsigned long seq) {
    if (!ptr) return;
    map_del(ptr);
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr) {
            ents[i].ptr = ptr;
            ents[i].size = size;
            ents[i].seq = seq;
            return;
        }
    }
}

static void hex_dump(char *out, size_t outsz, const unsigned char *p, size_t n) {
    static const char hx[] = "0123456789abcdef";
    if (!p || outsz < 3) {
        if (outsz) out[0] = 0;
        return;
    }
    size_t maxn = (outsz - 1) / 2;
    if (n > maxn) n = maxn;
    for (size_t i = 0; i < n; i++) {
        out[i*2] = hx[p[i] >> 4];
        out[i*2 + 1] = hx[p[i] & 15];
    }
    out[n*2] = 0;
}

static void log_line(const char *func, size_t a, void *ret, void *p1, void *caller, const char *dump) {
    const char *file = "?";
    const char *sym = "?";
    caller_info(caller, &file, &sym);
    int interesting = 0;
    if (strstr(file, "folio.so")) interesting = 1;
    if ((!strcmp(func, "_emalloc") || !strcmp(func, "_erealloc")) && a <= 10000) interesting = 1;
    if (!strcmp(func, "_efree") && a <= 10000) interesting = 1;
    if (!interesting) return;
    char buf[768];
    unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
    int n = snprintf(
        buf, sizeof(buf),
        "seq=%lu pid=%ld func=%s a=%zu ret=%p p1=%p caller=%p file=%s sym=%s dump=%s\n",
        seq, (long)getpid(), func, a, ret, p1, caller, file, sym, dump ? dump : "-"
    );
    int fd = get_log_fd();
    if (fd >= 0 && n > 0) syscall(SYS_write, fd, buf, (size_t)n);
}

void *_emalloc(size_t size) {
    static void *(*real_fn)(size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_emalloc");
    void *ret = real_fn ? real_fn(size) : NULL;
    if (!guard) {
        guard = 1;
        unsigned long seq = seq_no + 1;
        log_line("_emalloc", size, ret, NULL, __builtin_return_address(0), "-");
        map_set(ret, size, seq);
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
        unsigned long seq = seq_no + 1;
        log_line("_erealloc", size, ret, ptr, __builtin_return_address(0), "-");
        map_del(ptr);
        map_set(ret, size, seq);
        guard = 0;
    }
    return ret;
}

void _efree(void *ptr) {
    static void (*real_fn)(void *);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_efree");
    if (!guard) {
        guard = 1;
        size_t size = map_get(ptr);
        char dump[97];
        dump[0] = 0;
        if (ptr && size && size <= 10000) {
            size_t n = size < 48 ? size : 48;
            hex_dump(dump, sizeof(dump), (const unsigned char *)ptr, n);
        }
        log_line("_efree", size, ptr, ptr, __builtin_return_address(0), dump[0] ? dump : "-");
        map_del(ptr);
        guard = 0;
    }
    if (real_fn) real_fn(ptr);
}
