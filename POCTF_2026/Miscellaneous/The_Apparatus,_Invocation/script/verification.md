# Verification — The Apparatus, Invocation

- Date: 2026-10-04 (Asia/Ho_Chi_Minh)
- Method: solve the challenge's 7×7 Lights Out state over GF(2); locally simulate
  the generated press set and verify all 49 cells are dark.
- Local result: PASS; 15 presses.
- Official action: replay the challenge page's own `POST
  /challenges/the-apparatus-invocation/complete` request with the team session.
- Official response: HTTP 200, `ok: true`, message `Silent. The apparatus
  speaks.`; response included the team flag and stated the solve was recorded.
- Candidate: `POCTF{3.930.TZUAOYP2NSPCQ4XN.OGVHK5HISQCXQN6ROVQXYAIO42}`
- Status: VERIFIED.

No cookie or other authentication material is stored in this workspace.
