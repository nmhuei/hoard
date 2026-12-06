# Codex Computer Use — Ezpz — 100 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `grey{be_careful_when_sh4ring_agent_traces!1!}`

## 1. Solve script
See `solve/extract_flag.py` (curated — the script that captures the flag). It fetches the public Traces page, regex-extracts the embedded screenshot data URIs, decodes them, OCRs each with `tesseract`, and prints the first `grey{...}` token.

## 2. TL;DR — vuln + how to solve (≤100 words)
The challenge shares a public agent trace from a Codex / GPT-5.5 Computer Use session opening the GreyCTF registration page. The flag is in no chat message; it leaks through a screenshot embedded as a base64 data URI inside a `get_app_state` tool result. The solve fetches the trace page, regex-extracts the embedded `image_url` screenshots from the Next.js payload, decodes them, OCRs each with `tesseract`, and prints the first `grey{...}` token. Lesson: shared agent traces are full artifacts — screenshots, accessibility trees, and tool outputs can leak secrets well beyond the visible transcript.

## 3. Model used + how long it took
Model: codex/gpt-5.5 (Codex Computer Use). Time: time not recorded (single attempt logged 2026-05-30 10:24 +08; T1).

## 4. Steering / particular prompts (chain of thought)
Searching the trace HTML for a plaintext `grey{...}` flag found nothing in the visible text/messages. The deciding insight was that the Computer Use tool results carry screenshots as embedded `data:image/...;base64,...` payloads — the first `get_app_state` screenshot showed a local image already open in Chrome whose metadata contained the Flag. Steering: treat the shared trace as a full artifact (screenshots, accessibility state, URLs, local file paths, serialized page data), not just a chat log; extract and OCR the embedded screenshots rather than grepping message text. Hard-rule note: the trace *mentions* `ctfd.nusgreyhats.org/register` — solved only from trace content, never navigated to CTFd.
