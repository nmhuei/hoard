
#define _GNU_SOURCE
#include <dlfcn.h>
#include <errno.h>
#include <fcntl.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

static void log_line(const char *fmt, ...) {
  const char *path = getenv("TRACE_LOG");
  if (!path) path = "/tmp/whcms-ldpreload.log";
  FILE *fp = fopen(path, "a");
  if (!fp) return;
  fprintf(fp, "pid=%d ", getpid());
  va_list ap;
  va_start(ap, fmt);
  vfprintf(fp, fmt, ap);
  va_end(ap);
  fputc('\n', fp);
  fclose(fp);
}

__attribute__((constructor)) static void init_hook(void) {
  log_line("HOOK loaded");
}

int open(const char *pathname, int flags, ...) {
  mode_t mode = 0;
  if (flags & O_CREAT) {
    va_list ap;
    va_start(ap, flags);
    mode = va_arg(ap, mode_t);
    va_end(ap);
  }
  static int (*real_open)(const char *, int, ...) = NULL;
  if (!real_open) real_open = dlsym(RTLD_NEXT, "open");
  log_line("open path=%s flags=0x%x", pathname ? pathname : "(null)", flags);
  if (flags & O_CREAT) return real_open(pathname, flags, mode);
  return real_open(pathname, flags);
}

int open64(const char *pathname, int flags, ...) {
  mode_t mode = 0;
  if (flags & O_CREAT) {
    va_list ap;
    va_start(ap, flags);
    mode = va_arg(ap, mode_t);
    va_end(ap);
  }
  static int (*real_open64)(const char *, int, ...) = NULL;
  if (!real_open64) real_open64 = dlsym(RTLD_NEXT, "open64");
  log_line("open64 path=%s flags=0x%x", pathname ? pathname : "(null)", flags);
  if (flags & O_CREAT) return real_open64(pathname, flags, mode);
  return real_open64(pathname, flags);
}

int openat(int dirfd, const char *pathname, int flags, ...) {
  mode_t mode = 0;
  if (flags & O_CREAT) {
    va_list ap;
    va_start(ap, flags);
    mode = va_arg(ap, mode_t);
    va_end(ap);
  }
  static int (*real_openat)(int, const char *, int, ...) = NULL;
  if (!real_openat) real_openat = dlsym(RTLD_NEXT, "openat");
  log_line("openat dirfd=%d path=%s flags=0x%x", dirfd, pathname ? pathname : "(null)", flags);
  if (flags & O_CREAT) return real_openat(dirfd, pathname, flags, mode);
  return real_openat(dirfd, pathname, flags);
}

int execve(const char *pathname, char *const argv[], char *const envp[]) {
  static int (*real_execve)(const char *, char *const[], char *const[]) = NULL;
  if (!real_execve) real_execve = dlsym(RTLD_NEXT, "execve");
  log_line("execve path=%s argv0=%s", pathname ? pathname : "(null)", argv && argv[0] ? argv[0] : "(null)");
  return real_execve(pathname, argv, envp);
}

int system(const char *command) {
  static int (*real_system)(const char *) = NULL;
  if (!real_system) real_system = dlsym(RTLD_NEXT, "system");
  log_line("system command=%s", command ? command : "(null)");
  return real_system(command);
}

int bind(int sockfd, const struct sockaddr *addr, socklen_t addrlen) {
  static int (*real_bind)(int, const struct sockaddr *, socklen_t) = NULL;
  if (!real_bind) real_bind = dlsym(RTLD_NEXT, "bind");
  log_line("bind fd=%d family=%d", sockfd, addr ? addr->sa_family : -1);
  return real_bind(sockfd, addr, addrlen);
}

int listen(int sockfd, int backlog) {
  static int (*real_listen)(int, int) = NULL;
  if (!real_listen) real_listen = dlsym(RTLD_NEXT, "listen");
  log_line("listen fd=%d backlog=%d", sockfd, backlog);
  return real_listen(sockfd, backlog);
}

int accept(int sockfd, struct sockaddr *addr, socklen_t *addrlen) {
  static int (*real_accept)(int, struct sockaddr *, socklen_t *) = NULL;
  if (!real_accept) real_accept = dlsym(RTLD_NEXT, "accept");
  int ret = real_accept(sockfd, addr, addrlen);
  log_line("accept fd=%d ret=%d", sockfd, ret);
  return ret;
}

int connect(int sockfd, const struct sockaddr *addr, socklen_t addrlen) {
  static int (*real_connect)(int, const struct sockaddr *, socklen_t) = NULL;
  if (!real_connect) real_connect = dlsym(RTLD_NEXT, "connect");
  log_line("connect fd=%d family=%d", sockfd, addr ? addr->sa_family : -1);
  return real_connect(sockfd, addr, addrlen);
}
