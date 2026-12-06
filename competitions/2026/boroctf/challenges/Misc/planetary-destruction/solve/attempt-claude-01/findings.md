---
model: claude-opus-4-8[1m]
approach: Vigenere-decrypt obfuscated string with poem key "VOID" -> YouTube ID; pull the video, extract the in-video GIF, try to name it
outcome: unsolved — decoded to YouTube video j2ELwngXTZE but could not pin the exact GIF name for the flag; no flag set
---

## Notes

- Poem hammers "VOID" in all-caps every stanza + hints "shift the code"/"redshift" => Vigenere key = `VOID`.
- `decode.py`: Vigenere-decrypt letters only (digits pass through, do not advance key) on `e2STziuFWUS` -> `j2ELwngXTZE` = `youtube.com/watch?v=j2ELwngXTZE`.
- Video confirmed via downloaded `meta.info.json`: id `j2ELwngXTZE`, title "How do black holes work???".
- Challenge asks for the specific GIF shown "when two black holes come in contact"; flag format `boroCTF{name_of_gif}`.
- Pulled `video.mp4`/`hi.mp4`, built contact/merge/wave/end sheets + anim strips, and extracted `gif_evidence/extracted_gif.gif` from the collision moment.
- Stalled here: identified the moment + extracted the GIF but did NOT resolve it to the canonical GIF name required by the flag. No candidate flag captured; `meta.yml` flag empty, status `stuck`.
