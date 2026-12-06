#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <link.h>
#include <signal.h>
#include <unistd.h>

static void *chunks[256];
static int chunk_count;
static uintptr_t polys_base;

static int find_polys(struct dl_phdr_info *info, size_t size, void *data) {
    (void)size;
    (void)data;
    if ((info->dlpi_name && info->dlpi_name[0] && strstr(info->dlpi_name, "/polys")) ||
        (info->dlpi_name && info->dlpi_name[0] == '\0')) {
        polys_base = info->dlpi_addr;
        return 1;
    }
    return 0;
}

static void dump_bss_words(void) {
    if (!polys_base) dl_iterate_phdr(find_polys, NULL);
    if (!polys_base) return;
    uint64_t *ptrs = (uint64_t *)(polys_base + 0x5060);
    uint32_t *lens = (uint32_t *)(polys_base + 0x5454);
    fprintf(stderr, "polys_base=%#lx\n", (unsigned long)polys_base);
    for (int i = 0; i < 8; i++) {
        fprintf(stderr, "ptr[%d]=%#lx len[%d]=%#x\n", 128 + i, ptrs[128 + i], 3 + i, lens[3 + i]);
    }
}

static void on_segv(int sig) {
    fprintf(stderr, "caught signal %d\n", sig);
    dump_bss_words();
    _exit(128 + sig);
}

__attribute__((constructor))
static void setup_handler(void) {
    signal(SIGSEGV, on_segv);
}

void *malloc(size_t size) {
    static void *(*real_malloc)(size_t);
    if (!real_malloc) {
        real_malloc = dlsym(RTLD_NEXT, "malloc");
    }
    void *p = real_malloc(size);
    if (size == 512 && chunk_count < 256) {
        chunks[chunk_count++] = p;
        fprintf(stderr, "poly_chunk[%d]=%p\n", chunk_count - 1, p);
    }
    return p;
}

__attribute__((destructor))
static void dump_chunks(void) {
    dump_bss_words();
    for (int i = 0; i < chunk_count && i < 12; i++) {
        uint32_t *w = (uint32_t *)chunks[i];
        fprintf(stderr, "chunk[%d] %p:", i, chunks[i]);
        for (int j = 0; j < 12; j++) {
            fprintf(stderr, " %08x", w[j]);
        }
        fprintf(stderr, "\n");
    }
    if (chunk_count > 7) {
        uint32_t *w = (uint32_t *)((char *)chunks[7] + 0xd0);
        fprintf(stderr, "chunk[7]+0xd0:");
        for (int j = 0; j < 96; j++) {
            fprintf(stderr, " %08x", w[j]);
        }
        fprintf(stderr, "\n");
    }
}
