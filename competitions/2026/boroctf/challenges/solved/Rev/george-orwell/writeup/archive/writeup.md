# George Orwell · Rev · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{AHK_1s_lIs+eni4g}`

## Challenge

> Big Brother says: We're always watching. Your words, no matter how silent, will be heard.
>
> **Note** — This challenge simulates real malware but contains **NO** malicious payloads.

Single offline handout: `big_brother` (892.5 KB). No remote service.

## Recon

`file big_brother` → PE32 GUI executable (Intel 80386, MS Windows). The title "George Orwell" and the flavour text ("always watching", "words will be heard") hint at a keylogger. Checking the import table confirms it: the binary imports `GetAsyncKeyState`, `keybd_event`, and clipboard APIs — classic keylogger surface. The string `AutoHotkey` also appears, which immediately identifies the binary as a **compiled AutoHotkey (AHK) script** (the AHK runtime compiles `.ahk` source into a self-contained PE that bundles the interpreter alongside the script text).

Crucially, compiled AHK binaries embed the original script **as plaintext** inside the PE. Running `strings big_brother` (or `strings -a` for all sections) dumps the embedded source and reveals:

```
SendMode Input
:*:iloveboroctf::
secret := Chr(98) . Chr(111) . Chr(114) . Chr(111) . Chr(67) . Chr(84) . Chr(70) . Chr(123)
secret := secret . Chr(65) . Chr(72) . Chr(75) . Chr(95) . Chr(49) . Chr(115) . Chr(95)
secret := secret . Chr(108) . Chr(73) . Chr(115) . Chr(43) . Chr(101) . Chr(110) . Chr(105)
secret := secret . Chr(52) . Chr(103) . Chr(125)
MsgBox, 64, System Notification, Access Granted!`n`nFlag: %secret%
```

This is the entire attack surface. No execution needed.

## Vulnerability / key insight

The challenge uses two layered "obfuscations", both trivially reversible:

1. **AHK hotstring trigger** — `:*:iloveboroctf::` registers a hotstring: whenever a user types `iloveboroctf`, AHK fires the block below it. The flag is never shown unless you trigger it. The "malware simulation" angle is that in real life a keylogger would exfiltrate typed text silently; here the binary listens for a specific phrase instead.

2. **`Chr()` encoding** — the flag is assembled from decimal ASCII codepoints via AHK's `Chr()` function (identical to Python's `chr()`). This is a minimal obfuscation: it hides the flag from a naive grep but is completely reversible — just map each decimal integer to its ASCII character.

The general lesson: **compiled script runtimes (AutoHotkey, AutoIt, .NET, etc.) typically embed their source or IL in plaintext**. `strings` is often enough; dedicated decompilers (`AHKDecompiler`, `dnSpy`, `ilspycmd`) go further. Recognise the runtime from imports/file markers, then target its embedded-source section rather than reversing native code.

## Exploitation

No dynamic execution was required. Pure static decode:

```python
# decode the Chr() codepoints from the embedded AHK source
codepoints = [
    98, 111, 114, 111, 67, 84, 70, 123,   # boroCTF{
    65, 72, 75, 95, 49, 115, 95,           # AHK_1s_
    108, 73, 115, 43, 101, 110, 105,       # lIs+eni
    52, 103, 125                            # 4g}
]
flag = ''.join(chr(c) for c in codepoints)
print(flag)  # boroCTF{AHK_1s_lIs+eni4g}
```

Steps reproduced from scratch:

1. `file big_brother` — identify as Windows PE32 (compiled AHK).
2. `strings big_brother | grep -A 20 'iloveboroctf'` — extract the hotstring block.
3. Copy the `Chr()` codepoint sequences and run the decoder above (or evaluate manually).
4. Flag out: `boroCTF{AHK_1s_lIs+eni4g}` (length 25).

Glyph note: `lIs` = lowercase-`l`, uppercase-`I`, lowercase-`s`; `+` is a literal plus; `1` and `4` are digits. Theme: "AHK is listening".

## Flag & lesson

```
boroCTF{AHK_1s_lIs+eni4g}
```

`strings` on a compiled AutoHotkey binary dumps the embedded source verbatim. Any `Chr()` sequence in AHK is just `chr()` in Python — decode it in five lines. For script-runtime challenges: identify the runtime from imports/strings, locate the embedded source, and decode any character-encoding tricks statically rather than running Windows-only binaries.
