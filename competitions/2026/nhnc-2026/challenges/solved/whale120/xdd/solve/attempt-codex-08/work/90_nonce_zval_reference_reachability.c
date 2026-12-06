
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>

struct ent { void *ptr; size_t size; };
struct hit { void *ptr; size_t size; size_t off; char text[33]; };
static struct ent ents[32768];
static __thread int guard;
static int log_fd = -2;
static void *folio_name_ptr;
static int folio_alloc_idx;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX90_LOG");
    if (!path || !*path) path = "/tmp/codex90_zvalnonce.log";
    log_fd = syscall(SYS_open, path, O_WRONLY | O_CREAT | O_APPEND, 0666);
    return log_fd;
}

static const char *base_name(const char *s) {
    if (!s) return "?";
    const char *p = strrchr(s, '/');
    return p ? p + 1 : s;
}

static int is_folio_caller(void *caller) {
    Dl_info info;
    memset(&info, 0, sizeof(info));
    if (caller) dladdr(caller, &info);
    return info.dli_fname && strstr(base_name(info.dli_fname), "folio.so");
}

static void write_line(const char *line) {
    int fd = get_log_fd();
    if (fd >= 0 && line) syscall(SYS_write, fd, line, strlen(line));
}

static int is_hex32_at(const unsigned char *p) {
    for (int i = 0; i < 32; i++) {
        unsigned char c = p[i];
        if (!((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f'))) return 0;
    }
    return 1;
}

static void map_del(void *ptr) {
    if (!ptr) return;
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (ents[i].ptr == ptr) {
            ents[i].ptr = NULL;
            ents[i].size = 0;
            return;
        }
    }
}

static void map_set(void *ptr, size_t size) {
    if (!ptr) return;
    map_del(ptr);
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr) {
            ents[i].ptr = ptr;
            ents[i].size = size;
            return;
        }
    }
}

static uint64_t load_u64(const unsigned char *p) {
    uint64_t v = 0;
    memcpy(&v, p, sizeof(v));
    return v;
}

static uint32_t load_u32(const unsigned char *p) {
    uint32_t v = 0;
    memcpy(&v, p, sizeof(v));
    return v;
}

static void scan_refs_for_hit(const struct hit *h) {
    char line[512];
    uint64_t target = (uint64_t)(uintptr_t)h->ptr;
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr || ents[i].size < 8) continue;
        size_t max = ents[i].size;
        if (max > 1048576) max = 1048576;
        unsigned char *base = (unsigned char *)ents[i].ptr;
        for (size_t off = 0; off + 8 <= max; off += 8) {
            if (load_u64(base + off) != target) continue;
            uint32_t ztype = 0;
            if (off + 12 <= max) ztype = load_u32(base + off + 8);
            long block_delta = folio_name_ptr ? (long)((char *)ents[i].ptr - (char *)folio_name_ptr) : 0;
            long ref_delta = folio_name_ptr ? (long)((char *)ents[i].ptr + off - (char *)folio_name_ptr) : 0;
            snprintf(
                line,
                sizeof(line),
                "kind=ref text=%s target=%p refblk=%p refsize=%zu off=%zu block_delta=%ld ref_delta=%ld ztype=0x%08x\n",
                h->text,
                h->ptr,
                ents[i].ptr,
                ents[i].size,
                off,
                block_delta,
                ref_delta,
                ztype
            );
            write_line(line);
        }
    }
}

static void scan_hex_and_refs(void) {
    struct hit hits[128];
    size_t hit_count = 0;
    char line[512];
    for (size_t i = 0; i < sizeof(ents)/sizeof(ents[0]); i++) {
        if (!ents[i].ptr || ents[i].size < 32) continue;
        size_t max = ents[i].size;
        if (max > 1048576) max = 1048576;
        unsigned char *base = (unsigned char *)ents[i].ptr;
        for (size_t off = 0; off + 32 <= max; off++) {
            if (!is_hex32_at(base + off)) continue;
            if (hit_count < sizeof(hits)/sizeof(hits[0])) {
                hits[hit_count].ptr = ents[i].ptr;
                hits[hit_count].size = ents[i].size;
                hits[hit_count].off = off;
                memcpy(hits[hit_count].text, base + off, 32);
                hits[hit_count].text[32] = 0;
                hit_count++;
            }
            long block_delta = folio_name_ptr ? (long)((char *)ents[i].ptr - (char *)folio_name_ptr) : 0;
            long value_delta = folio_name_ptr ? (long)((char *)ents[i].ptr + off - (char *)folio_name_ptr) : 0;
            char text[33];
            memcpy(text, base + off, 32);
            text[32] = 0;
            snprintf(
                line,
                sizeof(line),
                "kind=hex32 text=%s ptr=%p size=%zu off=%zu block_delta=%ld value_delta=%ld\n",
                text,
                ents[i].ptr,
                ents[i].size,
                off,
                block_delta,
                value_delta
            );
            write_line(line);
        }
    }
    for (size_t i = 0; i < hit_count; i++) scan_refs_for_hit(&hits[i]);
}

void *_emalloc(size_t size) {
    static void *(*real_fn)(size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_emalloc");
    void *ret = real_fn ? real_fn(size) : NULL;
    if (!guard) {
        guard = 1;
        map_set(ret, size);
        if (is_folio_caller(__builtin_return_address(0))) {
            if (folio_alloc_idx >= 3) folio_alloc_idx = 0;
            if (folio_alloc_idx == 0) {
                folio_name_ptr = ret;
                char line[256];
                snprintf(line, sizeof(line), "kind=folio_first size=%zu ptr=%p\n", size, ret);
                write_line(line);
                scan_hex_and_refs();
            }
            folio_alloc_idx++;
        }
        guard = 0;
    }
    return ret;
}

void *_erealloc(void *ptr, size_t size) {
    static void *(*real_fn)(void *, size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_erealloc");
    void *ret = real_fn ? real_fn(ptr, size) : NULL;
    if (!guard) {
        guard = 1;
        map_del(ptr);
        map_set(ret, size);
        guard = 0;
    }
    return ret;
}

void _efree(void *ptr) {
    static void (*real_fn)(void *);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_efree");
    if (!guard) {
        guard = 1;
        map_del(ptr);
        if (ptr == folio_name_ptr) folio_name_ptr = NULL;
        guard = 0;
    }
    if (real_fn) real_fn(ptr);
}
