# Beyond the Homepage · web · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{d3v3l0peR_t001s}`

## Challenge

> "There's more to what you see..."

Remote: `https://6ox3t3alzl51.boroctf.com/`

No handout files — remote/description-only challenge.

## Recon

The challenge title ("Beyond the Homepage") and description ("There's more to what you see") both hint that the visible rendered page is not the full picture. The hint "use a tool a developer might use" points directly to **View Page Source** or browser **Developer Tools**.

There are no handout files to analyse. The only attack surface is the served HTML at the root `/`.

## Vulnerability / key insight

The flag was embedded as an **HTML comment** in the `<head>` of the homepage:

```html
<!--boroCTF{d3v3l0peR_t001s}-->
```

This is the classic beginner web pattern: **sensitive data hidden in HTML comments**. Browsers render the visible DOM but strip comments from the displayed output — so the flag is invisible to casual browsing but immediately visible in the page source. Web developers routinely leave debug notes, credentials, or (in CTF contexts) flags in HTML comments, accidentally or deliberately. The key technique is to always inspect raw HTML, not just the rendered view.

General lesson: for any "web reconnaissance" challenge, the standard first moves are:

1. **View page source** (`Ctrl+U` / `Cmd+U` in browser, or `curl -s <url>`) — catches HTML comments, embedded scripts, meta tags.
2. **Check `robots.txt`**, `/.git/`, `/sitemap.xml`, etc. — other common hidden-information locations.
3. **Open DevTools** (Network, Sources, Console tabs) — catches JS source maps, XHR responses, console log leaks.

Here only step 1 was needed.

## Exploitation

The full solve is a single `curl` command — no scripting required:

```bash
curl -s https://6ox3t3alzl51.boroctf.com/ | grep -o 'boroCTF{[^}]*}'
```

Output:

```
boroCTF{d3v3l0peR_t001s}
```

The `-o` flag on `grep` prints only the matched substring. The regex `boroCTF{[^}]*}` matches the flag format: literal `boroCTF{`, then any characters that are not `}`, then `}`.

Alternatively, in a browser: open `https://6ox3t3alzl51.boroctf.com/`, press `Ctrl+U` (View Source), and search for `boroCTF`.

No authentication, no exploitation, no handout — purely reading the served HTML.

## Flag & lesson

```
boroCTF{d3v3l0peR_t001s}
```

The challenge collapses immediately once you look at the raw HTML instead of the rendered page. For any web recon warmup: always `curl` (or View Source) before trying anything more complex — data hidden in HTML comments is invisible to browsers but trivially exposed in the source.
