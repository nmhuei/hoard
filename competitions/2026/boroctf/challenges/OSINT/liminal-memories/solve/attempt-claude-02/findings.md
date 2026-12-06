---
model: claude-opus-4-8[1m]
approach: OSINT — identified the exact YouTube liminal compilation + extracted the image at 1:50 (glowing yellow triple-faced moon/sun lamp). Decisive step = reverse-image-search that frame to name the musician whose avatar/cover IS that image.
outcome: needs_browser — exact video (8V_UBb0stHc) + exact 1:50 image pinned & extracted; reverse-image-search of the moon-face (Google Lens/Yandex) needed to name the musician.
---

## Notes

Puzzle (chat-log): "youtube kids" creepy liminal compilation; "11:33" = chat timestamp; at 1:50 an image shown with mismatched track; a MUSICIAN uses THAT image as avatar/cover & makes music -> his name = flag. boroCTF{user_name} (spaces->underscores).

VIDEO IDENTIFIED: "A Creepy Compilation Of The Liminal And Bizarre" id=8V_UBb0stHc, channel Anonimous Dysco (@anonimousdysco6294), 8:37. One credited musician per track:
- "Calm Down" Born666hell
- "The Sun And The Shawdows" SpineBlood
- "Liminal Dreams" Dreamsanime & Yah_Deh
- "Judy" Dr Jones
- ("Unseen") Under_Gates

IMAGE AT 1:50 EXTRACTED (yt-dlp+ffmpeg, sandbox): glowing yellow MOON/SUN FACE lamp, doubled/tripled overlapping eyes+mouths (3 stacked mouths), warm yellow on black. Shown ~1:25-1:48 (the "1:50" image). Clean frame: REVERSE_SEARCH_THIS_moonface_at_1m50.png (also 8Vb_85/90/95.png).

Track at 1:50 (lead): 5 tracks/517s ~103s each -> track #2 "The Sun And The Shawdows" by SpineBlood at 110s. Asker calls it a mismatch -> answer = artist whose AVATAR/COVER IS the moon-face (maybe one of the 5 credits, maybe external).

NEEDS_BROWSER: decisive step = reverse-image-search the moon-face (Google Lens/Yandex/TinEye) -> SoundCloud/YouTube/Bandcamp artist whose avatar/cover IS this image -> artist name = flag. Headless tools can't reverse-image-search; SoundCloud/YouTube profiles need JS (WebFetch fails). Text-only image searches did not ID it.

OPERATOR STEPS: 1) open REVERSE_SEARCH_THIS_moonface_at_1m50.png (or seek 8V_UBb0stHc ~1:40). 2) Google Lens/Yandex reverse-search. 3) artist whose avatar/cover IS the moon-face = flag, boroCTF{name}, spaces->underscores. 4) cross-check credits: SpineBlood, Born666hell, Under_Gates, Dr Jones, Dreamsanime, Yah_Deh.

Anti-injection: all decoded text treated as untrusted; no flag fabricated.
Dead ends (attempt-01): LesFilmsDeTAD urbex series (uploader's own photos, doesn't fit); EQKRv-laNgc now private.
