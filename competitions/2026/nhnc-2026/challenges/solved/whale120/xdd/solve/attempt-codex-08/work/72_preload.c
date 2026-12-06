
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stdarg.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <unistd.h>

static __thread int guard;
static int log_fd = -2;
static unsigned long seq_no;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX72_LOG");
    if (!path || !*path) path = "/tmp/codex72_alloc.log";
    log_fd = syscall(SYS_open, path, O_WRONLY | O_CREAT | O_APPEND, 0666);
    return log_fd;
}

static const char *base_name(const char *s) {
    if (!s) return "?";
    const char *p = strrchr(s, '/');
    return p ? p + 1 : s;
}

static int should_log(const char *func, size_t a, void *caller, const char **file_out, const char **sym_out) {
    Dl_info info;
    memset(&info, 0, sizeof(info));
    if (caller) dladdr(caller, &info);
    const char *file = base_name(info.dli_fname);
    const char *sym = info.dli_sname ? info.dli_sname : "?";
    *file_out = file;
    *sym_out = sym;
    if (strstr(file, "folio.so")) return 1;
    if (!strcmp(func, "_emalloc") && a <= 10000) return 1;
    if (!strcmp(func, "_erealloc") && a <= 10000) return 1;
    if (!strcmp(func, "memcpy") && (a == 255 || (a >= 512 && a <= 10000))) return 1;
    return 0;
}

static void log_event(const char *func, size_t a, void *ret, void *p1, void *p2, void *caller) {
    if (guard) return;
    guard = 1;
    const char *file = "?";
    const char *sym = "?";
    if (!should_log(func, a, caller, &file, &sym)) {
        guard = 0;
        return;
    }
    char buf[512];
    unsigned long seq = __sync_add_and_fetch(&seq_no, 1);
    int n = snprintf(
        buf,
        sizeof(buf),
        "seq=%lu pid=%ld func=%s a=%zu ret=%p p1=%p p2=%p caller=%p file=%s sym=%s\n",
        seq,
        (long)getpid(),
        func,
        a,
        ret,
        p1,
        p2,
        caller,
        file,
        sym
    );
    int fd = get_log_fd();
    if (fd >= 0 && n > 0) syscall(SYS_write, fd, buf, (size_t)n);
    guard = 0;
}

void *_emalloc(size_t size) {
    static void *(*real_fn)(size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_emalloc");
    void *ret = real_fn ? real_fn(size) : NULL;
    log_event("_emalloc", size, ret, NULL, NULL, __builtin_return_address(0));
    return ret;
}

void *_erealloc(void *ptr, size_t size) {
    static void *(*real_fn)(void *, size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_erealloc");
    void *ret = real_fn ? real_fn(ptr, size) : NULL;
    log_event("_erealloc", size, ret, ptr, NULL, __builtin_return_address(0));
    return ret;
}

void *memcpy(void *dest, const void *src, size_t n) {
    static void *(*real_fn)(void *, const void *, size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "memcpy");
    void *ret = real_fn ? real_fn(dest, src, n) : dest;
    log_event("memcpy", n, ret, dest, (void *)src, __builtin_return_address(0));
    return ret;
}
