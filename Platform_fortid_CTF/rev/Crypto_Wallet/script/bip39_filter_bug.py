#!/usr/bin/env python3
"""Prove a BIP39 validation edge case in decompiled MainActivity.z().

No APK patching is performed. The app drops unknown words *before* its
checksum computation, while using all 12 original words for PBKDF2.
"""
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "solver"))
from solve import WORD_INDEX, valid_mnemonic, priv_from_mnemonic, eth_address


def apk_checksum(words):
    """Reproduce MainActivity.z's actual checksum behavior, including missing words."""
    if len(words) != 12:
        return False
    bit_count = 0
    entropy = bytearray(16)
    observed_checksum = 0
    for word in words:
        index = WORD_INDEX.get(word)
        if index is None:
            continue  # Defect: unknown words get silently dropped
        for shift in range(10, -1, -1):
            bit = (index >> shift) & 1
            if bit_count < 128:
                if bit:
                    entropy[bit_count // 8] |= 1 << (7 - bit_count % 8)
            else:
                observed_checksum = (observed_checksum << 1) | bit
            bit_count += 1
    return observed_checksum == (hashlib.sha256(entropy).digest()[0] >> 4)


def main():
    example = ["april"] + ["notbipthirty"] * 11
    assert len(example) == 12
    print("BIP39 word-list count:", len([w for w in example if w in WORD_INDEX]))
    print("App checksum passes:", apk_checksum(example))
    print("Standard BIP39 validation passes:", valid_mnemonic(example))
    assert apk_checksum(example) and not valid_mnemonic(example)
    # The address check still makes bypass of decryption infeasible.
    address = eth_address(priv_from_mnemonic(" ".join(example)))
    print("Resulting wallet address:", "0x" + address)
    print("This mismatch does NOT reveal the CTF flag.")


if __name__ == "__main__":
    main()
