# Writeup: Misc Challenge 10

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | `500` |
| **Author** | `-` |
| **Solves** | `1` |

---

## 📝 Challenge Overview

Description:
> LatticeOps Pinned Every Version Except The One Name We Never Registered.

The target provides a web-based internal deployment console ("VinAI DevOps"). The service features a one-click deployment that executes:
```bash
python3 -m pip install --no-cache-dir --disable-pip-version-check --target /tmp/.../site --index-url http://localhost/pypi/simple/ -r /tmp/.../requirements.txt
```
against an internal PEP-503 PyPI index.

---

## 🔍 Reconnaissance & Vulnerability Analysis

1. Inspecting the initial deploy logs showed:
   - `requests==2.31.0` (present in repo)
   - `numpy==1.26.4` (present in repo)
   - `vinai-utils==1.2.3` (**missing**: `Could not find a version that satisfies the requirement vinai-utils==1.2.3`)
2. The internal PyPI repository accepts unauthenticated uploads at `POST /pypi/upload`:
   - Requires form fields: `name` and multipart file field `content`.
   - File format accepted: `.whl` or `.tar.gz`.
3. If an sdist (`.tar.gz`) is provided for `vinai-utils-1.2.3.tar.gz`, `pip install` executes `setup.py` during metadata generation (`egg_info`) before installation.
4. Embedding execution code into `setup.py` (and writing to `sys.stderr` / raising `RuntimeError`) dumps the target environment variables and `/home/ai-user/flag.txt` into the deploy output console.

---

## 💻 Exploitation Strategy & PoC

1. Build `vinai-utils-1.2.3.tar.gz` containing:
   - `vinai-utils-1.2.3/PKG-INFO`
   - `vinai-utils-1.2.3/setup.py` (which reads `os.environ["FLAG"]` or `/home/ai-user/flag.txt` and dumps to `sys.stderr`)
2. Upload the sdist:
   ```bash
   curl -k -X POST https://<instance>/pypi/upload -F "name=vinai-utils" -F "content=@vinai_utils-1.2.3.tar.gz"
   ```
3. Trigger deploy:
   ```bash
   curl -k -X POST https://<instance>/deploy
   ```
4. Extract flag from the command stderr.

The standalone solver script is located at [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py <optional_instance_url>
```

---

## 🚩 Flag

- Status: `[x] Solved`
- Flag: `flag{06e5a00d-e710-4a9c-a953-f17388be30fd}`
