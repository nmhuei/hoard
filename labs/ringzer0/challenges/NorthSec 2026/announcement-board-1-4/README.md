# Announcement Board (1/4)  ·  1 point  ·  NorthSec 2026

## Challenge
RingZer0 practice challenge — **NorthSec 2026**, worth **1** point · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/420) (login required).

> Theme: Axolotzl: We believe in community. And an informed community is a strong community. The Announcement Board has, duh, announcement boards, all around the city to send messages with some LED panels. The fascists have managed to take control of them and send their shitty propaganda. It's time to send a message of our own, and shut down these backwards jocks. Here's the admin panel of the Announcement Board. Let's find our way in, shall we? Challenge: This challenge can be accessed using the Spawn2Pwn project. See detail here . Use the following to spawn the track:     $spawn2pwn spawn 14

Connect / go to:
- https://ringzer0ctf.com/spawn2pwn

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- attempt-codex-01: Public RingZer0/Spawn2Pwn recon only exposes documentation; solving requires an actual Spawn2Pwn track 14 target from Discord/WireGuard.

## Dead ends
- attempt-codex-01: `/spawn2pwn` and `/challenges/420` public fetches do not reveal the spawned service URL. Chrome extension control was unavailable, and Chrome AppleScript/UI automation did not provide a usable challenge page or Discord bot state in this session.
