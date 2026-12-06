# Next Challenge · Pwn · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{0nLinE_C@ts*}`

## Challenge

> Psst...I've been hearing some rumors about this special command called nc. I don't know what it is so I have to assume it means Next Challenge ... right??
> Maybe that MAN has more answers.

Remote: `nc thww9zyp6ygt.boroctf.com 19350`

No handout files — remote/description-only.

## Recon

The challenge description is deliberate misdirection: it hints at reading the `man` page for `nc` and implies the challenge is about the netcat command itself. There are no handout files. Connecting to the service reveals a "VULNBOT" banner that accepts text commands.

Running `nc thww9zyp6ygt.boroctf.com 19350` and exploring shows a help/menu system with two branches:

- `cheese` — troll path: returns "YOU HAVE BEEN DUPED"
- `flag` — prompts: "Are you SURE you don't want to see what the Cheese option does? (y/n)"

Answering `y` to the confirmation returns: "FINE. I guess if you insist." followed by the flag. Answering `n` loops back to the prompt.

## Vulnerability / key insight

This challenge has no real vulnerability in the binary-exploitation sense. The "Pwn" category label is part of the joke — the actual challenge is a **menu enumeration / social-engineering CTF**, where the flag is simply gated behind interactive menu navigation.

The general lesson here is: **always explore all reachable states in a remote service before reaching for heavyweight tools**. When there is no binary handout, there is nothing to decompile or overflow; instead, map the service's interaction surface by trying every option. The cheese vs. flag dichotomy is also a classic "wrong choice" trap — choose the obvious option (`flag`), then confirm it despite the discouraging prompt.

Secondary lesson: **raw Python sockets are more reliable than host-side `nc` for scripting** — `nc` in buffering-heavy environments may not display received data until the connection closes, making interactive scripting awkward. A short `recv` loop with a small sleep reads each response cleanly.

## Exploitation

No binary analysis or memory corruption required. The full solution:

1. Connect to the service.
2. Send `flag\n`.
3. Receive the confirmation prompt.
4. Send `y\n`.
5. Receive and extract the flag.

Final solve script (`solve/attempt-claude-01/solve.py`):

```python
#!/usr/bin/env python3
import socket, time, re

HOST, PORT = "thww9zyp6ygt.boroctf.com", 19350

def rd(s):
    time.sleep(0.6); out=b""; s.settimeout(3)
    try:
        while True:
            d=s.recv(4096)
            if not d: break
            out+=d
    except Exception:
        pass
    return out

s=socket.socket(); s.settimeout(8)
s.connect((HOST,PORT))
print(rd(s).decode(errors="replace"))
s.sendall(b"flag\n"); print(rd(s).decode(errors="replace"))
s.sendall(b"y\n"); r=rd(s)
print(r.decode(errors="replace"))
m=re.search(rb"boroCTF\{[^}]*\}", r)
print("FLAG:", m.group().decode() if m else "NONE")
s.close()
```

Flag verified from two clean connections.

## Flag & lesson

```
boroCTF{0nLinE_C@ts*}
```

The challenge title "Next Challenge" and the `nc` man-page hint are pure misdirection. The actual solve is: connect → pick `flag` → confirm with `y`. The lesson: on a remote-only Pwn with no binary, your first move is **enumerate the menu**, not read man pages. Script with raw sockets for reliable buffering when `nc` itself is flaky.
