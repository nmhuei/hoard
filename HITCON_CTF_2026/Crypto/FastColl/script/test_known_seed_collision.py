import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128, get_secret

seed = 123456789
secret = get_secret(seed)

# A 256-byte message has 3 regular stripes (64 bytes each = 192 bytes)
# and 1 last stripe (64 bytes = bytes 192..256).
# Let's inspect the secrets for stripe 0 and stripe 1.
# Stripe 0 uses secret[0:64]
# Stripe 1 uses secret[8:72]

# Let's look at lane 0 of Stripe 0:
s0_lane0 = struct.unpack("<Q", secret[0:8])[0]
# and lane 0 of Stripe 1:
s1_lane0 = struct.unpack("<Q", secret[8:16])[0]

print("s0_lane0:", hex(s0_lane0))
print("s1_lane0:", hex(s1_lane0))

# We want lane 0 in Stripe 0 to have data_key = U0 << 32
# and lane 0 in Stripe 1 to have data_key = U1 << 32
# Then data_val0 = (U0 << 32) ^ s0_lane0
# and data_val1 = (U1 << 32) ^ s1_lane0
#
# But wait:
# data_val0 added to acc[1] is data_val0.
# data_val1 added to acc[1] is data_val1.
# We want data_val0 + data_val1 to be equal for two different choices of (U0, U1)!
# Can we find (U0, U1) != (U0', U1') such that:
# ((U0 << 32) ^ s0) + ((U1 << 32) ^ s1) == ((U0' << 32) ^ s0) + ((U1' << 32) ^ s1)?
#
# Notice that ((U << 32) ^ s) = ((U ^ (s >> 32)) << 32) | (s & 0xFFFFFFFF).
# Let X = U ^ (s >> 32).
# Then ((U << 32) ^ s) = (X << 32) | (s & 0xFFFFFFFF) = (X << 32) + (s & 0xFFFFFFFF).
# So:
# data_val0 + data_val1 = ((X0 + X1) << 32) + (s0 & 0xFFFFFFFF) + (s1 & 0xFFFFFFFF)!
# If we choose X0 + X1 = X0' + X1' (and both sums don't overflow 32 bits, or carry same):
# Then data_val0 + data_val1 == data_val0' + data_val1'!
# EXACTLY EQUAL!

# Let's test this!
s0_hi = s0_lane0 >> 32
s1_hi = s1_lane0 >> 32

# Choice 1: X0 = 1, X1 = 10 -> X0 + X1 = 11
U0_msg1 = 1 ^ s0_hi
U1_msg1 = 10 ^ s1_hi

# Choice 2: X0' = 2, X1' = 9 -> X0' + X1' = 11
U0_msg2 = 2 ^ s0_hi
U1_msg2 = 9 ^ s1_hi

val0_msg1 = (U0_msg1 << 32) ^ s0_lane0
val1_msg1 = (U1_msg1 << 32) ^ s1_lane0

val0_msg2 = (U0_msg2 << 32) ^ s0_lane0
val1_msg2 = (U1_msg2 << 32) ^ s1_lane0

print("val0_msg1 + val1_msg1:", hex(val0_msg1 + val1_msg1))
print("val0_msg2 + val1_msg2:", hex(val0_msg2 + val1_msg2))
assert val0_msg1 + val1_msg1 == val0_msg2 + val1_msg2
print("Sum matches perfectly!")

# Now build two 256-byte messages:
msg1 = bytearray(b"A" * 256)
msg2 = bytearray(b"A" * 256)

# Set lane 0 in Stripe 0 (offset 0..8):
msg1[0:8] = struct.pack("<Q", val0_msg1)
msg2[0:8] = struct.pack("<Q", val0_msg2)

# Set lane 0 in Stripe 1 (offset 64..72):
msg1[64:72] = struct.pack("<Q", val1_msg1)
msg2[64:72] = struct.pack("<Q", val1_msg2)

h1 = my_xxh3_128(bytes(msg1), seed)
h2 = my_xxh3_128(bytes(msg2), seed)

print("h1:", h1.hex())
print("h2:", h2.hex())
if h1 == h2:
    print(">>> COLLISION FOUND FOR KNOWN SEED! <<<")
else:
    print("Mismatch!")
