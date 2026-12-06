# Red Flag  ·  Web

## Challenge

> "We got Claude to build our new CRM, but it seems there are some (many) bugs in it."

Remote: operator-launched, time-limited frp instance (`http://<host>:34367`).

## Handout

```
handout/
└── dist-red_flag/
    ├── docker-compose.yml
    ├── red_flag_image.tar.gz
    └── start.sh
```

## Analysis

- Go (go1.24.13) static binary `/crm`, Alpine, runs as appuser. Flag written to a RANDOM-named `/flag-<20hex>.txt` (0444, world-readable) then FLAG env unset. Need a directory-listing primitive on `/` to discover the name, plus a file read.
- Handlers: auth, customers, deals, notes, files (upload/download), email_templates (preview→SSTI?), webhooks (test→SSRF?), activities, admin, tags. `utils/obfuscation.go` + `http_strings.go` suspicious.
- `docker-compose.yml` maps 34367:8080, sets FLAG env. Helper `redflag-codex-local` must stay up on `:34380` (mints the cross-instance token).

## Dead ends

- `/api/debug/info` & `/api/debug/health` are debug-only routes (404 in production) — no use.
- No directory-listing primitive in the app: no `os.ReadDir`/`Readdir`/`filepath.Glob`/`Walk`/`WalkDir`/`Stat`/`http.FileServer` caller. gin `Static` uses neutered `onlyFilesFS`.
- `/proc/1/environ` has no FLAG (entrypoint unsets it before exec). Env-leak dead on remote.
- SSTI (`/email-templates/:id/preview`, text/template) — data is `map[string]string`, FuncMap string-only → inert.
- SQLi (ExportReport `fmt.Sprintf` SQL) — driver is `modernc.org/sqlite`, no `fsdir`/`readfile` → can't list `/`.
- Password-reset deterministic token — reset says "already used"; irrelevant (cross-instance JWT is cleaner).
