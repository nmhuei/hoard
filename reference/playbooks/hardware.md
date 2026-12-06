# hardware — playbook (hardware/embedded)

> `source sandbox/env.sh` first. Untrusted firmware runs ONLY in the sandbox. Self-verify via MCP
> `verify_flag`; flag matches the comp's `flag_format`. Full hardware toolchain NOT yet installed
> (ISSUES #2) — general tooling + on-demand installs for now.

## Toolchain (current — general-purpose; specialised tools install on demand)
- **carving/firmware:** `binwalk -e`, `foremost`, `strings`, entropy plots; Ghidra headless (`ghidra_decompile`) once the arch is known; `unblob` (install on demand).
- **logic/protocol:** `sigrok-cli`/PulseView decoders (install on demand) or hand-decode a CSV/VCD in python; `numpy/scipy` for edge/timing recovery.
- **RF/SDR:** `numpy/scipy` demod, `multimon-ng`, `rtl_433` (in the image), `inspectrum` (on demand).
- **side-channel:** `numpy` for CPA/DPA trace correlation; `scared`/`lascar` (on demand).

## Method by shape
- **Protocol capture (UART/SPI/I2C/JTAG/SWD/CAN):** count channels → guess the bus; find the clock; decode framing (start/stop/parity for UART; CPOL/CPHA for SPI; addr+ack for I2C). Recover bytes → flag. Baud from the shortest bit width.
- **Firmware image:** `binwalk -e` to carve rootfs/keys; `strings`+entropy for embedded secrets; identify the CPU (`binwalk -A`, vector table) then Ghidra-decompile the check; for bare ROM, locate the flag-compare routine.
- **FPGA bitstream:** recover ROM/LUT contents (prjxray-style) or simulate the netlist; the flag is usually in initialised block-RAM.
- **RF/IQ:** detect modulation (constellation/spectrogram), demod (OOK/FSK/AM/FM), clock-recover, slice to bits, find the framing → payload.
- **Side-channel traces:** align traces, hypothesise a key byte, correlate (Pearson CPA) leakage model (HW/HD) vs traces; peak → key byte; repeat.

## Key technique
The flag is almost always *encoded in a signal/firmware*, not hidden by crypto — recover the **physical layer** (bus/modulation/timing) first, then the bytes fall out. Verify the decode end-to-end locally.
