# SeeTeeEffedIn  (Web — 100)

**Flag:** _real flag not captured locally; a seeded-sentinel local run returns_ `grey{r3f1nt_c4sc4d3_tr1gg3r_sql1_local_demo}`.

## 1. Solve script
- `solve.py` — the remote exploit. Registers a throwaway user, then sends one
  `POST /api/profile/private-rename` whose new private username is the injection
  payload `<pub>', session_note=(SELECT flag FROM secrets) WHERE username=$1 --`,
  then reads the flag back out of `session_note` in the response. Register +
  inject in one shot to fit the 5-minute world reset.
- `repro_local.py` + `compose.local.yml` — local end-to-end proof against the
  exact handout code. `compose.local.yml` builds `backend/` + `db/init.sql` with
  the team-token gate disabled (`TEAM_TOKEN_GATE_ENABLED=false`) and a seeded
  sentinel `CHALLENGE_FLAG`; `repro_local.py` runs the same register→inject and
  prints the leaked flag, plus `--benign` for the negative control (a quote-free
  rename leaks nothing).

## 2. TL;DR — vulnerability & solution
A hardened Postgres backend: RLS `FORCE`d on every table, `secrets` owned by a
separate `flag_owner` role, per-column grants, all privileged ops in
`SECURITY DEFINER` functions, and every Flask query parameterized — no app-layer
SQLi. The flag is in a per-player `secrets` row (RLS keyed on the `app.player_id`
GUC), but no endpoint selects it. The hole is **inside Postgres**: the username
FK is enforced with the legacy `refint` contrib extension, whose
`check_foreign_key(..., 'cascade', ...)` trigger builds the cascading
`UPDATE user_sessions SET username = '<newval>' ...` by **string-concatenating the
new key value unescaped** (`contrib/spi/refint.c`). The *parameterized*
`UPDATE player_usernames` behind the private rename fires that trigger, so a `'`
in the new private username breaks out one layer down. The payload adds a second
assignment `session_note=(SELECT flag FROM secrets)` — the subquery runs with the
caller's `app.player_id` set, so RLS returns that player's flag, and the endpoint
echoes `session_note` back. A local run of the original code leaks the exact
seeded sentinel; a quote-free rename leaks nothing.

## 3. Model & time
Solved with **GPT-5.5 Thinking** — ~2 hours total.

## 4. Steering / prompts (chain-of-thought)
- "Every query is parameterized and RLS/role separation looks airtight — so the
  SQLi isn't in the app. Read `db/init.sql`: what enforces the username foreign
  key?"
- "It uses the `refint` contrib extension, not a real FK. `check_foreign_key`'s
  cascade builds the `UPDATE user_sessions` by string-concatenating the new
  username — that's the injection sink, and the safe parameterized rename triggers
  it."
- "Set the new private username to `<pub>', session_note=(SELECT flag FROM
  secrets) WHERE username=$1 --`: close the literal with the public username
  (keeps the check_primary_key validator happy), append a second SET that reads
  the RLS-scoped flag, reuse refint's `$1` to scope the row, `--` kills the
  trailing clause."
- "Prove it by rebuilding the handout stack in Docker with a seeded sentinel
  `CHALLENGE_FLAG`, running register→inject, and confirming `session_note` comes
  back as exactly that sentinel; add a quote-free rename as a negative control."
