char path[] = "/home/level1/flag.txt";
char buf[512];
long fd = syscall(2, path, 0, 0);
if (fd < 0) {
  char msg[] = "OPEN_FAILED\n";
  syscall(1, 1, msg, sizeof(msg) - 1);
  return;
}
long n = syscall(0, fd, buf, sizeof(buf) - 1);
if (n < 0) {
  char msg[] = "READ_FAILED\n";
  syscall(1, 1, msg, sizeof(msg) - 1);
  return;
}
buf[n] = 0;
syscall(1, 1, "FLAG_READ:", 10);
syscall(1, 1, buf, n);
syscall(1, 1, "\n", 1);
