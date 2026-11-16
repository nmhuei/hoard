import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128
import hashlib

# Let's test a loop of calls as in runner.py!
def test_judge_loop(base_seed, max_calls, msg_generator):
    seen = {}
    for calls in range(max_calls):
        call_seed = (base_seed + calls) & 0xFFFFFFFFFFFFFFFF
        msg = msg_generator(calls)
        digest = my_xxh3_128(msg, call_seed)
        fp = hashlib.sha256(msg).digest()
        prev = seen.get(digest)
        if prev is None:
            seen[digest] = fp
        elif prev != fp:
            print(f"WON after {calls} calls! Base seed: {hex(base_seed)}")
            return True
    return False

print("Ready to test judge loop strategies...")
