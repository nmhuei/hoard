
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>

struct hit { uintptr_t value_addr; uintptr_t zstr_addr; char text[33]; };
static __thread int guard;
static int log_fd = -2;
static void *folio_name_ptr;
static int folio_alloc_idx;

static int get_log_fd(void) {
    if (log_fd != -2) return log_fd;
    const char *path = getenv("CODEX92_LOG");
    if (!path || !*path) path = "/tmp/codex92_mapnonce.log";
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

static int parse_map_line(const char *line, uintptr_t *start, uintptr_t *end, char *perms, size_t psz, char *name, size_t nsz) {
    unsigned long long a = 0, b = 0;
    char pbuf[8] = {0};
    char rest[192] = {0};
    int got = sscanf(line, "%llx-%llx %7s %*s %*s %*s %191[^\n]", &a, &b, pbuf, rest);
    if (got < 3) return 0;
    *start = (uintptr_t)a;
    *end = (uintptr_t)b;
    snprintf(perms, psz, "%s", pbuf);
    if (got >= 4) snprintf(name, nsz, "%s", rest);
    else name[0] = 0;
    return 1;
}

static int wanted_map(uintptr_t start, uintptr_t end, const char *perms, const char *name) {
    if (!perms || perms[0] != 'r' || perms[1] != 'w') return 0;
    size_t sz = (size_t)(end - start);
    if (sz == 0 || sz > (size_t)64 * 1024 * 1024) return 0;
    if (name && strstr(name, "/tmp/codex92")) return 0;
    return 1;
}

static void scan_refs_for_hit(const struct hit *h) {
    FILE *fp = fopen("/proc/self/maps", "r");
    if (!fp) return;
    char linebuf[512];
    char out[512];
    while (fgets(linebuf, sizeof(linebuf), fp)) {
        uintptr_t start = 0, end = 0;
        char perms[8] = {0};
        char name[192] = {0};
        if (!parse_map_line(linebuf, &start, &end, perms, sizeof(perms), name, sizeof(name))) continue;
        if (!wanted_map(start, end, perms, name)) continue;
        size_t sz = (size_t)(end - start);
        if (sz > (size_t)16 * 1024 * 1024) sz = (size_t)16 * 1024 * 1024;
        unsigned char *base = (unsigned char *)start;
        for (size_t off = 0; off + 8 <= sz; off += 8) {
            if (load_u64(base + off) != (uint64_t)h->zstr_addr) continue;
            uint32_t ztype = 0;
            if (off + 12 <= sz) ztype = load_u32(base + off + 8);
            long ref_delta = folio_name_ptr ? (long)((uintptr_t)(start + off) - (uintptr_t)folio_name_ptr) : 0;
            snprintf(
                out,
                sizeof(out),
                "kind=mapref text=%s target=0x%llx ref=0x%llx ref_delta=%ld ztype=0x%08x map=%s\n",
                h->text,
                (unsigned long long)h->zstr_addr,
                (unsigned long long)(start + off),
                ref_delta,
                ztype,
                name[0] ? name : "-"
            );
            write_line(out);
        }
    }
    fclose(fp);
}

static void scan_maps(void) {
    FILE *fp = fopen("/proc/self/maps", "r");
    if (!fp) return;
    struct hit hits[256];
    size_t hit_count = 0;
    size_t total_scanned = 0;
    char linebuf[512];
    char out[512];
    while (fgets(linebuf, sizeof(linebuf), fp)) {
        uintptr_t start = 0, end = 0;
        char perms[8] = {0};
        char name[192] = {0};
        if (!parse_map_line(linebuf, &start, &end, perms, sizeof(perms), name, sizeof(name))) continue;
        if (!wanted_map(start, end, perms, name)) continue;
        size_t sz = (size_t)(end - start);
        if (sz > (size_t)16 * 1024 * 1024) sz = (size_t)16 * 1024 * 1024;
        if (total_scanned + sz > (size_t)96 * 1024 * 1024) break;
        total_scanned += sz;
        unsigned char *base = (unsigned char *)start;
        for (size_t off = 0; off + 32 <= sz; off++) {
            if (!is_hex32_at(base + off)) continue;
            char text[33];
            memcpy(text, base + off, 32);
            text[32] = 0;
            uintptr_t value_addr = start + off;
            uintptr_t zstr_addr = value_addr >= 24 ? value_addr - 24 : value_addr;
            long block_delta = folio_name_ptr ? (long)(zstr_addr - (uintptr_t)folio_name_ptr) : 0;
            long value_delta = folio_name_ptr ? (long)(value_addr - (uintptr_t)folio_name_ptr) : 0;
            snprintf(
                out,
                sizeof(out),
                "kind=maphex text=%s zstr=0x%llx value=0x%llx block_delta=%ld value_delta=%ld map=%s\n",
                text,
                (unsigned long long)zstr_addr,
                (unsigned long long)value_addr,
                block_delta,
                value_delta,
                name[0] ? name : "-"
            );
            write_line(out);
            if (hit_count < sizeof(hits)/sizeof(hits[0])) {
                hits[hit_count].value_addr = value_addr;
                hits[hit_count].zstr_addr = zstr_addr;
                memcpy(hits[hit_count].text, text, 33);
                hit_count++;
            }
        }
    }
    fclose(fp);
    snprintf(out, sizeof(out), "kind=scan_done total_scanned=%zu hit_count=%zu\n", total_scanned, hit_count);
    write_line(out);
    for (size_t i = 0; i < hit_count; i++) scan_refs_for_hit(&hits[i]);
}

void *_emalloc(size_t size) {
    static void *(*real_fn)(size_t);
    if (!real_fn) real_fn = dlsym(RTLD_NEXT, "_emalloc");
    void *ret = real_fn ? real_fn(size) : NULL;
    if (!guard) {
        guard = 1;
        if (is_folio_caller(__builtin_return_address(0))) {
            if (folio_alloc_idx >= 3) folio_alloc_idx = 0;
            if (folio_alloc_idx == 0) {
                folio_name_ptr = ret;
                char line[256];
                snprintf(line, sizeof(line), "kind=folio_first size=%zu ptr=%p\n", size, ret);
                write_line(line);
                scan_maps();
            }
            folio_alloc_idx++;
        }
        guard = 0;
    }
    return ret;
}
