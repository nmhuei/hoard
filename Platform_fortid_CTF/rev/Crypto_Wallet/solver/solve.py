#!/usr/bin/env python3
"""Recover Crypto Wallet CTF flag from a candidate BIP39 mnemonic.

Usage:
    python3 solver/solve.py --mnemonic 'word1 ... word12'
    python3 solver/solve.py --candidates script/candidates.txt
    python3 solver/solve.py --check-common
"""
import argparse
import base64
import hashlib
import hmac
import itertools
import unicodedata
from pathlib import Path
from zipfile import ZipFile

from Crypto.Hash import keccak
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from ecdsa import SECP256k1, SigningKey

TARGET = "dc7d8b278af5f31fed5fe68f50be6d02404fb522"
DOMAIN = b"FortID/cryptocurrency-wallet/flag/v1"
NONCE = base64.b64decode("NaY6LHeKYbf9abvi")
CIPHERTEXT = base64.b64decode("7ue/WCpa19Wp+mKFu1PHsuTknMRzHqRamlwGVXWJCmMw7smZ/9PzoWkhi80Ezgs9tQ==")
AAD = b"wallet-recovery"
BIP32_PATH = (0x8000002c, 0x8000003c, 0x80000000, 0, 0)
ORDER = SECP256k1.order
APK = Path(__file__).resolve().parent.parent / "challenge" / "crypto_wallet.apk"

with ZipFile(APK) as z:
    WORDS = z.read("assets/bip39_english.txt").decode().splitlines()
assert len(WORDS) == 2048
WORD_INDEX = {w: i for i, w in enumerate(WORDS)}


def valid_mnemonic(words):
    if len(words) != 12 or any(w not in WORD_INDEX for w in words):
        return False
    indices = 0
    for w in words:
        indices = (indices << 11) | WORD_INDEX[w]
    ent = (indices >> 4).to_bytes(16, "big")
    return (indices & 15) == (hashlib.sha256(ent).digest()[0] >> 4)


def apk_checksum(words):
    """Reproduce APK-specific checksum validation, including its missing-word bug.

    The app drops input words not present in the BIP39 list *before*
    constructing the bitstream, but still uses all input words for PBKDF2.
    """
    if len(words) != 12 or any(not w.isascii() or not w.isalpha() or w != w.lower() for w in words):
        return False
    indices = [WORD_INDEX[w] for w in words if w in WORD_INDEX]
    full = 0
    for index in indices:
        full = (full << 11) | index
    if len(indices) == 12:
        entropy = full >> 4
        observed = full & 15
    else:
        entropy = full << (128 - 11 * len(indices))
        observed = 0
    return observed == (hashlib.sha256(entropy.to_bytes(16, "big")).digest()[0] >> 4)


def entropy_to_mnemonic(entropy):
    assert len(entropy) == 16
    checksum = hashlib.sha256(entropy).digest()[0] >> 4
    indices = (int.from_bytes(entropy, "big") << 4) | checksum
    return tuple(WORDS[(indices >> (11 * (11 - i))) & 2047] for i in range(12))


def priv_from_mnemonic(mnemonic):
    password = unicodedata.normalize("NFKD", mnemonic)
    seed = hashlib.pbkdf2_hmac("sha512", password.encode(), b"mnemonic", 2048, 64)
    master = hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    private = int.from_bytes(master[:32], "big")
    chain = master[32:]
    if not (0 < private < ORDER):
        raise ValueError("Invalid master key")
    for index in BIP32_PATH:
        if index & 0x80000000:
            data = b"\x00" + private.to_bytes(32, "big")
        else:
            sk = SigningKey.from_secret_exponent(private, curve=SECP256k1)
            p = sk.verifying_key.pubkey.point
            data = bytes([2 | (p.y() & 1)]) + p.x().to_bytes(32, "big")
        out = hmac.new(chain, data + index.to_bytes(4, "big"), hashlib.sha512).digest()
        private = (private + int.from_bytes(out[:32], "big")) % ORDER
        chain = out[32:]
        if private == 0:
            raise ValueError("Invalid child key")
    return private.to_bytes(32, "big")


def eth_address(private):
    public = SigningKey.from_string(private, curve=SECP256k1).verifying_key.to_string()
    h = keccak.new(digest_bits=256)
    h.update(public)
    return h.digest()[-20:].hex()


def recover(mnemonic, verbose=False):
    words = tuple(mnemonic.strip().split())
    if not apk_checksum(words):
        if verbose: print("Phrase failed the APK's own checksum/format validation")
        return None
    if verbose and not valid_mnemonic(words):
        print("Notice: accepted by APK's buggy check, but NOT standard BIP39.")
    private = priv_from_mnemonic(" ".join(words))
    address = eth_address(private)
    if verbose: print("Address: 0x" + address)
    if address != TARGET:
        return None
    flag = AESGCM(hashlib.sha256(private + DOMAIN).digest()).decrypt(NONCE, CIPHERTEXT, AAD).decode()
    print("MNEMONIC:", " ".join(words))
    print("PRIVATE:", private.hex())
    print("FLAG:", flag)
    return flag


def common_candidates():
    # BIP39's all-zero / all-ones test vectors plus standard dev-wallet phrases.
    yield entropy_to_mnemonic(bytes(16))
    yield entropy_to_mnemonic(bytes([0xff]) * 16)
    yield ("test",) * 11 + ("junk",)
    yield ("abandon",) * 11 + ("about",)
    for w in ("airport", "flight", "travel", "plane", "journey", "wallet", "crypto", "seed", "private", "random", "security", "password", "secret", "test", "abandon", "zoo", "all", "word", "sun", "apple", "moon", "airport"):
        if w in WORD_INDEX:
            yield entropy_to_mnemonic(((WORD_INDEX[w] << 121) & ((1 << 128) - 1)).to_bytes(16, "big"))
            seedwords = [w] * 11
            for last in WORDS:
                candidate = tuple(seedwords + [last])
                if valid_mnemonic(candidate):
                    yield candidate


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mnemonic", help="12 words separated by spaces")
    p.add_argument("--candidates", type=Path, help="Text file with one mnemonic per line")
    p.add_argument("--check-common", action="store_true")
    args = p.parse_args()
    if args.mnemonic:
        recover(args.mnemonic, True)
    if args.candidates:
        for count, line in enumerate(args.candidates.open(), 1):
            if recover(line):
                break
            if count % 100000 == 0:
                print("Checked", count, "candidates", flush=True)
    if args.check_common:
        seen = set()
        for words in common_candidates():
            if words in seen: continue
            seen.add(words)
            if recover(" ".join(words)):
                return
        print("Checked", len(seen), "simple/common mnemonics; target not found.")


if __name__ == "__main__":
    main()
