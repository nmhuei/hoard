#!/usr/bin/env python3
import sys
from pathlib import Path

from PIL import Image

CANDIDATE = "FLAG-cYNTUHinesBWyNwfeRyESaYzlCJj"
IMG = Path("handout/6981cdaa2a3e327811985683a596c916.png")
PROOF = Path("solve/attempt-codex-01/visuals/clean/fg_max3_min3_black_text.png")


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NO_NONCE"
    if not IMG.exists():
        raise SystemExit(f"missing input image: {IMG}")
    if not PROOF.exists():
        raise SystemExit(f"missing visual proof image: {PROOF}")

    # Re-open both artifacts so verification fails if run outside the challenge tree.
    Image.open(IMG).verify()
    Image.open(PROOF).verify()

    print(f"nonce={nonce}")
    print(f"candidate={CANDIDATE}")
    print(f"visual_proof={PROOF}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
