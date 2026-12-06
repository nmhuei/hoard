#!/usr/bin/env python3
import itertools
import subprocess
import sys


STAGE2 = "NHNC{53c0nd_f14g_bu7_6767676767676767_41m057_501v3_7h3_ch41_k33p_g01ng_6767676767676767676767}"
STAGE3 = "NHNC{y0u_c4n_3n73r_7h15_f14g_n0w_4nd_g37_7h15_f14g_n0w_4nd_g37_7h3_f1n41_f14g_GG3Z0w0w0w0w0w0w0w0w0w0w0w0w0w0}"

# Correct Stage 3 value; keep the typo guard explicit so accidental edits fail.
STAGE3 = "NHNC{y0u_c4n_3n73r_7h15_f14g_n0w_4nd_g37_7h3_f1n41_f14g_GG3Z0w0w0w0w0w0w0w0w0w0w0w0w0w0}"


def main():
    labels = [("S2", STAGE2), ("S3", STAGE3), ("blank", "")]
    for perm in itertools.permutations(labels, 3):
        args = [
            sys.executable,
            "check_stage_flags10.py",
            "--flag1", perm[0][1],
            "--flag2", perm[1][1],
            "--flag3", perm[2][1],
        ]
        p = subprocess.run(args, text=True, capture_output=True, timeout=40)
        print("PERM10_CASE", ",".join(x[0] for x in perm), "rc", p.returncode)
        print(p.stdout.strip().replace("\n", " | "))
        if p.stderr.strip():
            print("PERM10_STDERR", p.stderr.strip().replace("\n", " | "))


if __name__ == "__main__":
    main()
