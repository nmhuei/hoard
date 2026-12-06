# Can you see through the star  ·  2 points  ·  Reverse Engineering

## Challenge
RingZer0 practice challenge — **Reverse Engineering**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/110) (login required).

> Download the file MD5 sum: 119bf9c54bbac262a37b90cc24d2bedc

## Handout
```
handout/
└── 119bf9c54bbac262a37b90cc24d2bedc.zip
```

## Analysis

- Codex attempt 01 recovered the WinForms click-handler IL without executing the PE. `Form1.button1_Click` sets the masked textbox to `"FLAG-" + maskedTextBox1.Name + "vc" + button1.Name`, yielding candidate `FLAG-maskedTextBox1vcbutton1`. The candidate reproduced through the nonce gate with `VERIFY-star-codex01-20260703-001`; queued for human RingZer0 submission.

## Dead ends

- Mono tools (`monodis`/`pedump`) were not present in the sandbox; switched to `dnfile` metadata parsing and direct IL-byte decoding.
