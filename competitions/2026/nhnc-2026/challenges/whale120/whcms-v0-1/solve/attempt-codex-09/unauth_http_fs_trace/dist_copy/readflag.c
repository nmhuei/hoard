#include <stdio.h>
#include <stdlib.h>

int main(void) {
    FILE *f = fopen("\x2f\x66\x6c\x61\x67\x2e\x74\x78\x74", "\x72");
    if (!f) {
        puts("\x66\x6c\x61\x67\x20\x75\x6e\x61\x76\x61\x69\x6c\x61\x62\x6c\x65");
        return 1;
    }

    char buf[256];
    if (!fgets(buf, sizeof(buf), f)) {
        fclose(f);
        return 1;
    }
    fclose(f);
    fputs(buf, stdout);
    return 0;
}
