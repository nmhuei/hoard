# Untitled Encore  ·  rev · 100 pts

## Challenge

Yes, you can no longer make PJSK content with Sonolus.

No, I will not ask you to play with Sonolus...

## Handout

- `rev_untitled-encore.tar.gz`

## Analysis

- Codex attempt `solve/attempt-codex-01/` found a self-verified candidate: `SEKAI{eBPF_my_B3l0v3d}`.
- The checker expects a 40-byte chart. The parse layer enforces 20 note constraints plus four rolling magic values; the second layer loads an embedded Linux eBPF ELF and interprets a decoded `.rodata` VM stream.
- The winning chart hex is `000c01070a072305140d0b062a06010b1008640408090105320a03050c0f6203100c740649070309`.
- Reproduce with `sandbox/box <challenge-dir> bash -lc 'python3 solve/attempt-codex-01/solve.py'`.
