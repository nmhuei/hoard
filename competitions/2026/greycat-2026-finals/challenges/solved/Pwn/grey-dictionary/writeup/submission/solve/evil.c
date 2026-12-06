#include <fcntl.h>
#include <unistd.h>

__attribute__((constructor))
static void run(void) {
    char buf[256];
    int fd = open("/app/flag.txt", O_RDONLY);
    if (fd < 0) {
        const char msg[] = "EVIL_OPEN_FAILED\n";
        write(1, msg, sizeof(msg) - 1);
        return;
    }
    ssize_t n = read(fd, buf, sizeof(buf) - 1);
    if (n > 0) {
        buf[n] = 0;
        write(1, "FLAG=", 5);
        write(1, buf, n);
        if (buf[n - 1] != '\n') {
            write(1, "\n", 1);
        }
    }
    close(fd);
}
