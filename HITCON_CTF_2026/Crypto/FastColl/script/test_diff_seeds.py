import xxhash
import os

# Let's test if we can find any collisions in XXH3-128 with different seeds!
# But XXH3-128 has 128 bits.
# If it's a random 128-bit function, finding a collision takes 2^64.
# Is XXH3-128 128 bits of entropy?

# Let's check if the high 64 bits and low 64 bits can collide independently:
print("Checking hash outputs...")
m1 = b"A" * 256
m2 = b"B" * 256
h1 = xxhash.xxh3_128_digest(m1, 0)
h2 = xxhash.xxh3_128_digest(m2, 0)
print("m1, seed 0:", h1.hex())
print("m2, seed 0:", h2.hex())
