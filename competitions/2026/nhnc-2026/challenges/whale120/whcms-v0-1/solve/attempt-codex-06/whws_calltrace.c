#define _GNU_SOURCE
#include <ctype.h>
#include <dlfcn.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>

static int in_hook;

static int interesting_string(const char *s) {
    if (!s) return 0;
    size_t n = strnlen(s, 700);
    if (n == 0 || n >= 700) return 0;
    const char *needles[] = {
        "auth", "message", "process", "admin", "whale", "member", "reader",
        "not allowed", "username=", "role=", "v1|", "ffmpeg", "CALLTRACE"
    };
    for (size_t i = 0; i < sizeof(needles) / sizeof(needles[0]); i++) {
        if (strstr(s, needles[i])) return 1;
    }
    return 0;
}

static void safe_repr(const char *s, char *out, size_t outsz) {
    if (!outsz) return;
    if (!s) {
        snprintf(out, outsz, "(null)");
        return;
    }
    size_t pos = 0;
    for (size_t i = 0; s[i] && i < 220 && pos + 5 < outsz; i++) {
        unsigned char c = (unsigned char)s[i];
        if (isprint(c) && c != '\\') {
            out[pos++] = (char)c;
        } else if (c == '\\') {
            out[pos++] = '\\';
            out[pos++] = '\\';
        } else {
            int w = snprintf(out + pos, outsz - pos, "\\x%02x", c);
            if (w < 0) break;
            pos += (size_t)w;
        }
    }
    out[pos] = 0;
}

static void trace_line(const char *fmt, ...) {
    if (in_hook) return;
    in_hook = 1;
    char buf[2048];
    int off = snprintf(buf, sizeof(buf), "[pid=%ld] ", (long)syscall(SYS_getpid));
    if (off < 0 || off >= (int)sizeof(buf)) {
        in_hook = 0;
        return;
    }
    va_list ap;
    va_start(ap, fmt);
    int n = vsnprintf(buf + off, sizeof(buf) - (size_t)off - 2, fmt, ap);
    va_end(ap);
    if (n < 0) {
        in_hook = 0;
        return;
    }
    size_t len = strnlen(buf, sizeof(buf) - 2);
    buf[len++] = '\n';
    const char *path = getenv("WHCMS_AUX_LOG");
    if (!path) path = "/tmp/whws_calltrace.log";
    FILE *f = fopen(path, "a");
    if (f) {
        fwrite(buf, 1, len, f);
        fclose(f);
    }
    in_hook = 0;
}

__attribute__((constructor))
static void trace_init(void) {
    trace_line("constructor loaded");
    FILE *m = fopen("/proc/self/maps", "r");
    if (!m) return;
    char line[512];
    while (fgets(line, sizeof(line), m)) {
        if (strstr(line, "whws") || strstr(line, "codex06") || strstr(line, "calltrace")) {
            line[strcspn(line, "\n")] = 0;
            trace_line("map %s", line);
        }
    }
    fclose(m);
}

int strcmp(const char *a, const char *b) {
    static int (*real_strcmp)(const char *, const char *);
    if (!real_strcmp) real_strcmp = dlsym(RTLD_NEXT, "strcmp");
    int r = real_strcmp(a, b);
    if (!in_hook && (interesting_string(a) || interesting_string(b))) {
        char aa[512], bb[512];
        safe_repr(a, aa, sizeof(aa));
        safe_repr(b, bb, sizeof(bb));
        trace_line("strcmp r=%d a=\"%s\" b=\"%s\"", r, aa, bb);
    }
    return r;
}

int strncmp(const char *a, const char *b, size_t n) {
    static int (*real_strncmp)(const char *, const char *, size_t);
    if (!real_strncmp) real_strncmp = dlsym(RTLD_NEXT, "strncmp");
    int r = real_strncmp(a, b, n);
    if (!in_hook && (interesting_string(a) || interesting_string(b))) {
        char aa[512], bb[512];
        safe_repr(a, aa, sizeof(aa));
        safe_repr(b, bb, sizeof(bb));
        trace_line("strncmp n=%zu r=%d a=\"%s\" b=\"%s\"", n, r, aa, bb);
    }
    return r;
}

int snprintf(char *str, size_t size, const char *fmt, ...) {
    static int (*real_vsnprintf)(char *, size_t, const char *, va_list);
    if (!real_vsnprintf) real_vsnprintf = dlsym(RTLD_NEXT, "vsnprintf");
    va_list ap;
    va_start(ap, fmt);
    int r = real_vsnprintf(str, size, fmt, ap);
    va_end(ap);
    if (!in_hook && (interesting_string(fmt) || interesting_string(str))) {
        char ff[256], ss[512];
        safe_repr(fmt, ff, sizeof(ff));
        safe_repr(str, ss, sizeof(ss));
        trace_line("snprintf ret=%d size=%zu fmt=\"%s\" out=\"%s\"", r, size, ff, ss);
    }
    return r;
}

int system(const char *cmd) {
    static int (*real_system)(const char *);
    if (!real_system) real_system = dlsym(RTLD_NEXT, "system");
    char cc[700];
    safe_repr(cmd, cc, sizeof(cc));
    trace_line("system cmd=\"%s\"", cc);
    return real_system(cmd);
}

int execve(const char *path, char *const argv[], char *const envp[]) {
    static int (*real_execve)(const char *, char *const[], char *const[]);
    if (!real_execve) real_execve = dlsym(RTLD_NEXT, "execve");
    char pp[512];
    safe_repr(path, pp, sizeof(pp));
    trace_line("execve path=\"%s\"", pp);
    return real_execve(path, argv, envp);
}
