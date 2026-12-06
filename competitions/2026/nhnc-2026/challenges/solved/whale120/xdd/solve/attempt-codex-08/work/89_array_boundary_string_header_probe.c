
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>

static __thread int guard;
static int log_fd = -2;
static unsigned long seq_no;
static void *folio_ptrs[3];
static size_t folio_sizes[3];
static int folio_idx;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX89_LOG");
    if (!path || !*path) path = "/tmp/codex89_arrayhdr.log";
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

static void write_line(const char *line) {
    int fd = get_log_fd();
    if (fd >= 0 && line) syscall(SYS_write, fd, line, strlen(line));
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

void *_emalloc(size_t size) {
    static void *(*real_fn)(size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_emalloc");
    void *ret = real_fn ? real_fn(size) : NULL;
    if (!guard) {
        guard = 1;
        if (is_folio_caller(__builtin_return_address(0))) {
            if (folio_idx >= 3) {
                folio_idx = 0;
                memset(folio_ptrs, 0, sizeof(folio_ptrs));
                memset(folio_sizes, 0, sizeof(folio_sizes));
            }
            folio_ptrs[folio_idx] = ret;
            folio_sizes[folio_idx] = size;
            unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
            char line[256];
            snprintf(line, sizeof(line), "seq=%lu kind=folio_alloc idx=%d size=%zu ptr=%p\n", seq, folio_idx + 1, size, ret);
            write_line(line);
            folio_idx++;
        }
        guard = 0;
    }
    return ret;
}

void *add_assoc_str_ex(void *arg, const char *key, size_t key_len, void *str) {
    static void *(*real_fn)(void *, const char *, size_t, void *);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "add_assoc_str_ex");
    if (!guard) {
        guard = 1;
        char keybuf[64];
        size_t kn = key_len < sizeof(keybuf) - 1 ? key_len : sizeof(keybuf) - 1;
        if (key && kn) memcpy(keybuf, key, kn);
        keybuf[kn] = 0;

        unsigned char *p = (unsigned char *)str;
        uint32_t refcount = 0;
        uint32_t type_info = 0;
        uint64_t hval = 0;
        uint64_t len = 0;
        if (p) {
            memcpy(&refcount, p, sizeof(refcount));
            memcpy(&type_info, p + 4, sizeof(type_info));
            memcpy(&hval, p + 8, sizeof(hval));
            memcpy(&len, p + 16, sizeof(len));
        }
        char dump[129];
        size_t dsz = len < 64 ? (size_t)len : 64;
        hex_dump(dump, sizeof(dump), p ? p + 24 : NULL, dsz);

        long d_name = folio_ptrs[0] ? (long)((char *)str - (char *)folio_ptrs[0]) : 0;
        long d_memo = folio_ptrs[1] ? (long)((char *)str - (char *)folio_ptrs[1]) : 0;
        long d_reserve = folio_ptrs[2] ? (long)((char *)str - (char *)folio_ptrs[2]) : 0;
        unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
        char line[2048];
        snprintf(
            line,
            sizeof(line),
            "seq=%lu kind=add key=%s str=%p ref=%u type=0x%08x h=0x%016llx len=%llu "
            "d_name=%ld d_memo=%ld d_reserve=%ld folio_sizes=%zu,%zu,%zu valhex=%s\n",
            seq,
            keybuf,
            str,
            refcount,
            type_info,
            (unsigned long long)hval,
            (unsigned long long)len,
            d_name,
            d_memo,
            d_reserve,
            folio_sizes[0],
            folio_sizes[1],
            folio_sizes[2],
            dump
        );
        write_line(line);
        guard = 0;
    }
    return real_fn ? real_fn(arg, key, key_len, str) : NULL;
}
