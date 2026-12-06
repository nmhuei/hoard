FILE *f = fopen("/home/level1/flag.txt", "r");
if (!f) { perror("fopen"); return; }
char buf[256];
size_t n = fread(buf, 1, sizeof(buf) - 1, f);
buf[n] = 0;
printf("FLAG_READ:%s\n", buf);
