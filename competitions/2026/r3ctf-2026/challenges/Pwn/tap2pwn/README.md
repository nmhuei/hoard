# tap2pwn  ·  Pwn

## Challenge

_ret2shell challenge id `31` · game 1 · added 2026-07-04._
_Category inferred (R3CTF does not disclose categories); discipline set at solve time._

The year is 2020.

Every shitty Onetap v3 config is packed with a million bloated, pasted JSes and resold for hundreds of dollars.

Behind every pasted placebo "resolver", rainbow watermark, and $200 config was a scripting engine nobody bothered to threat-model.

Could you have been the one to turn the paste economy against itself, putting an end to the grift?

Let’s find out…

You can view an example of RCE [here](https://drive.google.com/file/d/16_wDv8ehgogdtuFB8M02t7MlyO4YgH_9/view?usp=sharing)  

Requirements for RCE demo:
 
Please send your exploit as one .js file  
Game must continue to function normally after RCE demonstration(popcalc)  
No bruteforcing. Only **3** attempts allowed per team  


**NOTE: ALL PARTS OF THE ATTACHMENTS WERE DOWNLOADED FROM SHADY SOURCES. RUN AT YOUR OWN RISK.**

Download attachments 

[Google Drive](https://drive.google.com/file/d/1e1ukvXzEnuth81GIMdN-PhyAUSVdi3t5/view?usp=sharing)  
[Baidu Pan](https://pan.baidu.com/s/1wZhcZpjZV5uiryqGRnxugw?pwd=R326)

Password: `tap2pwn`

**⚠ MALWARE:** attachments 'downloaded from shady sources, run at your own risk' → sandbox-only, never on host. Deliver exploit as one `.js` file; game must keep running after RCE (popcalc). 3 attempts/team.

## Handout

`lugi3g.dll` (9 MB, PE32 x86 — the Onetap v3 scripting engine; the RE/exploit-dev target). Find the RCE bug in its script VM and craft the `.js` exploit.

_The 12.49 GB CS:GO 2020 game build (`2020.zip`) needed for the LIVE popcalc demo is NOT in-repo — it's in `~/Downloads/tap2pwn.zip` (operator). The 3-attempt live demo is operator-driven; the DLL reversing + `.js` exploit-dev is the sweepable part._ Zip pw `tap2pwn`. **⚠ malware — sandbox/analysis only, never execute on host.**

## Analysis

## Dead ends
