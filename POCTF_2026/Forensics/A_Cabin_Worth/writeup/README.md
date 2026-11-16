# A Cabin Worth

The prompt says Joplin was still running and had not checkpointed its database. I therefore checked the supporting SQLite WAL file rather than assuming the main database contained the full history.

The WAL preserved the deleted note’s encrypted Base64 payload and a password hint, “my good widdle boy!” Nearby strings identify Horatio and mention kibble, pointing to the pet’s name as the password. Lowercase `horatio` decrypts the blob.

Joplin 2.14 stores this note using PBKDF2-HMAC-SHA256 with 200,000 iterations to derive an AES-256-GCM key. The solver reads the WAL from the downloaded ZIP, extracts the Base64 blob, splits its 16-byte salt and 12-byte nonce, and decrypts the remaining ciphertext. Successful GCM authentication and the recovered coherent Signal conversation confirm the password. That deleted note contains the flag.

Run the reproducible solver with:

```sh
python3 solver/solve.py
```

The recovered flag is stored locally in `flag.txt`; it has not been submitted.
