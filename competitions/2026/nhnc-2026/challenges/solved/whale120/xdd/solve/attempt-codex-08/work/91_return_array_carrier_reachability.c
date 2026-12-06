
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
static void *folio_name_ptr;
static int folio_alloc_idx;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX91_LOG");
    if (!path || !*path) path = "/tmp/codex91_arraycarrier.log";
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

static uint64_t load_u64(const unsigned char *p) {
    uint64_t v = 0;
    memcpy(&v, p, sizeof(v));
    return v;
}

static uint32_t load_u32(const unsigned char *p) {
    uint32_t v = 0;
    memcpy(&v, p, sizeof(v));
    return v;
}

void *_emalloc(size_t size) {
    static void *(*real_fn)(size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_emalloc");
    void *ret = real_fn ? real_fn(size) : NULL;
    if (!guard) {
        guard = 1;
        if (is_folio_caller(__builtin_return_address(0))) {
            if (folio_alloc_idx >= 3) folio_alloc_idx = 0;
            if (folio_alloc_idx == 0) {
                folio_name_ptr = ret;
                char line[256];
                snprintf(line, sizeof(line), "kind=folio_first size=%zu ptr=%p\n", size, ret);
                write_line(line);
            }
            folio_alloc_idx++;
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

        void *ht = NULL;
        uint32_t arg_type = 0;
        if (arg) {
            ht = (void *)(uintptr_t)load_u64((const unsigned char *)arg);
            arg_type = load_u32((const unsigned char *)arg + 8);
        }
        long arg_delta = folio_name_ptr ? (long)((char *)arg - (char *)folio_name_ptr) : 0;
        long ht_delta = (folio_name_ptr && ht) ? (long)((char *)ht - (char *)folio_name_ptr) : 0;
        long str_delta = folio_name_ptr ? (long)((char *)str - (char *)folio_name_ptr) : 0;
        char line[1024];
        snprintf(
            line,
            sizeof(line),
            "kind=assoc key=%s arg=%p arg_delta=%ld arg_type=0x%08x ht=%p ht_delta=%ld str=%p str_delta=%ld\n",
            keybuf,
            arg,
            arg_delta,
            arg_type,
            ht,
            ht_delta,
            str,
            str_delta
        );
        write_line(line);
        guard = 0;
    }
    return real_fn ? real_fn(arg, key, key_len, str) : NULL;
}
