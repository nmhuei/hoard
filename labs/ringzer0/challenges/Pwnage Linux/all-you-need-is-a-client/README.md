# All You Need Is a Client  ·  8 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **8** points · author **Mr.Un1k0d3r (Trustwave CTF 2020)**. [Challenge page](https://ringzer0ctf.com/challenges/329) (login required).

> We tried to talk to this proprietary service but we can't figure out the right structure. Their online documentation only provided the following information regarding the protocol structure. #define MAGIC 0x50494843 #define DATA_MAX_SIZE 512 #define MAX_FILE_SIZE 32768 #define SESSION_PATH "/session/" typedef struct _PACKET { int magic; int type; int session; long callback; void* data[DATA_MAX_SIZE]; } PACKET; typedef struct _READ_PACKET { int offset; int fd; int fd_defined_length; int length; char path[DATA_MAX_SIZE]; } READ_PACKET; enum packet_type {HELLO = 0x100, AUTH = 0x129, AUTH_SUCCESS = 0x777, READ = 0x132, RUN = 0x498, ERROR = 0x666}; A read packet is expecting the READ_PACKET as the data in the PACKET structure. host: challenges.ringzer0ctf.com port: 10329

## Handout
```
handout/    (none — self-contained / remote challenge)
```
