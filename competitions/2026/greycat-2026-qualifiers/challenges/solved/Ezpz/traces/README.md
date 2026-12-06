# Codex Computer Use  ·  Ezpz

## Challenge
> Shared trace viewer: https://traces.com/s/jn7c59d3c3e847cwmdctga3z5d87h8mn

## Handout
_(no distributed files)_

## Analysis
- Remote trace viewer URL; no local handout.
- Trace is a session recording of a Codex / GPT-5.5 Computer Use run opening the GreyCTF 2026 registration page. Tabs: **Highlights** / **Full Trace**.
- The flag is not in the message text — it is visible in the first screenshot embedded inside the `get_app_state` tool result.
- Hard rule: the trace mentions `ctfd.nusgreyhats.org/register` — do NOT navigate to CTFd; solve only from the trace content.

## Dead ends
