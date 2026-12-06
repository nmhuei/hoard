#!/usr/bin/env python3
"""
Greyhats Link — construct_payload.py
Computes the key matrix and adjustment block that satisfy the firmware verifier:
  digest(type1_sections) * key_matrix == I  (mod 251)
Outputs:
  constructed_key.txt  — hex key bytes (16 B)
  adjust.bin           — filler + 16-byte adjustment block
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

from construct_key import P, block_matrix, encode_matrix, mat_inv, matmul


def digest_prefix(data):
    if len(data) % 16:
        pad = 16 - (len(data) % 16)
        data = data + bytes([pad]) * pad
    state = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
    for seed, off in enumerate(range(0, len(data), 16)):
        state = matmul(state, block_matrix(data[off:off + 16], seed))
    return state


def main():
    payload = b"#!/usr/local/bin/lua\nio.write('Content-Type: text/plain\\r\\n\\r\\n'); local f=io.open('/flag.txt','rb'); io.write(f:read('*a'))\n"
    filler_len = (-len(payload)) % 16
    filler = b"A" * filler_len
    prefix = payload + filler
    assert len(prefix) % 16 == 0
    seed = len(prefix) // 16
    s = digest_prefix(prefix)
    s_inv = mat_inv(s)
    while True:
        key = os.urandom(16)
        a = [x % P for x in key]
        a_inv = mat_inv(a)
        if a_inv is None or s_inv is None:
            continue
        # digest(prefix) * adjust_matrix * key_matrix == I
        adjust_matrix = matmul(s_inv, a_inv)
        adjust = encode_matrix(adjust_matrix, seed)
        if adjust is not None:
            open(os.path.join(HERE, "constructed_key.txt"), "w").write(key.hex() + "\n")
            open(os.path.join(HERE, "adjust.bin"), "wb").write(filler + adjust)
            print("key", key.hex())
            print("filler_len", filler_len, "adjust_seed", seed, "adjust", adjust.hex())
            return


if __name__ == "__main__":
    main()
