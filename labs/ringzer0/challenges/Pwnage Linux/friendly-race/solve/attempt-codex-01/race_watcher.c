#define _GNU_SOURCE
#include <dirent.h>
#include <fcntl.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

static const char *tmpdir = "/home/pwnage_x86_64/tmp";
static const char *target = "/home/pwnage_x86_64/racedata";

static int looks_tmp(const char *name) {
    if (name[0] != '.' || strlen(name) != 7) return 0;
    if (!strcmp(name, ".") || !strcmp(name, "..")) return 0;
    return 1;
}

static void watcher(void) {
    char path[512], buf[4096];
    for (;;) {
        DIR *d = opendir(tmpdir);
        if (!d) continue;
        struct dirent *de;
        while ((de = readdir(d))) {
            if (!looks_tmp(de->d_name)) continue;
            snprintf(path, sizeof(path), "%s/%s", tmpdir, de->d_name);
            int fd = open(path, O_RDONLY | O_NOFOLLOW);
            if (fd < 0) continue;
            ssize_t n = read(fd, buf, sizeof(buf) - 1);
            close(fd);
            if (n <= 0) continue;
            buf[n] = 0;
            if (strstr(buf, "FLAG-") || strstr(buf, "The flag is:")) {
                write(1, buf, n);
                write(1, "\n", 1);
                _exit(0);
            }
        }
        closedir(d);
    }
}

int main(void) {
    pid_t w = fork();
    if (w == 0) watcher();
    for (int i = 0; i < 20000; i++) {
        pid_t p = fork();
        if (p == 0) {
            int nullfd = open("/dev/null", O_RDWR);
            if (nullfd >= 0) {
                dup2(nullfd, 0);
                dup2(nullfd, 1);
                dup2(nullfd, 2);
            }
            execl(target, target, NULL);
            _exit(127);
        }
        int st;
        waitpid(p, &st, 0);
        int wst;
        if (waitpid(w, &wst, WNOHANG) == w) return 0;
    }
    kill(w, SIGTERM);
    waitpid(w, NULL, 0);
    return 1;
}
