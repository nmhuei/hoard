# dbench_jumbf  ·  Pwn

## Challenge

> C2PA Content Credentials validation service. Upload a JPEG and it will parse the embedded JUMBF metadata to verify the image's provenance chain. The flag is in `/flag.txt` on the server.

Remote: `nc challs.nusgreyhats.org 32167` — interactive text protocol:
```
-> "jpeg size> "   enter size (decimal); 0 disconnects
-> "jpeg hex> "    enter JPEG bytes as hex
<- parsed JUMBF metadata, then "done"
```
Helper: `python3 handout/submit_sample.py <host> <port>` sends `sample_c2pa.jpg`.

## Handout

```
handout/
├── dbench_jumbf/
│   ├── include/
│   │   ├── db_binary_file_desc_box.h
│   │   ├── db_box.h
│   │   ├── db_free_box.h
│   │   ├── db_jumbf_box.h
│   │   ├── db_jumbf_desc_box.h
│   │   ├── db_jumbf_lib.h
│   │   ├── db_uuid_box.h
│   │   └── dbench_jumbf.h
│   ├── src/
│   │   ├── db_binary_file_desc_box.cpp
│   │   ├── db_box.cpp
│   │   ├── db_free_box.cpp
│   │   ├── db_jumbf_box.cpp
│   │   ├── db_jumbf_desc_box.cpp
│   │   ├── db_uuid_box.cpp
│   │   └── dbench_jumbf.cpp
│   ├── CMakeLists.txt
│   └── LICENSE.txt
├── libc/
│   ├── ld-linux-x86-64.so.2
│   ├── libc.so.6
│   ├── libgcc_s.so.1
│   └── libstdc++.so.6
├── Dockerfile
├── Makefile
├── README.md
├── THIRD_PARTY_LICENSES.md
├── docker-compose.yml
├── flag.txt
├── run
├── sample_c2pa.jpg
├── server
├── server.cpp
├── solve_server
└── submit_sample.py
```

## Analysis

- `server`: x86-64 PIE, dynamically linked, with debug_info, not stripped. Jail: `pwn.red/jail`, 60s, 16 pids, 128M.

## Dead ends

- Service at `challs.nusgreyhats.org:32167` was accepting TCP but sending 0 bytes during exploit development (~12:45 on 2026-05-30); codex had to re-poll and eventually extracted the live flag once service became responsive.
- Early libc leak scan was too narrow (`0x7fff...` only); codex fixed this.
