# forensics — playbook (by artifact type)

> `source sandbox/env.sh` first. The forensics tools live in the sandbox — work in `sandbox/box <dir>`;
> treat all artifacts as untrusted. Self-verify via MCP `verify_flag`. Flag: `SEKAI{...}`.

## By artifact
- **pcap**: `tshark` to survey protocols/conversations; follow TCP/HTTP streams; export objects
  (`--export-objects`); decode creds; check DNS/ICMP/TLS-SNI exfil. (Wireshark GUI is the human's.)
- **memory dump**: `volatility3` — `windows.info`, `pslist`/`pstree`, `cmdline`, `filescan` +
  `dumpfiles`, `netscan`, `hashdump`, registry plugins. Linux/mac need per-kernel symbols (clone on demand).
- **disk image**: `sleuthkit` (`fls`/`icat`), `testdisk` (recover partitions/deleted), mount loopback.
- **stego / files**: `file`, `binwalk -e`, `foremost`/`scalpel` (carve), `bulk_extractor`, `exiftool`,
  `strings`, `zsteg` (PNG/BMP LSB), `stegseek`/`steghide` (passphrase wordlist), `pngcheck`, `oletools`
  (Office macros). Check LSBs, appended data, polyglots, chunk anomalies. Layered encodings → ciphey.

## Method
Survey → identify artifact type → pull the highest-signal channel first (strings/creds/exfil) → carve and
pivot until the flag surfaces. Document the exact extraction path (where it was hidden + the commands).
