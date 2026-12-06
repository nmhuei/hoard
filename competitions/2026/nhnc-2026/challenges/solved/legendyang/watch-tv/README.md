# watch tv  ·  legendyang · 500 pts

## Challenge

**Remote:** `http://tpe.chal2.teagod.tech:8000/`

watching tvvvvvvvvvv
	
	https://drive.google.com/drive/folders/1M5l7ni-qAgIxroSA42jMB5OJI_-xz33h?usp=sharing

## Handout

_(none)_

## Analysis

- attempt-codex-05 solved path: search the TV UI for `chal:8080/hitme`, open the `watchtvpwn7391` result (`kk-h-pTHYNk`), whose YouTube description is preserved by `video_info` as `<img src="http://chal:8080/hitme">`; QML renders `clickedVideoDesc` as rich text in a `Text` item, so Qt fetches the internal image URL and the paired panel reveals `NHNC{ssrf_tv_local_ec82392242c24b059c86fb9f4feca56b}`.

## Dead ends

- attempt-codex-02 visual/LSB-plane pass: carved embedded PNG/JPEG assets from `watchingtv_binonly.zip`, captured/analyzed local noVNC rendered frames, and downloaded/analyzed 100 exact backend YouTube thumbnails; RGB/alpha LSB planes and printable-bitstream scans showed only Qt/UI assets or ordinary JPEG noise, with no `grey{...}`/`NHNC{...}` marker.
- attempt-codex-03 backend argument/wrapper pass: `yt_api.pl` `play` payloads reach `yt-dlp` only as one `https://www.youtube.com/watch?v=<id>` argv element; the compiled wrapper uses list-style `subprocess.run(["perl","backend/yt_api.pl",...])`/QProcess constants, not a shell; direct QML method SSRF, play-video URL SSRF, and packaged PipeViewer cache/config poisoning did not yield a user-controlled `http://chal:8080/hitme` request.
- attempt-codex-03 live instance/proxy pass: created real instancer sessions with the local CTFd token and identified noVNC/panel subdomains; direct panel `Host: chal` is blocked by the front vhost router, forwarded/duplicate/userinfo/absolute-form Host tricks failed, noVNC static traversal failed, websockify ignores target parameters, and live noVNC Search/Channels SSRF payloads did not hit `chal-panel`.
- attempt-gpt-01 backend-only description probe: `video_info` preserves `player_response.videoDetails.shortDescription` after only URL-decoding it, so a description starting with `<img src="http://chal:8080/hitme">` survives in backend JSON; end-to-end Qt/RichText image fetching and a real flag could not be self-verified because this handoff omits the runnable QML/PyInstaller runtime and offline rules forbid using the live instance.
- attempt-codex-04 transform-domain pass: carved 1,972 embedded media assets from `watchingtv_binonly.zip`, scanned RGB/Y and alpha-channel 8x8 DCT coefficient parity/sign bitstreams plus FFT/high-pass contact sheets over 732 larger assets; all hits counts were zero and reviewed frequency planes were ordinary Qt/UI textures, not a hidden `grey{...}`/`NHNC{...}` payload.
- attempt-codex-04 QML/resource pass: recovered `ui/main.qml` and `backend/yt_api.pl` from the bundled binary, confirming absolute thumbnail URLs are trusted but no hidden config setter exists; QML search/channel input uses `stripHtml(/<[^>]*>/g)`, and the only incomplete `<img src='http://chal:8080/hitme'` sanitizer survivor was live-tested through Search and Channel with no panel flag.
- attempt-codex-04 PipeViewer/category pass: recovered `WWW::PipeViewer` config-dir/state handling (`config_dir` defaults to `.`, with `instances.json`/`current_instance.json` under that dir) and found no QML-exposed way to write it; a fresh live instance category-click sweep over News/Music/Gaming/Sports/Movies/Tech rendered thumbnails but never hit the panel flag.
- attempt-codex-05 tool-fingerprint pass: fingerprinted the Nuitka/PySide6 6.11.0 wrapper, hidden `VoiceSearchHandler`/Groq config, gamepad key map, `config.yaml.example`, and embedded `WWW::PipeViewer` 6.00 parser/source; live-tested hidden `F`/voice-key hypotheses plus PipeViewer channel URL-form payloads, but no path wrote `invidious_instance`, invoked voice search, or made the panel hit `http://chal:8080/hitme`.

> _Note: handout `watchingtv_binonly.zip` is gitignored (size >GitHub limit) — re-download from the platform._
