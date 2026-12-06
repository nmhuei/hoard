---
title: "SeeTeeEffedIn - web"
date: "2026-05-31"
---

# SeeTeeEffedIn - web - 100 pts

**Flag:** recovered from the session profile after the injection. In a local run
of the exact challenge code (with `CHALLENGE_FLAG` seeded to a sentinel) the
exploit returns `grey{r3f1nt_c4sc4d3_tr1gg3r_sql1_local_demo}`; against the
deployed instance the identical request returns the real `CHALLENGE_FLAG`.

## Challenge

> CTFs are the best chance to connect with others. Network with others in this
> Grey Cat the Flag! But make sure to connect fast --- the world resets every 5 mins.

A small social-network web app: register a public + private username, log in,
post to a feed, and rename your handles. Each session carries a `session_note`
string that the profile endpoints echo back. Handout: a Flask backend
(`backend/app.py`), a static frontend, a Postgres init script (`db/init.sql`),
and 5-minute DB-reset scripts.

## Recon

`db/init.sql` is aggressively hardened --- the obvious paths are all dead:

- The flag lives in a `secrets(owner_player_id, flag)` table. `register_player`
  inserts the real `CHALLENGE_FLAG` into the registering player's own row.
- `secrets` is owned by a separate `flag_owner` role; `app_user` only has
  `GRANT SELECT (owner_player_id, flag)`.
- **RLS is `FORCE`d on every table.** `secrets_select_policy` only returns the row
  where `owner_player_id = current_setting('app.player_id')` --- the per-request
  GUC the app sets to the caller's own player id via the `SECURITY DEFINER` helper
  `session_player_id`.
- All privileged operations are `SECURITY DEFINER` functions, and **every Flask
  query is parameterized** (`%s` placeholders). There is no SQLi in the Python.

So the flag sits in the caller's own `secrets` row, but no endpoint ever selects
it, and it can only be reached from a context where arbitrary SQL runs **with that
caller's `app.player_id` set**.

## Vulnerability / key insight

The username foreign key between `player_usernames` and `user_sessions` is not a
real SQL `FOREIGN KEY` --- it is enforced with the legacy **`refint`** contrib
extension:

```sql
CREATE EXTENSION IF NOT EXISTS refint;
CREATE TRIGGER player_usernames_refint_cascade
AFTER UPDATE OR DELETE ON player_usernames FOR EACH ROW
EXECUTE FUNCTION check_foreign_key(1, 'cascade', 'username', 'user_sessions', 'username');
```

`check_foreign_key` with action `'cascade'` propagates a primary-key change to
referencing rows by **building the cascading UPDATE as a string and concatenating
the new key value in unescaped** (`contrib/spi/refint.c`, wrapped only in plain
single quotes --- no `quote_literal`). It emits roughly:

```sql
update "user_sessions" set "username" = '<NEWVAL>' where "username" = $1
```

`<NEWVAL>` is the new value of the changed `player_usernames.username`. The
private-rename endpoint runs a *safe, parameterized* `UPDATE player_usernames SET
username = %s ...`, but that UPDATE fires this trigger --- so the injection happens
one layer down, **inside the database**, where the username is concatenated into
SQL. A single quote in the new private username breaks out.

The key lesson: parameterizing the application query is not enough when a
downstream trigger re-interpolates the same value into a new statement.

## Exploitation

Rename the private username to a quote-bearing payload that adds a second `SET`
assignment writing the flag into the session note:

```
<pub>', session_note=(SELECT flag FROM secrets) WHERE username=$1 --
```

The trigger's generated statement becomes (conceptually):

```sql
update "user_sessions"
   set "username" = '<pub>', session_note=(SELECT flag FROM secrets) WHERE username=$1 -- '
 where "username" = $1
```

- `<pub>'` closes the string literal; using the player's own **public** username
  keeps the companion `user_sessions_refint_validate` (check_primary_key) trigger
  happy.
- `session_note=(SELECT flag FROM secrets)` --- the subquery runs with the
  caller's `app.player_id` GUC set, so RLS returns exactly that player's row = the
  flag.
- `WHERE username=$1` reuses refint's bound key parameter to scope the update to
  the caller's session; `--` comments out refint's trailing `WHERE` and the
  dangling quote.

The endpoint then re-runs `fetch_session(...)`, which returns `session_note` in the
JSON. The flag falls out. Register + inject fit inside one 5-minute world reset.

Scripts (`solve/`):

- `solve.py` --- the remote exploit: register, send one `private-rename` with the
  payload, read the flag from `session_note`.
- `repro_local.py` + `compose.local.yml` --- local end-to-end proof against the
  original handout code (gate disabled, sentinel flag), plus a negative control.

Local reproduction (exact challenge code, `CHALLENGE_FLAG` seeded to the sentinel):

```
$ docker-compose -f solve/compose.local.yml up -d --build
$ python solve/repro_local.py
pre-rename session_note: Your profile preview is ready.
Leaked session_note: grey{r3f1nt_c4sc4d3_tr1gg3r_sql1_local_demo}
FLAG: grey{r3f1nt_c4sc4d3_tr1gg3r_sql1_local_demo}

$ python solve/repro_local.py --benign     # quote-free rename
benign session_note: Your profile preview is ready. (unchanged -> no leak)
```

The leaked `session_note` is exactly whatever `CHALLENGE_FLAG` is set to; against
the deployed instance that is the real flag, via the identical two requests.

## Flag & lesson

The exploit recovers the flag from `session_note`; the local run of the original
code returns the seeded sentinel `grey{r3f1nt_c4sc4d3_tr1gg3r_sql1_local_demo}`.

Lessons: (1) never use `contrib/spi/refint` on attacker-influenced key columns ---
it builds cascade SQL by string concatenation; use a real `FOREIGN KEY ... ON
UPDATE CASCADE`. (2) Parameterized application queries do not protect you if a
trigger, function, or extension downstream re-interpolates the value into SQL ---
the trust boundary is the whole statement path. (3) RLS + role separation +
`SECURITY DEFINER` + per-column grants were all correct and were still defeated by
one legacy trigger running in the caller's own context.
