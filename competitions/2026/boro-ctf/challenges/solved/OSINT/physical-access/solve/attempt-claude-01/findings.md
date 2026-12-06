---
model: claude-opus-4-8[1m]
approach: knowledge-recall OSINT — identify the Windows accessibility-binary lock-screen bypass (Sticky Keys / Utilman)
outcome: solved — flag boroCTF{sethc.exe}; solved inline (no script captured)
---

## Notes

- Offline, description-only OSINT (100 pts). Prompt: locked out of a Windows PC, physical access, "one of the two files I can exploit to get back in." Format `boroCTF{explorer.exe}` hints a Windows `.exe` filename.
- Recognized the classic pre-auth physical-access bypass: at the lock screen, Shift x5 launches `sethc.exe` (Sticky Keys) and Win+U launches `utilman.exe` (Utility Manager), both running as SYSTEM. Replacing either with `cmd.exe` via a live USB yields a SYSTEM shell before login.
- The two exploitable files are `sethc.exe` and `utilman.exe`; either is valid. Submitted `boroCTF{sethc.exe}` — accepted.
- No script/binary interaction needed; pure recall. solved_by: user.
