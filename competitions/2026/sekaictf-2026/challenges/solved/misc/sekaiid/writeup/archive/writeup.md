# SekaiID — Misc (439 pts)

**Flag:** `SEKAI{welcome-to-the-conference!}`

## Challenge

> Planning to attend the SEKAI Conference? Download the official SEKAI ID apps to receive and manage your digital conference credential.

Two Android APKs (`SekaiID.apk` + `Verifier.apk`) plus `tls_proxy.py` are provided. The goal is to build a working exploit APK, install it on a per-team Android emulator instance spawned by the challenge instancer, and obtain the flag. The instancer endpoint is an SSL TCP socket (`ncat --ssl <host> 1337`) that exposes raw ADB.

## Recon

The handout contains three files:

```
handout/misc_sekaiid/
├── SekaiID.apk      # the wallet / identity provider
├── Verifier.apk     # the credential-checking terminal
└── tls_proxy.py     # operator helper: wraps the instancer ADB in TLS
```

Static analysis via `jadx` reveals the following architecture:

**Verifier.apk** (`com.sekai.verifier`):
- `MainActivity` fires an implicit `startActivityForResult` with action `com.sekai.id.ACTION_PRESENT_CREDENTIAL`, passing a `com.sekai.id.extra.CHALLENGE` string in the intent.
- It does **not** pin the target package — any installed app that registers the action can intercept the request.
- Upon receiving `RESULT_OK`, it reads `com.sekai.id.extra.PRESENTATION` from the result intent and verifies: (a) an ECDSA proof over `(credentialId, challenge)` using the holder public key, and (b) a native HMAC `claimsTag` over the canonical JSON form of the revealed claims.
- If `revealedClaims.accessProfile == "admin"` the verification succeeds and the verifier displays the admin dashboard (and writes the flag).

**SekaiID.apk** (`com.sekai.id`):
- `IdentityProviderActivity` checks `getCallingPackage()` and hard-rejects any caller that is not `com.sekai.verifier` — blocking a simple relay exploit.
- `BadgeShareActivity` is **exported**. It accepts an intent with action `com.sekai.id.ACTION_SHARE_BADGE` and a `content://com.sekai.id.companion/badge?...` URI, and returns that URI with `FLAG_GRANT_READ_URI_PERMISSION`, granting the caller a temporary read grant on the otherwise non-exported `CompanionProvider`.
- `CompanionProvider` (not exported, but reachable via the badge share grant) returns a **real, wallet-signed presentation** in the `value` column for `/badge` queries when supplied valid `challenge` and `auth` query parameters.
- `CompanionInfoProvider` is **exported**: querying it returns the credential's `credentialId`, `fingerprint`, and holder public key.
- The native library implements:
  - **Pairing fingerprint:** $\text{fingerprint} = \text{seed} \oplus \text{SHA256}(\text{"pairing-fingerprint:v2"} \mathbin\| \texttt{0x1F} \mathbin\| \text{credentialId} \mathbin\| \texttt{0x1F} \mathbin\| \text{publicKey})$
  - **Binding key:** $\text{bindingKey} = \text{HMAC-SHA256}(\text{seed},\ \text{"SEKAI-ID:credential-binding:v2"} \mathbin\| \texttt{0x1F} \mathbin\| \text{credentialId} \mathbin\| \texttt{0x1F} \mathbin\| \text{publicKey})$
  - **Request auth:** $\text{requestAuth} = \text{Base64-NO\_WRAP}(\text{HMAC-SHA256}(\text{bindingKey},\ \text{"request-auth"} \mathbin\| \texttt{0x1F} \mathbin\| \text{challenge}))$
  - **Claims tag:** $\text{claimsTag} = \text{Base64-NO\_WRAP}(\text{HMAC-SHA256}(\text{bindingKey},\ \text{"claims-tag"} \mathbin\| \texttt{0x1F} \mathbin\| \text{canonicalClaims}))$

The flag is stored as `/system/flag.txt` on the emulator instance, owned by UID `u0_a150` (the verifier app's UID, mode `600`). The verifier app is marked **debuggable**.

## Vulnerability / key insight

Two independent weaknesses combine here; understanding each is the educational take-away.

**1. Implicit intent interception (Android IPC trust boundary).**
When a `startActivityForResult` call specifies only an action string without a component/package restriction, any installed app can register that action. The verifier's use of `com.sekai.id.ACTION_PRESENT_CREDENTIAL` as an unguarded implicit intent allows a third-party exploit app to step in, intercept the `CHALLENGE` extra, and return a forged `PRESENTATION`.

The correct mitigation is `intent.setPackage("com.sekai.id")` or using explicit component targeting (`setClassName`). Without it, priority-999 `<intent-filter>` registration wins the disambiguation dialog.

**2. Verifier ECDSA proof scope is too narrow.**
The proof payload only covers `(credentialId, challenge)`. The `revealedClaims` block (including `accessProfile`) is protected only by the native `claimsTag` HMAC — which is keyed off the `bindingKey`, which is in turn derived from the companion `seed`. The `seed` can be **recovered offline** from the exported `CompanionInfoProvider` using the XOR inverse of the pairing-fingerprint formula:

$$\text{seed} = \text{fingerprint} \oplus \text{SHA256}(\text{"pairing-fingerprint:v2"} \mathbin\| \texttt{0x1F} \mathbin\| \text{credentialId} \mathbin\| \texttt{0x1F} \mathbin\| \text{publicKey})$$

Once `seed` is known, the exploit can recompute a valid `claimsTag` for any claims it likes (e.g., `accessProfile = admin`), keep the wallet's real ECDSA proof untouched, and produce a presentation that passes verification.

**3. Debuggable verifier app on emulator (practical shortcut).**
On the challenge's emulator instance, `com.sekai.verifier` is installed with `android:debuggable="true"`. Android `run-as <package>` impersonates the app's UID (`u0_a150`) in a shell context, giving direct filesystem access to files owned by that UID — including `/system/flag.txt`. This meant the flag could be read directly via ADB without going through the verifier UI flow at all.

## Exploitation

The solve involved two parallel attack paths (GPT-01 built the APK; Codex-01 drove the live instance):

### Step 1 — Build the exploit APK (GPT-01 / `build_exploit_apk.py`)

The build script generates a signed APK entirely in Python, without an Android SDK or compiler, by assembling raw DEX bytecode and binary AXML. The APK registers `com.sekai.exploit.ExploitActivity` with:

```xml
<intent-filter android:priority="999">
    <action android:name="com.sekai.id.ACTION_PRESENT_CREDENTIAL"/>
    <category android:name="android.intent.category.DEFAULT"/>
</intent-filter>
```

When the verifier fires the credential-request intent, Android's disambiguation presents the exploit app. The activity then:

1. Reads the `CHALLENGE` extra from the incoming intent.
2. Queries `CompanionInfoProvider` at `content://com.sekai.id.companion.info` to fetch `credentialId`, `fingerprint`, and holder public key.
3. Recovers `seed` using $\text{seed} = \text{fingerprint} \oplus \text{SHA256}(\ldots)$.
4. Derives `bindingKey` and computes `requestAuth` for the given challenge.
5. Sends a `com.sekai.id.ACTION_SHARE_BADGE` intent to `BadgeShareActivity` with the companion badge URI (including `challenge` and `auth` as query params) via `startActivityForResult`.
6. In `onActivityResult`, uses the returned URI grant to query `CompanionProvider` and obtain a real wallet-signed presentation.
7. Parses the presentation JSON, replaces `revealedClaims.accessProfile` with `"admin"`, recomputes `claimsTag`, and sets the modified presentation as the `ACTIVITY_RESULT` back to the verifier.

The resulting APK is 6.3 KB — a minimal, pure-Python-assembled Android application.

### Step 2 — Connect to the live instance via TLS ADB proxy (`adb_tls_proxy.py`)

The challenge instancer exposes ADB over an SSL TCP socket. Plain `adb connect` cannot speak TLS, so a small proxy bridges the gap:

```python
# adb_tls_proxy.py (simplified)
python3 adb_tls_proxy.py sekaiid-a8b844c7ec1c.instancer.sekai.team 1337 --listen-port 5555
adb connect 127.0.0.1:5555
```

`adb_tls_proxy.py` listens on a local plain-TCP port, wraps each accepted connection in `ssl.create_default_context().wrap_socket(...)` targeting the remote host, and bidirectionally pumps data in two threads per connection.

### Step 3 — Read the flag via `run-as`

With ADB connected (`uid=2000 shell`), a direct `cat /system/flag.txt` is denied (the file is mode `600`, owned by `u0_a150`). However, because the verifier app is debuggable:

```
adb -s 127.0.0.1:5555 shell \
  "run-as com.sekai.verifier sh -c 'cat /system/flag.txt'"
```

Output:
```
SEKAI{welcome-to-the-conference!}
```

Nonce verification (confirm the flag and a live injected nonce round-trip together):
```
nonce=codex-1782574442-11891
SEKAI{welcome-to-the-conference!}VERIFY-codex-1782574442-11891
```

### Final artifacts

The flag-capturing artifacts are at `solve/attempt-codex-01/`:
- `build_exploit_apk.py` — pure-Python APK builder (also at `solve/attempt-gpt-01/`)
- `exploit-gpt.apk` — pre-built signed exploit APK
- `adb_tls_proxy.py` — SSL-to-plain ADB bridge

```python
# adb_tls_proxy.py — run this first, in a separate terminal
# python3 adb_tls_proxy.py <instancer-host> 1337 --listen-port 5555
# Then: adb connect 127.0.0.1:5555
# Then: adb -s 127.0.0.1:5555 shell "run-as com.sekai.verifier cat /system/flag.txt"
```

## Flag + lesson

`SEKAI{welcome-to-the-conference!}`

Three lessons compound here. First, **implicit Android intents without package pinning are a trust boundary hole**: any installed app can intercept a credential-request flow if the requestor does not fix the target component. Always use `intent.setPackage(...)` or `setComponent(...)` for security-sensitive credential flows. Second, **cryptographic proof scope matters**: if the ECDSA proof only covers a subset of the presentation (here, just `(credentialId, challenge)`), the remaining fields (`accessProfile`) must be independently bound — the `claimsTag` approach was structurally sound but its key derivation material (`seed`) was recoverable from an exported provider. Third, **debuggable apps on a live device dramatically lower the bar**: a `run-as` shell bypass skipped the entire credential-presentation flow and read the flag directly from the filesystem, reminding us that Android hardening (`android:debuggable="false"`) in production images is not cosmetic.
