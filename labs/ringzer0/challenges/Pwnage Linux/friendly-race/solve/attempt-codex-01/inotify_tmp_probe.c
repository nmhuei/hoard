#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/inotify.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    const char *tmp = "/home/pwnage_x86_64/tmp";
    int fd = inotify_init1(IN_NONBLOCK | IN_CLOEXEC);
    if (fd < 0) {
        perror("inotify_init1");
        return 2;
    }
    int wd = inotify_add_watch(fd, tmp, IN_ALL_EVENTS);
    if (wd < 0) {
        printf("ADD_WATCH_FAILED errno=%d %s\n", errno, strerror(errno));
        return 1;
    }
    printf("ADD_WATCH_OK wd=%d\n", wd);
    fflush(stdout);

    pid_t p = fork();
    if (p == 0) {
        int nullfd = open("/dev/null", O_RDWR);
        if (nullfd >= 0) {
            dup2(nullfd, 0);
            dup2(nullfd, 1);
        }
        execl("/home/pwnage_x86_64/racedata", "/home/pwnage_x86_64/racedata", NULL);
        _exit(127);
    }
    char buf[16384];
    for (int spins = 0; spins < 200000; spins++) {
        ssize_t n = read(fd, buf, sizeof(buf));
        if (n <= 0) continue;
        for (char *ptr = buf; ptr < buf + n;) {
            struct inotify_event *ev = (struct inotify_event *)ptr;
            printf("EVENT mask=0x%x name=%s\n", ev->mask, ev->len ? ev->name : "");
            ptr += sizeof(*ev) + ev->len;
        }
        fflush(stdout);
    }
    waitpid(p, NULL, 0);
    return 0;
}
