# Commit to Memory

| Property | Value |
| :--- | :--- |
| **Category** | `Steganography` |
| **Points** | `100` |
| **Solves** | 59 |

## 📝 Description

┌─────────────────────────────────────────────────────────────────┐
 │  $ git log --pretty=format:'%h %s' ── /home/dev/small-project    │
 └─────────────────────────────────────────────────────────────────┘
STEG/WAVE-02 :: COMMIT-TO-MEMORY
HEAD @ main
Commit to Memory
I had an idea for a complex Reverse challenge using live GitHubs that didn't quite work out. What we have here is sort-of based on that idea.
The conciet: A researcher exported a side project as a git bundle. Two files, roughly 55 commits, all of it aggressively unremarkable. The README is a stub. The CHANGELOG grows one line per commit. The commit messages are the boring vocabulary of routine housekeeping: "fix typo," "bump patch," "reformat with black."
grep -r POCTF returns nothing. strings on every blob returns nothing. And yet the flag is there.
SUBJECT: git bundle  |  ~55 commits  |  two files  |  nothing unusual
::
A researcher's side project, exported as a git bundle.
::
README is a stub. CHANGELOG grows one entry per commit.
::
The commit messages are all boring dev housekeeping.
::
Text search returns nothing. Yet the flag is in there.
->
Not everything git remembers is in your working tree.
Artifact
The bundle is one file; clone it and browse:
git clone commits.bundle repo
cd repo
git log
commits.bundle
e68a32f9346fc6630aaa6bc68bff006e242839eec1385e209fbd1c773e46d9e7
(per-team; each team's history differs)
README.txt
(intro; skeleton git-clone command)
Submit Flag
Submit the full
POCTF{...}
or just the nonce.
COMMIT


## 📦 Files & Resources

| File / Resource | Source | Status | Local Path / URL |
| :--- | :--- | :--- | :--- |
| `commits.bundle` | `platform_attachment` | ✅ Downloaded | [commits.bundle](commits.bundle) |
| `README.txt` | `platform_attachment` | ✅ Downloaded | [README.txt](README.txt) |

## 🚩 Flag & Solution

- [ ] Solved

```
FLAG{...}
```

### Writeup / Notes

*(Write your solution steps and notes here)*
