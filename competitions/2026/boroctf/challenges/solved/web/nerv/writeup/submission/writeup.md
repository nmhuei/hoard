# NERV — web — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{c0ngr@tulat!0nS*}`

## 1. Solve script

`solve/ssti.py` — authenticates as `ikari:eva01`, POSTs a Jinja2 payload to `/admin/reports`, and extracts the rendered output. Run:

```
python3 ssti.py "{{cycler.__init__.__globals__.os.popen('cat /flag.txt').read()}}"
```

## 2. TL;DR — vuln + how to solve (≤100 words)

`/admin/reports` (hinted by an HTML comment on `/dashboard` and `robots.txt`) has no authorisation check, so the clearance-2 `ikari` user can reach it. The POST handler does `render_template_string(f'<span>{query}</span>')` — raw f-string interpolation of user input — giving full Jinja2 SSTI. `{{7*7}}→49` confirms it. The Jinja2 `cycler` global exposes `__globals__['os']`, enabling RCE: `{{cycler.__init__.__globals__.os.popen('cat /flag.txt').read()}}` yields the flag.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, roughly 15–20 min.

## 4. Steering / particular prompts (chain of thought)

Standard web recon sequence: authenticated login with given creds → `robots.txt` + HTML comment recon → identify `/admin/reports` endpoint → probe for injection with `{{7*7}}` → confirm SSTI → use `cycler.__init__.__globals__.os` gadget for RCE → read `/flag.txt`. No filter bypass needed. `/sync-calc` was intentionally safe (float math only) and was deprioritised after one check.
