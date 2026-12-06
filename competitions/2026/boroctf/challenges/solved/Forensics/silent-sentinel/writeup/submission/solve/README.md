# Solve — Silent Sentinel (manual shell, no Python script)

The solve used two shell commands; no standalone script was written.

## Commands

```bash
# 1. Carve the raw TCP stream payload from the anomalous port-8080 conversation
tshark -r space.pcap \
  -Y 'tcp.stream==0 && ip.src==192.168.51.99 && tcp.len>0' \
  -T fields -e tcp.payload \
  | tr -d '\n' \
  | xxd -r -p \
  > recovered.jpg

# 2. Confirm file type + read EXIF (identifies satellite as Vanguard 1)
file recovered.jpg
exiftool recovered.jpg   # or: identify -verbose recovered.jpg
```

The EXIF `ImageDescription` field reads "Satellite, Vanguard 1, Backup." — flag: `boroCTF{Vanguard_1}`.

See `../archive/writeup.md` for the full step-by-step.
