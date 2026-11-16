#!/usr/bin/env python3
"""Local QR/RS recovery and independent verification for Human RNG.

Requires numpy, Pillow, qrcode and reedsolo. Never contacts a network service.
The supplied bitstream is redacted; a successful independent check requires
an unredacted key file. Reconstructing key = ciphertext XOR candidate QR is
not verification and is deliberately not implemented here.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
import qrcode
import reedsolo

ROOT = Path(__file__).resolve().parents[1]
RS = reedsolo.RSCodec(28)


def local_path(value):
    path = Path(value)
    if not path.is_absolute():
        path = ROOT / path
    path = path.resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError(f"Path leaves challenge directory: {value}")
    return path


def qr_for(flag):
    qr = qrcode.QRCode(version=6, error_correction=2, border=0,
                       box_size=1, mask_pattern=0)
    qr.add_data(flag)
    qr.make(fit=False)
    return qr


def geometry():
    qr = qrcode.QRCode(version=6, error_correction=2, border=0, mask_pattern=0)
    qr.add_data('FortID{' + 'a' * 44 + '}')
    qr.map_data = lambda *_: None
    qr.make(fit=False)
    coords, row, step = [], 40, -1
    for column in range(40, 0, -2):
        if column <= 6:
            column -= 1
        while True:
            for col in (column, column - 1):
                if qr.modules[row][col] is None:
                    coords.append((row, col))
            row += step
            if row < 0 or row >= 41:
                row -= step
                step = -step
                break
    assert len(coords) == 1383
    return np.array(coords), qr.modules


def ciphertext():
    pixels = np.array(Image.open(ROOT / 'challenge/ciphertext.png').convert('L'))
    if pixels.shape != (410, 410):
        raise ValueError('Expected 410 x 410 ciphertext')
    modules = pixels[::10, ::10] < 128
    if not np.array_equal(pixels < 128, np.repeat(np.repeat(modules, 10, 0), 10, 1)):
        raise ValueError('Ciphertext has inconsistent pixels within QR modules')
    return modules.astype(np.uint8)


def unpack_blocks(matrix, coords):
    bits = np.array([int(matrix[r, c]) ^ int((r + c) % 2 == 0)
                     for r, c in coords[:1376]], dtype=np.uint8)
    words = np.packbits(bits)
    return [bytes(words[b:60:4]) + bytes(words[60 + b::4]) for b in range(4)]


def parse_data(data):
    bits = ''.join(f'{byte:08b}' for byte in data)
    if bits[:4] != '0100' or int(bits[4:12], 2) != 52:
        raise ValueError('QR byte mode / length does not match specification')
    flag = bytes(int(bits[i:i + 8], 2) for i in range(12, 428, 8)).decode('ascii')
    if not re.fullmatch(r'FortID\{[a-z]+(?:_[a-z]+)+\}', flag) or len(flag) != 52:
        raise ValueError('Decoded flag fails format constraints')
    return flag


def read_key(path):
    raw = path.read_text().strip()
    if '<' in raw or re.search(r'[^01\s]', raw):
        raise ValueError('Keystream contains a redaction or non-binary text')
    key = np.array([int(c) for c in raw if c in '01'], dtype=np.uint8)
    if len(key) < 1681:
        raise ValueError('Keystream is shorter than 1681 bits')
    return key[-1681:].reshape(41, 41)


def score_flag(flag, ct, coords, observations):
    qr = qr_for(flag)
    key = np.array(qr.modules, dtype=np.uint8) ^ ct
    scores = []
    for block in range(4):
        indices = [i for word in list(range(block, 60, 4)) + list(range(60 + block, 172, 4))
                   for i in range(word * 8, word * 8 + 8)]
        xy = coords[indices]
        k = key[xy[:, 0], xy[:, 1]].astype(int)
        f = observations.reshape(41, 41)[xy[:, 0], xy[:, 1]]
        scores.append(float(np.dot(2 * k - 1, f)))
    return scores


def valid_block_data(message, block):
    reference = qr_for('FortID{' + 'a' * 44 + '}').data_cache
    expected = np.unpackbits(np.array(reference[block:60:4], dtype=np.uint8))
    actual = np.unpackbits(np.frombuffer(bytes(message), dtype=np.uint8))
    for index in range(120):
        global_bit = block * 120 + index
        body_bit = global_bit - 68
        if body_bit < 0 or body_bit >= 352 or body_bit % 8 < 2:
            if actual[index] != expected[index]:
                return False
    for char in range(44):
        start = 68 + 8 * char - 120 * block
        if 0 <= start <= 112:
            value = int(np.packbits(actual[start:start + 8])[0])
            if value != 95 and not 97 <= value <= 122:
                return False
    return True


def soft_attempt(ct, coords, observations, trials):
    """Generalized minimum distance RS decoding; failure is not a proof of impossibility."""
    f = observations.reshape(41, 41)
    random = np.random.default_rng(20261010)
    for threshold in (0.08, 0.0, -0.08, 0.16):
        blocks = unpack_blocks(ct ^ (f > threshold).astype(np.uint8), coords)
        data = []
        for b, block in enumerate(blocks):
            indices = [i for word in list(range(b, 60, 4)) + list(range(60 + b, 172, 4))
                       for i in range(word * 8, word * 8 + 8)]
            xy = coords[indices]
            weights = abs(f[xy[:, 0], xy[:, 1]] - threshold).reshape(43, 8).min(axis=1)
            decoded = None
            for trial in range(trials + 15):
                order = np.argsort(weights if trial < 15 else weights + random.exponential(.15, 43))
                count = 2 * trial if trial < 15 else 2 * int(random.integers(0, 15))
                try:
                    message, corrected, _ = RS.decode(block, erase_pos=order[:count].tolist())
                    if bytes(RS.encode(message)) != bytes(corrected) or not valid_block_data(message, b):
                        continue
                    decoded = bytes(message)
                    break
                except reedsolo.ReedSolomonError:
                    pass
            if decoded is None:
                break
            data.append(decoded)
        if len(data) == 4:
            try:
                yield parse_data(b''.join(data))
            except (ValueError, UnicodeDecodeError):
                pass


def verify_and_save(flag, key_path, ct, coords):
    # Reject malformed flags before executing the supplied encryption script.
    if len(flag) != 52 or not re.fullmatch(r'FortID\{[a-z]+(?:_[a-z]+)+\}', flag):
        raise ValueError('Candidate fails flag format')
    key = read_key(key_path)
    plaintext = ct ^ key
    blocks = unpack_blocks(plaintext, coords)
    for block in blocks:
        if bytes(RS.encode(block[:15])) != block:
            raise ValueError('Independent decryption fails an RS parity check')
    if parse_data(b''.join(block[:15] for block in blocks)) != flag:
        raise ValueError('Independent decryption disagrees with candidate')
    original = ROOT / 'challenge/ciphertext.png'
    before = hashlib.sha256(original.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix='verify-', dir=ROOT / 'script') as directory:
        directory = Path(directory)
        (directory / 'bitstream.txt').write_text(''.join(map(str, key.ravel().tolist())))
        subprocess.run([sys.executable, str(ROOT / 'challenge/encrypt.py'), flag],
                       cwd=directory, check=True, capture_output=True, text=True)
        expected = np.array(Image.open(original).convert('L'))
        actual = np.array(Image.open(directory / 'ciphertext.png').convert('L'))
        differing = int(np.count_nonzero(expected != actual))
        if differing:
            raise ValueError(f'Independent re-encryption differs in {differing} pixels')
    assert hashlib.sha256(original.read_bytes()).hexdigest() == before
    (ROOT / 'challenge/flag.txt').write_text(flag + '\n')
    report = {'local_verification': 'passed',
              'summary': 'All four RS blocks checked and original encrypt.py reproduced ciphertext with 0 differing pixels using the supplied independent key.',
              'pixel_difference': 0, 'ciphertext_sha256': before}
    (ROOT / 'script/worker-report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(flag)
    print('Independent verification passed: 0 differing pixels. No remote submission.')


def diagnose(ct, coords, observations):
    header = (ROOT / 'script/block_data.h').read_text()
    discrepancies = []
    for b in range(4):
        indices = [i for word in list(range(b, 60, 4)) + list(range(60 + b, 172, 4))
                   for i in range(word * 8, word * 8 + 8)]
        xy = coords[indices]
        expected = {'MASKS': (xy.sum(axis=1) % 2 == 0).astype(int),
                    'CTS': ct[xy[:, 0], xy[:, 1]],
                    'FS': observations[xy[:, 0] * 41 + xy[:, 1]]}
        for name, values in expected.items():
            match = re.search(r'B%d_%s\[344\] = \{(.*?)\}' % (b, name), header)
            stored = np.array([float(x.strip().rstrip('f')) for x in match[1].split(',')])
            if not np.allclose(stored, values, atol=1e-6, rtol=0):
                discrepancies.append(f'B{b}_{name}')
    print('Cached QR geometry:', 'matched' if not discrepancies else discrepancies)
    a = np.load(ROOT / 'script/v_top.npy')
    b = np.load(ROOT / 'script/v_bot.npy')
    feature = (a - a.mean()) / a.std() - (b - b.mean()) / b.std()
    distances = abs(feature[:, None] - observations[None, :])
    times = distances.argmin(axis=0)
    longest = current = 1
    for same in np.diff(times) == 0:
        current = current + 1 if same else 1
        longest = max(longest, current)
    result = {'cached_geometry_discrepancies': discrepancies,
              'frame_feature_max_error': float(distances.min(axis=0).max()),
              'repeated_frame_transitions': int(np.count_nonzero(np.diff(times) == 0)),
              'longest_same_frame_run': longest,
              'first_frame': int(times[0]), 'last_frame': int(times[-1])}
    print(json.dumps(result, indent=2))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--key', default='challenge/bitstream.txt', help='Independent unredacted key inside this workspace')
    parser.add_argument('--candidate', help='Optional candidate flag to verify')
    parser.add_argument('--diagnose', action='store_true')
    parser.add_argument('--soft-trials', type=int, default=100)
    args = parser.parse_args()
    coords, _ = geometry()
    ct = ciphertext()
    observations = np.load(ROOT / 'script/aligned_f.npy')
    if args.diagnose:
        result = diagnose(ct, coords, observations)
        (ROOT / 'script/diagnostic-report.json').write_text(json.dumps(result, indent=2) + '\n')
        return 0
    key_path = local_path(args.key)
    try:
        key = read_key(key_path)
    except ValueError as error:
        candidates = list(dict.fromkeys(soft_attempt(ct, coords, observations, args.soft_trials)))
        for candidate in candidates:
            print('Unverified soft-decoding candidate:', candidate,
                  'block scores:', score_flag(candidate, ct, coords, observations))
        report = {'local_verification': 'blocked',
                  'summary': f'{error}. No independently verified flag recovered; supplied ciphertext and key preserved. No hoard or remote submission performed.',
                  'unverified_candidates': candidates}
        (ROOT / 'script/worker-report.json').write_text(json.dumps(report, indent=2) + '\n')
        print(report['summary'], file=sys.stderr)
        return 2
    blocks = unpack_blocks(ct ^ key, coords)
    flag = args.candidate or parse_data(b''.join(block[:15] for block in blocks))
    verify_and_save(flag, key_path, ct, coords)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, reedsolo.ReedSolomonError) as error:
        print(f'Recovery/verification failed: {error}', file=sys.stderr)
        raise SystemExit(2)
