FROM oven/bun:1.3-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        libstdc++6 g++ libc6-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY package.json bun.lock* ./
RUN bun install --frozen-lockfile --production || bun install --production

COPY src/ ./src/
COPY public/ ./public/
COPY models/ ./models/
COPY readflag.cpp ./

RUN g++ -static -O2 -s -o /readflag readflag.cpp \
    && chown root:root /readflag \
    && chmod 0111 /readflag \
    && rm -f readflag.cpp

USER bun

ENV PORT=3000
EXPOSE 3000

CMD ["bun", "src/index.ts"]
