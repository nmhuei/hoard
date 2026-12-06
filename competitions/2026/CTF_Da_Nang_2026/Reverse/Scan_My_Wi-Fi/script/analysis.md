# Analysis — Scan My Wi-Fi

## Acquisition

The challenge has no downloadable attachment. The connected device presented a Silicon Labs CP2102 UART bridge at `/dev/ttyUSB0`; its 115200-baud console identified an ESP-IDF Wi-Fi application. Read-only `esptool flash-id` confirmed:

- Chip: ESP32-D0WD-V3 (revision v3.1)
- Flash: 4 MiB
- MAC: `ec:c9:ff:fe:24:d4`

`esptool read-flash` was used exclusively. Long reads and high baud rates proved unreliable, so `dump_flash_chunks.py` acquired 64 independently verified 64 KiB chunks before concatenating them.

## Firmware image

- File: `script/firmware-esp32-4mb-complete.bin`
- Size: 4,194,304 bytes
- SHA-256: `06b91f35394e1f68ccf91ecb9faecc5b61c2e8e847bc1bd140c367f1369a7597`

Partition table:

| Label | Offset | Size |
| --- | ---: | ---: |
| nvs | `0x009000` | `0x005000` |
| otadata | `0x00e000` | `0x002000` |
| app0 | `0x010000` | `0x140000` |
| app1 | `0x150000` | `0x140000` |
| spiffs | `0x290000` | `0x160000` |
| coredump | `0x3f0000` | `0x010000` |

## Wi-Fi credential

NVS records at `0xB8E0` (`sta.ssid`) and `0xB960` (`sta.pswd`) yield:

- SSID: `VKUDDC_2026`
- Password: `Dr8g0n@fe24d4edca00`

The byte `c` immediately before the password is part of the NVS record CRC, not the password. The password payload itself begins at `0xB980` with `44 72 38 ...` (`Dr8...`).

## Verification

`solver/solve.py` parsed the completed image and printed the credential above. Its synthetic NVS test and the chunk assembly tests pass locally.
