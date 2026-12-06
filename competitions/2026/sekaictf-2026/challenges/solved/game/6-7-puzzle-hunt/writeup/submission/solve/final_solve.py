import re

import jigsaw_meta


def main():
    # The upright 7x6 tiling is the unique high-scoring jigsaw readout.
    sols = jigsaw_meta.solve(7, 6, allow_rot=True)
    for text, rows, chosen in sols:
        m = re.search(r"SEKAI\{[^}]+\}", text)
        if m:
            print("\n".join(rows))
            print(m.group(0))
            return
    raise SystemExit("flag not reconstructed")


if __name__ == "__main__":
    main()
