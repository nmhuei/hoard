FROM gcc:14 AS readflag
COPY readflag.c /readflag.c
RUN gcc -static -O2 -o /readflag /readflag.c

FROM node:24-trixie-slim

RUN apt-get update \
  && apt-get install -y --no-install-recommends ca-certificates fontconfig fonts-dejavu-core \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY package*.json ./
RUN npm ci --omit=dev

COPY main.js ./
COPY public ./public

COPY --from=readflag --chown=root:root --chmod=0111 /readflag /readflag

ENV NODE_ENV=production
ENV PORT=8080

EXPOSE 8080

USER node

CMD ["node", "main.js"]
