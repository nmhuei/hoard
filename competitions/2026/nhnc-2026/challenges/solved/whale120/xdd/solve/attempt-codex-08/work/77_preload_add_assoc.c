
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
static struct ent ents[8192];
static __thread int guard;
static int log_fd = -2;
static unsigned long seq_no;
static void *folio_name_ptr;
static int folio_alloc_count;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX77_LOG");
    if (!path || !*path) path = "/tmp/codex77_addassoc.log";
    log_fd = syscall(SYS_open, path, O_WRONLY | O_CREAT | O_APPEND, 0666);
    return log_fd;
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

static void write_line(const char *line) {
    int fd = get_log_fd();
    if (fd >= 0 && line) syscall(SYS_write, fd, line, strlen(line));
}

static void dump_watch(const char *key, void *strptr) {
    if (!folio_name_ptr) return;
    char line[4096];
    char *w = line;
    size_t left = sizeof(line);
    unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
    int n = snprintf(w, left, "seq=%lu func=watch key=%s str=%p folio=%p entries=", seq, key ? key : "?", strptr, folio_name_ptr);
    if (n < 0 || (size_t)n >= left) return;
    w += n; left -= (size_t)n;
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr || !ents[i].size) continue;
        long delta = (char *)ents[i].ptr - (char *)folio_name_ptr;
        if (delta < -256 || delta > 4096) continue;
        char dump[65];
        size_t dsz = ents[i].size < 32 ? ents[i].size : 32;
        hex_dump(dump, sizeof(dump), (const unsigned char *)ents[i].ptr, dsz);
        n = snprintf(w, left, "%p:%zu:%ld:%s,", ents[i].ptr, ents[i].size, delta, dump);
        if (n < 0 || (size_t)n >= left) break;
        w += n; left -= (size_t)n;
    }
    snprintf(w, left, "\n");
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
            char buf[256];
            unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
            snprintf(buf, sizeof(buf), "seq=%lu func=folio_emalloc idx=%d size=%zu ret=%p\n", seq, folio_alloc_count, size, ret);
            write_line(buf);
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

void *add_assoc_str_ex(void *arg, const char *key, size_t key_len, void *str) {
    static void *(*real_fn)(void *, const char *, size_t, void *);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "add_assoc_str_ex");
    if (!guard) {
        guard = 1;
        char keybuf[64];
        size_t n = key_len < sizeof(keybuf) - 1 ? key_len : sizeof(keybuf) - 1;
        if (key && n) memcpy(keybuf, key, n);
        keybuf[n] = 0;
        dump_watch(keybuf, str);
        guard = 0;
    }
    return real_fn ? real_fn(arg, key, key_len, str) : NULL;
}
