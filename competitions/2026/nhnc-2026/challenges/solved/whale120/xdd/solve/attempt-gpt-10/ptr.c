#include <stdint.h>
uintptr_t ptr_const(const char* s){ return (uintptr_t)s; }
void write_first(char* s, char c){ s[0]=c; }
