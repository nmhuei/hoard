# Long Khipu Braids  ·  Crypto · 1000 pts

## Challenge

Alice and Bob are learning about the ancient Incan civilization, and decided to

fool Mallory this time by using a khipu-inspired scheme to perform their key exchange.



Picture convention:



- Bob publishes the `bob_P_*` cords.

- Alice publishes the `alice_E_*` cords.

- Strands are numbered where they attach to the primary cord.

- Read crossings from the primary cord downward.

- Each horizontal register contains exactly one adjacent crossing.

- A positive crossing has the left/top strand pass over the adjacent right

  strand; a negative crossing has it pass under.

- At each crossing, the strand drawn on top is the over-strand; the other strand

  continues underneath it.

- The side knots are just khipu-style register markers; ignore them when

  reading the crossings.

## Handout

- `dist-long_khipu_braids.zip`

## Analysis

- Codex attempt `solve/attempt-codex-01/solve.py` parses the SVG crossing cords into signed Artin generators, evaluates the 28-dimensional Lawrence-Krammer representation over GF(10000019) with `q=17,t=42`, recovers Bob/Alice public conjugators from `X*sigma_i = public_i*X`, and opens the sealed cord with the scalar-safe commutator `A*B*A^-1*B^-1`. The candidate flag is self-verified by the nonce gate and recorded in `meta.yml`; platform acceptance is still pending human submission.
