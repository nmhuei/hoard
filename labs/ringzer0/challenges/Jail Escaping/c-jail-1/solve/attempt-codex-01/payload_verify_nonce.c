char path[] = "/home/level1/flag.txt";
char buf[512];
char nonce[] = "NONCE:b4a93309bb25ff173459c3e6d2668ad3aa4ed64ad4779bffd1ececac182312f6\n";
syscall(1, 1, nonce, sizeof(nonce) - 1);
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
syscall(1, 1, "FLAG_READ:", 10);
syscall(1, 1, buf, n);
syscall(1, 1, "\n", 1);
