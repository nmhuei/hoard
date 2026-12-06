"""Synthetic checks only; these do not verify the challenge flag."""
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import numpy as np

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('human_rng_solver', root / 'solver/solve.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
coords, _ = m.geometry()
flag = 'FortID{' + 'a_' + 'b' * 42 + '}'
qr = m.qr_for(flag)
blocks = m.unpack_blocks(np.array(qr.modules, dtype=np.uint8), coords)
assert all(bytes(m.RS.encode(block[:15])) == block for block in blocks)
assert m.parse_data(b''.join(block[:15] for block in blocks)) == flag
assert all(m.valid_block_data(block[:15], b) for b, block in enumerate(blocks))
with tempfile.TemporaryDirectory(prefix='solver-test-', dir=root / 'script') as temporary:
    fixture = Path(temporary)
    (fixture / 'challenge').mkdir()
    (fixture / 'script').mkdir()
    shutil.copyfile(root / 'challenge/encrypt.py', fixture / 'challenge/encrypt.py')
    key_path = fixture / 'challenge/bitstream.txt'
    key = ''.join(map(str, np.random.default_rng(7).integers(0, 2, 1681).tolist()))
    key_path.write_text(key)
    subprocess.run([sys.executable, 'encrypt.py', flag], cwd=fixture / 'challenge', check=True)
    m.ROOT = fixture
    ct = m.ciphertext()
    m.verify_and_save(flag, key_path, ct, coords)
    key_path.write_text(str(1 - int(key[0])) + key[1:])
    try:
        m.verify_and_save(flag, key_path, ct, coords)
    except ValueError:
        pass
    else:
        raise AssertionError('A wrong key was accepted')
    key_path.write_text('1010<1681-bits-redacted>')
    try:
        m.read_key(key_path)
    except ValueError:
        pass
    else:
        raise AssertionError('A redacted key was accepted')
print('Synthetic QR/RS roundtrip and independent-key verification checks passed.')
