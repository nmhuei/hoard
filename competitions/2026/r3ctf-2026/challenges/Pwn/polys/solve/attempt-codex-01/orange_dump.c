#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void *chunks[512];
static int chunk_count;

void *malloc(size_t size) {
    static void *(*real_malloc)(size_t);
    if (!real_malloc) real_malloc = dlsym(RTLD_NEXT, "malloc");
    void *p = real_malloc(size);
    if (size == 512 && chunk_count < 512) {
        chunks[chunk_count++] = p;
        fprintf(stderr, "poly_chunk[%d]=%p\n", chunk_count - 1, p);
    }
    return p;
}

__attribute__((destructor))
static void dump_old_top_area(void) {
    if (chunk_count < 8) return;
    unsigned char *base = (unsigned char *)chunks[7] - 0x20;
    fprintf(stderr, "dump_base=%p chunk_count=%d\n", base, chunk_count);
    for (int off = 0; off < 0x1100; off += 0x10) {
        uint64_t *q = (uint64_t *)(base + off);
        if (q[0] || q[1]) {
            fprintf(stderr, "%04x: %016lx %016lx\n", off, q[0], q[1]);
        }
    }
}
