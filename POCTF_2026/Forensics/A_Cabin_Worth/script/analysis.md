# A Cabin Worth — analysis

## Evidence trail

1. The prompt says the laptop was imaged while Joplin was running and the database had not been checkpointed. That points to `database.sqlite-wal`, even though the main SQLite database appears clean.
2. The WAL contains the `deleted_items` table schema and a long Base64 field beginning `5Pj...`, consistent with a serialized encrypted Joplin note.
3. Nearby WAL strings expose a password hint, `my good widdle boy!`, and the visible note identifies `Horatio` with kibble. The dog’s name yields the lowercase password `horatio`.
4. The blob uses a 16-byte salt, 12-byte nonce, and AES-GCM ciphertext. Derive a 32-byte key with PBKDF2-HMAC-SHA256 and 200,000 iterations, then decrypt with no associated data.
5. The resulting deleted Signal note contains the flag. `solver/solve.py` repeats the extraction and decryption directly from the downloaded ZIP without writing temporary files.

## Verification

`python3 solver/solve.py` recovered the deleted note and reproduced the flag stored in `flag.txt`. The authenticated encryption tag validates the password and ciphertext, and the decrypted note includes coherent case details as well as the flag.
