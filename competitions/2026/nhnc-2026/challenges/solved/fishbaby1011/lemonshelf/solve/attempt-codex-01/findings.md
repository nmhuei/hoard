---
model: gpt-5.5
approach: Black-box web workflow recon of LemonShelf auth/submission/review surfaces
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.
- 2026-07-04: `solve/INBOX.md` was empty at session start. Challenge has no handout; real lane is live web app recon on `http://chal2.teagod.tech:3000/`.
- Recon fetch: public routes are `/`, `/books`, `/books/lemontea`, `/login`, `/register`; `/submit` redirects to login; `/admin` and generic `/api` routes 404.
- Auth workflow: registration with `username`/`password` works and lands on `/my-books`; submit form fields are `title`, `summary`, `author_note`, `content`. Client JS posts comments to `/api/books/<bookId>/comments` and auto-refreshes owner-view pending submissions.
- Rendering probe: `author_note` is raw HTML in `.author-note-self`; `summary` and `content` are escaped. First payload stayed draft because `/books/<id>/submit-review` requires an explicit POST.
- Review test: after POST to `/books/14/submit-review`, status became reviewed, but no callback/comment appeared. Need alternate lane; challenge prompt unusually emphasizes the official novel and author name.
- Novel scrape: no literal `NHNC{...}` in public chapters. Chapter 3 intentionally includes `192.168.10.45`, a base64-decoded `s3://medical-leak-bucket/encrypted-data/`, and `LGD`; may be clue text but not directly retrievable from public HTML.
- Comment API accepts authenticated JSON/form `POST /api/books/14/comments` and returns `{"ok":true}`; `GET` intentionally 404.
- Hardcoded same-origin XSS succeeded in admin/editor review context. Admin `/api/me` returned role `editor`, features `review_book`, `comment`, `site_config`, with links `/api/editor/reviews` and `/api/editor/config`.
- Editor config callback returned `{"siteName":"LemonShelf","reviewMode":"enabled","secretEndpoint":"/api/admin/flag"}`.
- Final admin callback fetched `/api/admin/flag` and posted `NHNC{T3AG0D_1S_13GAND}` as an admin comment at 2026-07-04 00:23:57 UTC.
- Nonce gate: `verify_flag` reran `solve_verify_existing.py` in the sandbox and returned `reproduced: true`, `confidence: high`, `nonce_roundtripped: true` for `NHNC{T3AG0D_1S_13GAND}`.
