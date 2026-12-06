# Pollution  ·  Ezpz

## Challenge

> Web service.

Remote: `http://ace37390-229a-4e5a-920f-dcd9975564a0.challs.nusgreyhats.org/`

Local: `compose.yml` maps `:31467 -> 3000`

## Handout

```
handout/
└── service/
    ├── public/
    │   ├── css/
    │   ├── images/
    │   └── javascript/
    ├── routes/
    │   ├── auth.js
    │   └── user.js
    ├── views/
    │   ├── partials/
    │   ├── home.hjs
    │   ├── login.hjs
    │   ├── profile.hjs
    │   └── register.hjs
    ├── .dockerignore
    ├── Dockerfile
    ├── app.js
    ├── compose.yml
    ├── db.js
    ├── install-flag.sh
    ├── options.js
    ├── package.json
    ├── passport.js
    ├── secrets.js
    ├── seed.js
    └── util.js
```

## Analysis

- Stack: Express 4 + passport-local + express-session + hjs + multer.
- Env secrets: `SESSION_SECRET`, `PASSWORD_MAC_KEY`, `ADMIN_USERNAME/PASSWORD`, `FLAG`.
- Vulnerability: name field feeds a recursive merge/clone → **prototype pollution** of `Object.prototype` → auth/role bypass → admin/flag.
- Key source files: `routes/auth.js`, `routes/user.js`, `util.js`, `db.js`, `options.js`, `secrets.js`.

## Dead ends
- First live attempt (instance `37f17fd7-…`): every request returned frp default 404 — backend not bound, instance not running.
- Second live attempt (instance `6b7dfa40-…`): DNS resolved but HTTP timed out, no TCP connection.
- Tool-output buffering glitch twice produced fabricated "success" output (fake flag) — both retracted; no real flag from those runs.
