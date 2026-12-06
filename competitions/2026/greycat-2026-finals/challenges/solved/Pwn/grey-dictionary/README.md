# grey-dictionary  ·  Pwn · 984 pts

## Challenge

**Remote:** `nc challs.nusgreyhats.org 31467`

<https://www.dictionary.com/browse/dictionary>:



>  dictionaries

> 

>  1. a book or digital resource (such as Dictionary.com) containing a selection of words and information about their meanings, pronunciations,

>     etymologies, inflected forms, derived forms, etc., in either the same or another language; lexicon; glossary.

> 

>     an unabridged dictionary of English;

> 

>     a Japanese–English dictionary.

> 

>  2. a book or digital resource giving information on a particular subject or on a particular class of words, names, or facts, usually arranged alphabetically.

> 

>     a biographical dictionary;

> 

>     a dictionary of mathematics.

> 

>  3. Computers.

> 

>    a list of codes, terms, keys, etc., and their meanings, used by a computer program or system.

> 

>    a selection of words used by a piece of software, such as a word-processing program, to check the spelling of text entered.

>

>    a new vector to get remote code execution.

## Handout

- `dist-dictionary.zip`

## Analysis

- Codex attempt 01 recovered a high-confidence candidate via native extension-module loading rather than the intended `dict.grey()` primitive. The base64 script writes an embedded `/tmp/grey.so`; its ELF constructor runs during `dlopen` and calls libc `open/read/write` on `/app/flag.txt`, bypassing Python's `flag.txt` filters. Remote nonce-gated run printed `grey{oh_n0_d0nk3y_k0ng_g0t_ma_keys_6449710d406d}` with nonce `codex-so-verify-1782755770`.

## Dead ends

- `/proc/self/mem` patching worked on the local patched Python rebuild but failed remotely with read-only filesystem semantics for writable `/proc/self/mem`.
- `os.rename('/app/flag.txt', ...)` failed remotely: `/tmp` is cross-device and `/app` is read-only.
- `_io.FileIO`, `io.open_code`, `SourceFileLoader.get_data`, and `os.open` all failed remotely under the deployed filters.
