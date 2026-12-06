# Ask G.O.D (01/18)  ·  3 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **3** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/359) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[b2JmdXNjYXRlZA==] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10359

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `dbo.[b2JmdXNjYXRlZA==]` is readable and takes `@AAymxBn9HwG6T2 VARCHAR(32)`.
- Its embedded base64 stage decrypts with a 4-byte repeating XOR key (`23 dc 85 c8`), then the second stage decrypts by subtracting `LXduUXp3V5`.
- The final gate is `@AAymxBn9HwG6T2 = 'e5ebcdce4d0d9691da5e7f374fb2e7fb'`; executing the procedure with that value returns the flag.

## Dead ends
- The decoded procedure name `obfuscated` is only the base64-decoded label; the executable procedure name remains `[b2JmdXNjYXRlZA==]`.
- Direct `SELECT` on the backing tables is denied to `worker`; the intended route is through the stored procedure.
