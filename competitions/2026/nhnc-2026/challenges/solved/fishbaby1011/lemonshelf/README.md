# LemonShelf  ·  fishbaby1011 · 500 pts

## Challenge

**Remote:** `http://chal2.teagod.tech:3000/`

LemonShelf is a novel submission and review platform.

The official novel ***Lemon Tea Doesn’t Know He Is Young Master Li*** is currently being serialized. After logging in, you can also submit your own works, wait for editors to review them, and check replies in the comment section of your work.

### Notes

* Player submissions will not be publicly displayed.
* Only the author of the work and admin can view the submitted content.
* Editorial review may take some time.

### P.S.

The official novel ***Lemon Tea Doesn’t Know He Is Young Master Li*** was written by me, **fishbaby1011**. It is a cybersecurity power-fantasy novel that I spent a lot of time writing.

If you get tired from playing CTF, feel free to read it. If you really enjoy the novel, you are welcome to tag **fishbaby1011** to urge me to update.

## Handout

_(none)_

## Analysis

- Authenticated users can submit a manuscript, then POST `/books/<id>/submit-review` to make the editor bot open the review page.
- The submitted `author_note` field is an editor-review XSS sink. A same-origin payload can POST results back into `/api/books/<id>/comments`.
- In editor context, `/api/me` reveals `site_config`, `/api/editor/config` reveals `secretEndpoint: /api/admin/flag`, and fetching that endpoint from the bot posts the flag back as an admin comment.
