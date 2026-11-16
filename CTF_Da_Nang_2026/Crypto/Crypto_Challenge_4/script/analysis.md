# Analysis: Crypto Challenge 4 (Monoalphabetic Substitution Cipher)

## 1. Challenge Overview
- **Category**: Crypto
- **Challenge ID**: 92
- **Name**: Crypto Challenge 4
- **Attachment**: `intercept.txt` (via `/plugins/dynamic-attachment/download/92`)
- **Description**: *"The Analyst Encrypted Everything With the Same Cipher, Including the Interesting Part."*

## 2. Reconnaissance & Cryptographic Structure
- The challenge provides an intercepted transmission containing:
  1. Plaintext metadata headers (VinAI Research Lab transmission headers).
  2. An encrypted corpus (`--- ENCODED CORPUS BEGIN ---` to `--- ENCODED CORPUS END ---`).
  3. An encrypted classified segment (`=== [CLASSIFIED SEGMENT] ===`).
  4. Analyst notes stating the message is encrypted using a monoalphabetic substitution cipher where the same key was applied to both the corpus and the classified segment.
- Letter frequency analysis of the corpus and common English bigrams were used to reconstruct the substitution alphabet.

## 3. Cryptanalysis & Key Recovery
From recognizable English syntactic patterns and vocabulary in the domain of AI/LLM research:
- `Xiv` appears repeatedly as a 3-letter sentence starter -> `The` (`X` -> `T`, `i` -> `h`, `v` -> `e`).
- `Xiv Gpvxnqsvyv QP Wvyvqwji Rqz iqy zvvn xwqpnpno q rqwov rqnolqov sfmvr` deciphers to:
  `The Vietnamese AI Research Lab has been training a large language model`
  - Mapping:
    - `G` -> `V`, `p` -> `i`, `v` -> `e`, `x` -> `t`, `n` -> `n`, `q` -> `a`, `s` -> `m`, `y` -> `s`
    - `Q` -> `A`, `P` -> `I`
    - `W` -> `R`, `w` -> `r`, `j` -> `c`, `i` -> `h`
    - `R` -> `L`, `z` -> `b`
    - `o` -> `g`, `l` -> `u`, `f` -> `o`, `m` -> `d`, `b` -> `p`
- Remaining letters:
  - `yklma` -> `study` (`y` -> `s`, `k` -> `k`, `l` -> `u`, `m` -> `d`, `a` -> `y`)
  - `vebrfmpno` -> `exploding` (`e` -> `x`)
  - `clvyxpfny` -> `questions` (`c` -> `q`)
  - `zvrft` -> `below`, `zqjk` -> `back` (`z` -> `b`, `k` -> `k`)

### Substitution Table (Ciphertext -> Plaintext)
```
Cipher: a b c d e f g h i j k l m n o p q r s t u v w x y z
Plain:  y p q f x o v [j] h c k u d n g i a l m w [z] e r t s b
```

## 4. Decryption Results
### Corpus:
> "The Vietnamese AI Research Lab has been training a large language model on a corpus of technical writing collected from open sources over the past three years. The training pipeline splits input into overlapping windows of tokens, applies rotary positional encoding, and passes each window through the standard transformer decoder stack. Layer normalisation is placed before each attention sub layer..."

### Classified Segment:
- Ciphertext: `xiv fbvwqxfw jrqyypdpvm yvosvnx yqay drqo{2dd175mz8984d529mq3j908j} tipji py xiv drqo.`
- Plaintext: `the operator classified segment says flag{2ff175db8984f529da3c908c} which is the flag.`

### Flag:
`flag{2ff175db8984f529da3c908c}`
