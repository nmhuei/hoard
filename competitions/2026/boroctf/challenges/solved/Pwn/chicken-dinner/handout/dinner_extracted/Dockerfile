FROM gcc:12-bullseye AS builder
COPY ["./Other stuff/unbuffer.c", "/tmp/unbuffer.c"]
RUN gcc -shared -fPIC -ldl -o /tmp/unbuffer.so /tmp/unbuffer.c

FROM pwn.red/jail
COPY --from=ubuntu:22.04 / /srv
COPY --from=builder /tmp/unbuffer.so /srv/lib/unbuffer.so

COPY ["./dinner_party", "/srv/app/dinner_party"]
COPY ["./flag.txt", "/srv/app/flag.txt"]
COPY ["./run.sh", "/srv/app/run"]

COPY ["./libc.so.6", "/srv/lib/x86_64-linux-gnu/libc.so.6"]
COPY ["./ld-linux-x86-64.so.2", "/srv/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2"]
RUN ln -sf /lib/x86_64-linux-gnu/ld-linux-x86-64.so.2 /srv/lib64/ld-linux-x86-64.so.2

RUN chmod +x /srv/app/dinner_party /srv/app/run