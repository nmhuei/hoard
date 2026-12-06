---
model: claude-opus-4-8[1m]
approach: tshark TCP-stream carve of anomalous port-8080 file transfer -> recovered JPEG -> identify satellite
outcome: candidate flag boroCTF{Vanguard_1}
---

## Notes

pcap space.pcap: one TCP conv 192.168.51.99:49340 -> 192.168.51.50:8080 (~84KB) + 108 UDP
telemetry packets (port 5005) = decoy noise (ALT/PWR sensor JSON).

HTTP export-objects mis-parsed the transfer. Carved raw client payload of tcp.stream 0:
  tshark -r space.pcap -Y 'tcp.stream==0 && ip.src==192.168.51.99 && tcp.len>0' \
    -T fields -e tcp.payload | tr -d '\n' | xxd -r -p > stream.bin  (-> recovered.jpg)

Complete JPEG (FFD8..FFD9), 800x653. EXIF: Smithsonian NASM 2004-50624-50,
accession A19761019000, "Satellite, Vanguard 1, Backup." Image = iconic spherical
Vanguard 1 with six antenna whips.

Format boroCTF{satellite_name_with_underscores} -> boroCTF{Vanguard_1}
Ambiguity: capitalization (Vanguard vs vanguard); "1" is numeral.
