# Crypto Challenge 4

| Property | Value |
| :--- | :--- |
| **Category** | `Crypto` |
| **Points** | `100` |
| **Solves** | 0 |
| **Tags** | `difficulty:easy` |

## 📝 Description

The Analyst Encrypted Everything With the Same Cipher, Including the Interesting Part.


## 📦 Files & Resources

- `intercept.txt`: Intercepted encrypted transmission downloaded from dynamic attachment plugin (`/plugins/dynamic-attachment/download/92`).

## 🚩 Flag & Solution

- [x] Solved

```
flag{2ff175db8984f529da3c908c}
```

### Writeup / Notes

1. The challenge provides `intercept.txt` containing an encoded corpus and an encoded classified segment, encrypted with a monoalphabetic substitution cipher.
2. English letter frequency and common bigrams were analyzed against the training log corpus describing an LLM trained at VinAI Research Lab.
3. The substitution alphabet was reconstructed by identifying common technical words (`The Vietnamese AI Research Lab has been training a large language model...`).
4. Applying the recovered key to the classified segment yielded:
   `the operator classified segment says flag{2ff175db8984f529da3c908c} which is the flag.`
