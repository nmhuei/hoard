---
model: claude-opus-4-8[1m]
approach: render hex pixel-stream; recognize stylized artistic QR (star/square/smiley = decoy finders); rebuild as 33x33 QR v4 with STANDARD finders; Reed-Solomon-validated decode
outcome: SOLVED — boroCTF{I_f1%ed_wHat_w4$_br0Ken}; decoded identically by cv2.QRCodeDetector AND pyzbar
---

## Notes
Title "Judgment of Solomon: birth of reconstruction" => Reed-SOLOMON ECC + rebuilding a damaged QR. Plaintext = "I fixed what was broken".

Prior attempt-01 WRONG: treated the inserted 39-char ASCII decoy block boroCTF{I_C0xL6n"+_d0_it_St11nz_n0w_go} (at char 11830, row 29) as the flag. That is the false mother / decoy. REJECTED.

Correct path:
1. handout/code = one ASCII-hex line; literal '\n' at 26307 then trailer '29478294' (ignore).
2. part1=data[:26307]; remove decoy: hexonly=part1[:11830]+part1[11869:].
3. unhexlify -> 13134 bytes; split on 0x0A -> 66 rows x 198 bytes (FF=white,00=black).
4. = QR v4 (33x33 modules) scaled ~6px x 2px, with 3 corner finders replaced by ICONS (star TL, square TR, smiley BL) => decoders cannot locate it.
5. Sample to 33x33 at module centers (cy=int((y+0.5)*66/33), cx=int((x+0.5)*198/33); black if px==0); OVERWRITE the 3 corner 7x7 regions with the standard QR finder; render 10x + quiet zone; decode.
6. cv2 AND zbar both return the same string -> QR Reed-Solomon ECC validated; % and $ chars are certain. Len 32.

FLAG: boroCTF{I_f1%ed_wHat_w4$_br0Ken}
