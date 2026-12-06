#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$here/../.." && pwd)"
if [[ $# -ne 1 ]]; then echo "usage: $0 payload.js" >&2; exit 1; fi
raw="$here/.cache/payload.raw"
mkdir -p "$here/.cache"
cp "$1" "$raw"
printf '//' >> "$raw"
exec "$here/.cache/initramfs/lib64/ld-linux-x86-64.so.2" \
  --library-path "$here/.cache/initramfs/usr/lib/ladybird" \
  "$root/handout/pwn_3in1/artifacts/qemu-system-x86_64" \
    -L "$root/handout/pwn_3in1/artifacts/pc-bios" \
    -kernel "$root/handout/pwn_3in1/artifacts/bzImage" \
    -cpu max,+smap,+smep,+fsgsbase \
    -smp 1 -m 256M \
    -initrd "$root/handout/pwn_3in1/artifacts/initramfs.cpio.gz" \
    -append "console=ttyS0 quiet loglevel=3 oops=panic panic_on_warn=1 panic=-1 page_alloc.shuffle=1 rdinit=/init" \
    -no-reboot -display none -monitor none \
    -chardev stdio,id=serial0,signal=off,mux=off \
    -serial chardev:serial0 \
    -audiodev none,id=snd0,in.mixing-engine=off,out.mixing-engine=off,in.fixed-settings=off,out.fixed-settings=off,timer-period=10000 \
    -device virtio-sound-pci,audiodev=snd0,streams=4,ioeventfd=off \
    -drive format=raw,file="$raw",if=virtio,readonly=on,cache=unsafe
