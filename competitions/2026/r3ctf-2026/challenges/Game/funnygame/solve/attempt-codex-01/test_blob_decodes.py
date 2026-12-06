#!/usr/bin/env python3
from pathlib import Path
import base64, hashlib, itertools, string

blob1 = bytes.fromhex("185B843740A46F763203CAA824C4F200F35F84546493142757D3761E28634DCF")
blob2 = bytes.fromhex("24E4EDC3F871CA195EBE5906A0320CF83287F91524234F7D8D51E0436BD0B222")
suffix_order = "9A3144F2A18C703DE21BCC8011D792BE4AF0D65A17CEF01362A720B8AF44981D"
suf = bytes.fromhex(suffix_order)
names = b"ChartManifestPerfectLedgerReplayBufferTimingWindowComboGateTapRecorderLatencyProofRingPaletteAccuracySnapshotDifficultySealGhostChartPackedChartAudioFingerprintTapLedgerHiddenChartShardLocalHint"

def xor(a,b):
    return bytes(x^y for x,y in zip(a, itertools.cycle(b)))

def show(label, data):
    printable = sum(c in bytes(string.printable, "ascii") for c in data)
    print(label, data.hex(), repr(data), "printable", printable, "/", len(data))
    for enc in (base64.b64encode,):
        pass

def main():
    cands = {
        "blob1": blob1,
        "blob2": blob2,
        "blob1^blob2": xor(blob1, blob2),
        "blob1^suffixes": xor(blob1, suf),
        "blob2^suffixes": xor(blob2, suf),
        "blob1^sha256(suffixes)": xor(blob1, hashlib.sha256(suf).digest()),
        "blob2^sha256(suffixes)": xor(blob2, hashlib.sha256(suf).digest()),
        "blob1^md5namescycle": xor(blob1, hashlib.md5(names).digest()),
        "blob2^md5namescycle": xor(blob2, hashlib.md5(names).digest()),
    }
    for k,v in cands.items():
        show(k,v)
    print("sha256 suffix", hashlib.sha256(suf).hexdigest())
    print("md5 suffix", hashlib.md5(suf).hexdigest())

if __name__ == "__main__":
    main()
