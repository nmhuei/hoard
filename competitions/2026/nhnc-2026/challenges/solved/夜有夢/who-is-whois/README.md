# Who is Whois？  ·  夜有夢 · 500 pts

## Challenge

**Remote:** `http://chal2.teagod.tech:8003/`

Who is Whois？
http://chal2.teagod.tech:8003/
> This is not a part of challenge don't break it

## Handout

_(none)_

## Analysis

- Codex attempt 01 solved path: `/api/whois` allows WHOIS option injection because spaces survive the input jail; `-h 127.0.0.1 -p 6379 ...` talks to local Redis. Redis `CONFIG SET dir /app/tpl` + `dbfilename <name>.tpl` + `SAVE` writes a Jinja template consumed by `/render?tpl=<name>`. The template jail blocks literal dangerous strings, but a safe template can pull `__class__`, `__init__`, `__globals__`, `__getitem__`, `__builtins__`, `__import__`, `popen`, `/flag`, and `read` from `request.args` to execute root `/flag`.
