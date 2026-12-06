# r3chat  ·  Misc

## Challenge

_ret2shell challenge id `26` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### r3chat

A sexy girl is waiting for u ...

Attachment password: `cTl5hwoP67swmMxI`

### Attachment:

[Google Driver](https://drive.google.com/file/d/14aDaFsoe9Fbcei2nChDGYO3Yr8u1Nqun/view?usp=drive_link)

[Baidu Pan](https://pan.baidu.com/s/1GfFrUNG9a7kJhp3pZcLzng?pwd=R326)

## Handout

`r3chat.zip` (152MB, from Google Drive; pw `cTl5hwoP67swmMxI`) → Electron app (R3Chat-Setup.exe + .deb) + `bot/` (Dockerfile, readflag.c, entrypoint) + docker-compose. Client-side/bot challenge. No platform attachment.

**Remote:** spin up via `POST /api/game/1/challenge/26/instance`, then `GET /api/game/1/instance` → `exposed_ports[].address`. See comp README 'ret2shell API map'.

## Analysis

## Dead ends


> _Note: handout `r3chat.zip` is gitignored (size >GitHub limit) — re-download from the platform._
