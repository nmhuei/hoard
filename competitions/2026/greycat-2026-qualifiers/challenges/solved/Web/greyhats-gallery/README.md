# Greyhats Gallery  ·  Web

## Challenge
> "We made a gallery for Greyhats memories. Upload your favorite photos, or a ZIP if you have a whole album."

http://localhost:34267 (operator-launched, time-limited instance)

## Handout
```
handout/
└── dist-greyhats-gallery/
    ├── docker-compose.yml
    ├── greyhats_gallery_image.tar.gz
    └── start.sh
```

## Analysis
Node/Express photo gallery (`node src/server.js`, workdir `/app`, runs as appuser uid 1001 via gosu). Goal: read the flag installed by the entrypoint at `/flag-<20 hex>.txt` (mode 0444 root:root, world-readable, RANDOM name; `FLAG` env unset before exec; `/` is `chmod go-w` but still listable r-x by others).

Remote: operator-launched, time-limited instance (local compose maps `34267:3000`). Build and test the full chain OFFLINE against the handout image, then signal operator to launch and connect once.

App internals (from extracted image):
- `GET /` render index · `POST /upload` multer (ext allowlist photo|zip); zips → `execFile unzip -o <zip> -d /app/uploads` · `GET /photos/*` reads file (follows symlink) but requires photo-ext AND image magic-byte match · `POST /photos/delete` · `GET /*` → `template = req.path.replace(/\//g,"")` (slashes stripped) → `res.render(template)`.
- **Backdoored `node_modules/ejs/lib/ejs.js`** (diff vs pristine 3.1.10): allowlist `_0x9` = `/app/views/{index,upload,error}.ejs`; `a0(f)` = `path.resolve(f) ∈ allowlist`. `renderFile`: allowlisted → EJS-compiled; non-allowlisted → `a1` raw read (utf8 read → `a2` → arbitrary file READ). `a2(content)` **throws if content contains "grey"**. The 3 allowed templates are root:root 0644, `/app/views` is `drwxrwxr-t` sticky (appuser can CREATE files but not overwrite/delete root-owned ones); they contain NO `include()`.

## Dead ends
- **EJS code execution via `render`** — blocked by `a0`: only index/upload/error compile, those 3 are immutable; slashes stripped so no `X/../index` path-confusion; symlinked template names are a1-raw-read, not executed.
- **Flag READ via `a1` raw-read** — blocked by `a2`: any content containing "grey" throws. `GET /flag<correct-name>` → 500 "Template rejected".
- **Flag READ via `/photos/*`** — blocked by image magic-byte check (`grey{` is not a valid image header).
- **Flag NAME discovery** — no directory-listing primitive: gallery lists photo-ext only, flag is `.txt`, `a1` reads files not dirs; `readdir('/')` needs code exec.
- **Overwrite `ejs.js`** — even if writable, running process already `require`d it (no re-require).
- **Simple `../` traversal upload** (`trav.zip`) — did not bypass the immutable-template + a0 gate.
- **Prototype-pollution / EJS option injection** — multer 2.1.1 null-proto body; qs 6.15.2 hardened; render locals are fixed keys; no merge/assign of user input. All gadgets unreachable.
- **Module-plant via `require(ext)` view-engine** — none of the appuser-writable dirs are in any require-resolution path.
- **Hardlink to flag** — EPERM (protected_hardlinks=1, non-owner+no-write).
- **FIFO/char/block via unzip** — unzip 6.00 makes them regular empty files.
