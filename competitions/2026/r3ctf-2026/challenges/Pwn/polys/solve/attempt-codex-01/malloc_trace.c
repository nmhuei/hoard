#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

__attribute__((constructor))
static void dump_maps(void) {
    FILE *f = fopen("/proc/self/maps", "r");
    if (!f) return;
    char line[256];
    fprintf(stderr, "=== maps ===\n");
    while (fgets(line, sizeof(line), f)) {
        fputs(line, stderr);
    }
    fprintf(stderr, "=== end maps ===\n");
    fclose(f);
}

void *malloc(size_t size) {
    static void *(*real_malloc)(size_t);
    if (!real_malloc) {
        real_malloc = dlsym(RTLD_NEXT, "malloc");
    }
    void *p = real_malloc(size);
    fprintf(stderr, "malloc(%zu)=%p\n", size, p);
    return p;
}
