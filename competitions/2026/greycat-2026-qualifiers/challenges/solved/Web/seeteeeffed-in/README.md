# SeeTeeEffedIn  ·  Web

## Challenge

> CTFs are the best chance to connect with others. Network with others in this Grey Cat the Flag! But make sure to connect fast - the world resets every 5 mins.

Remote (team token):

```text
http://challs.nusgreyhats.org:34567?token=tt_0N2QPl7lE9x9XLcYQOThVxwsOsMjxgRvvUysQGSZPxo
```

## Handout

```
handout/
└── dist-seeteeeffed-in.zip
└── dist-seeteeeffed-in/
    ├── backend/
    │   ├── Dockerfile
    │   ├── app.py
    │   └── requirements.txt
    ├── db/
    │   └── init.sql
    ├── frontend/
    │   ├── app.js
    │   ├── auth.html
    │   ├── index.html
    │   ├── network.html
    │   ├── profile.html
    │   └── styles.css
    ├── scripts/
    │   ├── auto-reset.sh
    │   └── reset-db.sh
    ├── compose.yml
    └── docker-compose.yml
```

## Analysis

- Solved externally by teammate (gpt-5.5-thinking); production flag not captured locally.
- Method reproduced locally by claude/opus against the original handout code (sentinel flag only).
- Stack: Flask backend, static frontend, Postgres, Docker Compose; DB resets every 5 minutes.
- Remote now returns 403 "Challenge already solved" (team-token gate).

## Dead ends

- Live remote returns 403 "Challenge already solved" after team-token gate resolves to solved — cannot re-pull production flag without a fresh unsolved token (would require touching CTFd, forbidden).
