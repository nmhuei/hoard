FROM gcc:12-bullseye AS builder
COPY unbuffer.c /tmp/unbuffer.c
RUN gcc -shared -fPIC -ldl -o /tmp/unbuffer.so /tmp/unbuffer.c

FROM pwn.red/jail
COPY --from=ubuntu@sha256:4f838adc7181d9039ac795a7d0aba05a9bd9ecd480d294483169c5def983b64d / /srv
COPY --from=builder /tmp/unbuffer.so /srv/lib/unbuffer.so
COPY ["chal", "/srv/app/chal"]
COPY flag.txt /srv/app/flag.txt
RUN chmod +x /srv/app/chal
COPY ["run.sh", "/srv/app/run"]
RUN chmod +x /srv/app/run
COPY ["libc.so.6", "/srv/lib/x86_64-linux-gnu/libc.so.6"]
COPY ["ld-linux-x86-64.so.2", "/srv/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2"]
RUN chmod +x /srv/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2
RUN ln -sf /lib/x86_64-linux-gnu/ld-linux-x86-64.so.2 /srv/lib64/ld-linux-x86-64.so.2