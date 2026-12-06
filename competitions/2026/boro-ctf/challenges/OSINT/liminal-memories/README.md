# Liminal Memories  ·  OSINT · 200 pts

## Challenge

I've seen many horrors before. But never on youtube kids. 
11:33
This is some creepy imagery... Interesting music choice at 1:50, for that image I would've chosen the better suited music made by the guy who uses that image.
How about this... I'll convince the guy to change the music he used when displaying that image if you can find me the name of the guy who makes music under that image.
Seperate any spaces with an underscore
flag format: boroCTF{user_name}

Remote: None (offline).

## Handout

None (no handout files — remote/description-only).

## Analysis

Decoded the chat-log: find a creepy YouTube-Kids liminal-spaces compilation, read the image shown ~1:50, identify the musician whose avatar/cover IS that image. Pinned the exact video — "A Creepy Compilation Of The Liminal And Bizarre" (id `8V_UBb0stHc`) — and extracted the 1:50 frame (a glowing yellow triple-faced moon/sun lamp). Credited artists in its description: Born666hell, SpineBlood, Dreamsanime & Yah_Deh, Dr Jones, Under_Gates.

**Stuck at comp close:** the decisive step is a reverse-image-search of the extracted moon-face frame (Google Lens/Yandex/TinEye) to name the musician whose profile uses it — headless tools can't reverse-image-search and text-only image searches didn't ID it; no browser run was made, so the username was never resolved.
