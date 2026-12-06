# If n00bcak could dream  ·  Web · 100 pts

## Challenge

**Remote:** `http://challs.nusgreyhats.org:33067`

If n00bcak could dream, would he be dreaming about AI models? Free flags? Or the next post-quantum cryptographic algorithm? Who knows...

## Handout

- `dist-if_n00bcak_could_dream.zip`

## Analysis

- Codex attempt 01 found the intended duplicate-parameter parser confusion: unauthenticated `POST /dream/` validates credentials with Django `request.POST.get("user")` (last duplicate wins) but forwards the raw body through a Werkzeug `MultiDict` to Flask (first duplicate wins). Registering a throwaway user, then posting `user=n00bcak&user=<throwaway>&password=<pw>&text=<nonce>` authenticates as the throwaway while fetching `n00bcak`'s backend dream. The exploit is `solve/attempt-codex-01/solve.py`; nonce rerun `VERIFY-codex01-ifn00bcak-20260629-01` reproduced the recorded candidate flag.
