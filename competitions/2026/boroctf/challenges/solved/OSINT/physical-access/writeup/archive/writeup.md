# Physical Access >> · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{sethc.exe}`

## Challenge

> Help!! I forgot my password and got locked out of my Windows PC!
> I need to get back in, what can I do?!
> What is one of the two files I can exploit in order to get back into my PC?
>
> Flag format: `boroCTF{explorer.exe}`

No handout. Pure knowledge/OSINT question about a well-known Windows local privilege-escalation / password-bypass technique.

## Recon

No files, no binary, no remote service. The challenge is a direct question about a classic Windows physical-access attack primitive. The example flag format (`boroCTF{explorer.exe}`) hints the answer is a Windows `.exe` filename.

Key constraints extracted from the prompt:

- "Locked out" of a Windows PC with a forgotten password.
- Attacker has **physical access** (hence the challenge title).
- There are **two files** that can be exploited to regain access.
- Answer must be one of those two filenames.

## Vulnerability / key insight

This is the **Sticky Keys / Utilman backdoor** — a well-documented Windows accessibility-feature bypass that has been in the wild since at least Windows XP and still works on unpatched or misconfigured systems today.

**The technique:** When Windows is at the lock screen (before any user is authenticated), pressing **Shift five times** launches `sethc.exe` (Sticky Keys), and pressing **Win+U** launches `utilman.exe` (Utility Manager / Ease of Access). Both binaries run as **SYSTEM** from the lock screen, with no prior login required.

An attacker with physical access can boot the machine from external media (USB/DVD), mount the Windows volume, and replace either file with `cmd.exe` (or another shell). On next boot, triggering the accessibility shortcut opens a SYSTEM-level command prompt at the lock screen. From there the attacker can:

- `net user <username> <newpassword>` — reset any local account password, or
- `net user hacker /add` + `net localgroup administrators hacker /add` — add a new admin account.

**The two files are:**

| File | Triggered by |
|---|---|
| `sethc.exe` | Shift × 5 at the lock screen |
| `utilman.exe` | Win+U at the lock screen |

Either filename is a valid answer. The flag uses `sethc.exe`.

**Why this works (general lesson):** Windows runs several accessibility helpers at the lock screen as SYSTEM before any user logs in. Those helpers are ordinary PE executables on disk — if an attacker can overwrite them (which physical access + a live USB trivially enables), they gain arbitrary SYSTEM code execution prior to authentication. This is a **pre-auth, physical-access** escalation; it bypasses Windows login entirely rather than cracking a password hash.

Defenders mitigate it with:
- BitLocker full-disk encryption (mounting the drive becomes useless without the key).
- Restricted boot order in BIOS/UEFI + Secure Boot (blocks the live USB).
- Windows Defender Credential Guard / tamper protection.

## Exploitation

This challenge required no script or binary interaction — it is a knowledge-recall question.

**Step 1 — Identify the attack surface.** "Forgot password, physical access, Windows" immediately points to the Sticky Keys / Utilman bypass.

**Step 2 — Name the two executables.** `sethc.exe` (Sticky Keys) and `utilman.exe` (Utility Manager).

**Step 3 — Format the flag.** The example flag `boroCTF{explorer.exe}` confirms the format is the bare `.exe` filename wrapped in `boroCTF{…}`.

Submitted: `boroCTF{sethc.exe}` — accepted.

## Flag & lesson

```
boroCTF{sethc.exe}
```

Physical access bypasses nearly all software security. On a Windows machine without BitLocker + Secure Boot, swapping `sethc.exe` or `utilman.exe` with `cmd.exe` via a live USB gives a SYSTEM shell at the login screen in minutes — no password cracking needed. Encrypt your disks.
