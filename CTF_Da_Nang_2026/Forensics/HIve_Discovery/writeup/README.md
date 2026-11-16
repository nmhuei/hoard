# Digital Dragons 2026 (DDC) — Forensic & Reverse Engineering Solutions

**Contest:** Digital Dragons: The Cybersecurity Challenge 2026 (VKU Da Nang)  
**Target Media:** Removable Storage (`/media/noname/01DD40E168C1E620/`)  
**Working Directory:** `/home/noname/Videos/forensics/`  

---

## Solved / Analyzed Challenges

### 1. [Challenge 145: HIve Discovery](file:///home/noname/Videos/forensics/challenge_145_hive_discovery/WRITEUP.md)
- **Category:** Forensics (500 pts)
- **Prompt:** `"I have a persistent key's value to keep me alive at the system. Discover the hives and chase me!"`
- **Root Cause & Discovery:**
  - Active Registry Hive: `C:\WINDOWS\system32\config\software`
  - Key: `HKLM\Software\Microsoft\Windows\CurrentVersion\Run`
  - **Persistent Key Name:** `WD-WX51E93FU863`
  - **Persistent Value Data:** `C:\Windows\System32\vmx64to32.exe`
  - Payload Call Chain: `vmx64to32.exe` -> `libmainDLL-3.dll` -> `ConnectToUrl("https://vku.udn.vn")` with User-Agent `myUrlConnector/1.3`.
- **Flag Candidates:**
  - `flag{WD-WX51E93FU863}`
  - `flag{C:\Windows\System32\vmx64to32.exe}`
  - `flag{vmx64to32.exe}`
  - `flag{myUrlConnector/1.3}`
  - `flag{https://vku.udn.vn}`
- **Artifacts:** See [`challenge_145_hive_discovery/`](file:///home/noname/Videos/forensics/challenge_145_hive_discovery/)

---

### 2. [Challenge 146: Scan My Wi-Fi](file:///home/noname/Videos/forensics/challenge_146_scan_my_wifi/WRITEUP.md)
- **Category:** Reverse (500 pts)
- **Prompt:** `"Scan the school active Wi-Fi setting up for the Digital Dragon. Extract the whole firmware and check the credential."`
- **Discovery & Setup:**
  - Exam Room Active Wi-Fi: `Phong thi 4` (2.4GHz Ch 13) / `Phòng thi 4_5GHz` (5GHz Ch 36), BSSID `60:38:E0:8B:4F:F4` / `60:38:E0:8B:4F:F5`.
  - Tools provided on USB: `Tools/ESP/` (`esptool`), `CH341SER` (CH340/CH341 UART driver), `binwalk`.
  - Automation scripts prepared:
    - [`dump_and_extract.sh`](file:///home/noname/Videos/forensics/challenge_146_scan_my_wifi/dump_and_extract.sh) — Auto-dumps full ESP flash via `esptool.py`.
    - [`analyze_firmware.py`](file:///home/noname/Videos/forensics/challenge_146_scan_my_wifi/analyze_firmware.py) — Parses NVS partitions & extracts Wi-Fi credentials / flags.
- **Artifacts:** See [`challenge_146_scan_my_wifi/`](file:///home/noname/Videos/forensics/challenge_146_scan_my_wifi/)
