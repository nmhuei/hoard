#define _GNU_SOURCE
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <sys/ptrace.h>
#include <sys/reg.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <sys/user.h>
#include <sys/wait.h>
#include <unistd.h>

static void read_child_string(pid_t pid, unsigned long addr, char *out, size_t cap) {
    size_t off = 0;
    while (off + sizeof(long) < cap) {
        errno = 0;
        long v = ptrace(PTRACE_PEEKDATA, pid, addr + off, 0);
        if (errno) break;
        memcpy(out + off, &v, sizeof(v));
        if (memchr(&v, 0, sizeof(v))) break;
        off += sizeof(v);
    }
    out[cap - 1] = 0;
}

int main(void) {
    pid_t p = fork();
    if (p == 0) {
        ptrace(PTRACE_TRACEME, 0, 0, 0);
        raise(SIGSTOP);
        execl("/home/pwnage_x86_64/racedata", "/home/pwnage_x86_64/racedata", NULL);
        _exit(127);
    }
    int st;
    waitpid(p, &st, 0);
    ptrace(PTRACE_SETOPTIONS, p, 0, PTRACE_O_TRACESYSGOOD);
    int in_sys = 0;
    for (;;) {
        if (ptrace(PTRACE_SYSCALL, p, 0, 0) != 0) {
            perror("PTRACE_SYSCALL");
            return 1;
        }
        if (waitpid(p, &st, 0) < 0) return 1;
        if (WIFEXITED(st) || WIFSIGNALED(st)) {
            printf("child_done status=0x%x\n", st);
            return 0;
        }
        if (!WIFSTOPPED(st) || WSTOPSIG(st) != (SIGTRAP | 0x80)) continue;
        struct user_regs_struct regs;
        if (ptrace(PTRACE_GETREGS, p, 0, &regs) != 0) continue;
        if (!in_sys) {
            if (regs.orig_rax == SYS_unlink) {
                char s[512];
                read_child_string(p, regs.rdi, s, sizeof(s));
                printf("ENTER unlink(%s)\n", s);
                fflush(stdout);
            } else if (regs.orig_rax == SYS_unlinkat) {
                char s[512];
                read_child_string(p, regs.rsi, s, sizeof(s));
                printf("ENTER unlinkat(%s)\n", s);
                fflush(stdout);
            } else if (regs.orig_rax == SYS_getdents64) {
                printf("ENTER getdents64\n");
                fflush(stdout);
            }
        }
        in_sys = !in_sys;
    }
}
