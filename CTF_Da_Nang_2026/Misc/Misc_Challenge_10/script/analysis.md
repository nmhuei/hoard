# Misc Challenge 10 - Analysis & Exploitation

## Challenge Overview
- **Name**: Misc Challenge 10
- **Points**: 500
- **Category**: Misc
- **Description**: "LatticeOps Pinned Every Version Except The One Name We Never Registered."

## Vulnerability & Flow
1. The web application at `VinAI DevOps` simulates an automated internal deployment console.
2. Clicking deploy triggers:
   `python3 -m pip install --no-cache-dir --disable-pip-version-check --target /tmp/.../site --index-url http://localhost/pypi/simple/ -r /tmp/.../requirements.txt`
3. The requirements file contains:
   - `requests==2.31.0`
   - `numpy==1.26.4`
   - `vinai-utils==1.2.3`
4. The private PyPI registry at `/pypi/simple/` has an unauthenticated package upload endpoint at `POST /pypi/upload`.
5. Uploading a source distribution (`.tar.gz`) containing a custom `setup.py` allows arbitrary code execution during `pip install` when pip runs `setup.py egg_info` / builds the package metadata.
6. The environment variable `FLAG` contains the flag, as does `/home/ai-user/flag.txt`.
7. Raising an exception or writing to `sys.stderr` in `setup.py` causes pip to fail and output the error traceback to `stderr`, which is directly displayed on the `/deploy` page.

## Extracted Flag
`flag{06e5a00d-e710-4a9c-a953-f17388be30fd}`
