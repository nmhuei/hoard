#define _GNU_SOURCE
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>

static const char alphabet[] = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-";

static int try_name(const char *name) {
    char path[256];
    snprintf(path, sizeof(path), "/home/pwnage_x86_64/tmp/%s", name);
    if (rmdir(path) == 0) {
        printf("REMOVED %s\n", name);
        fflush(stdout);
        return 1;
    }
    return 0;
}

static void gen(char *buf, int pos, int len, int *removed) {
    if (*removed) return;
    if (pos == len) {
        buf[pos] = 0;
        if (strcmp(buf, ".") && strcmp(buf, "..")) *removed = try_name(buf);
        return;
    }
    for (size_t i = 0; i < sizeof(alphabet) - 1; i++) {
        buf[pos] = alphabet[i];
        gen(buf, pos + 1, len, removed);
        if (*removed) return;
    }
}

static void test_racedata(void) {
    int pfd[2];
    pipe(pfd);
    pid_t p = fork();
    if (p == 0) {
        close(pfd[0]);
        dup2(pfd[1], 1);
        dup2(pfd[1], 2);
        execl("/home/pwnage_x86_64/racedata", "/home/pwnage_x86_64/racedata", NULL);
        _exit(127);
    }
    close(pfd[1]);
    char buf[1024];
    ssize_t n = read(pfd[0], buf, sizeof(buf)-1);
    if (n > 0) {
        buf[n] = 0;
        printf("RACEDATA: %s\n", buf);
    }
    close(pfd[0]);
    waitpid(p, NULL, 0);
}

int main(void) {
    const char *words[] = {
        "test","tmp","dir","race","racedata","data","flag","pwn","foo","bar","cache","work","keep",
        "old","new","backup","bak","run","lock","locks","session","sessions","user","uploads",
        ".test",".tmp",".dir",".race",".racedata",".data",".flag",".pwn",".cache",".work",".keep",
        NULL
    };
    int removed = 0;
    for (int i = 0; words[i] && !removed; i++) removed = try_name(words[i]);
    char buf[8];
    for (int len = 1; len <= 3 && !removed; len++) gen(buf, 0, len, &removed);
    if (!removed) puts("NO_SHORT_NAME_REMOVED");
    test_racedata();
    return removed ? 0 : 1;
}
