#!/usr/bin/env python3
import struct
from pathlib import Path

from elftools.elf.elffile import ELFFile


ROOT = Path(__file__).resolve().parents[2]
BIN = ROOT / "solve" / "attempt-codex-01" / "extracted" / "IntroToSparc"


def vaddr_to_offset(elf, addr):
    for seg in elf.iter_segments():
        if seg["p_type"] != "PT_LOAD":
            continue
        start = seg["p_vaddr"]
        end = start + seg["p_filesz"]
        if start <= addr < end:
            return seg["p_offset"] + (addr - start)
    raise ValueError(f"address not mapped: 0x{addr:x}")


def symbol(elf, name):
    for section_name in (".symtab", ".dynsym"):
        sec = elf.get_section_by_name(section_name)
        if sec is None:
            continue
        matches = sec.get_symbol_by_name(name)
        if matches:
            sym = matches[0]
            return sym["st_value"], sym["st_size"]
    raise ValueError(f"missing symbol: {name}")


def words_for_symbol(data, elf, name):
    addr, size = symbol(elf, name)
    off = vaddr_to_offset(elf, addr)
    return addr, [struct.unpack(">I", data[i : i + 4])[0] for i in range(off, off + size, 4)]


def sethi_value(insn):
    # SPARC: sethi %hi(value), rd => imm22 in low 22 bits, actual value is imm22 << 10.
    return (insn & 0x003FFFFF) << 10


def simm13(insn):
    val = insn & 0x1FFF
    if val & 0x1000:
        val -= 0x2000
    return val


def constants_from_sethi_or(words):
    constants = []
    for a, b in zip(words, words[1:]):
        # Good enough for this compiler pattern: sethi imm22, rX; or rX, simm13, rX/rY.
        if (a >> 30) == 0 and ((a >> 22) & 7) == 4 and (b >> 30) == 2 and ((b >> 19) & 0x3F) == 2:
            constants.append(sethi_value(a) | (simm13(b) & 0x3FF))
    return constants


def printable_word(x):
    raw = x.to_bytes(4, "big")
    return all(0x20 <= c <= 0x7E for c in raw)


def main():
    data = BIN.read_bytes()
    with BIN.open("rb") as f:
        elf = ELFFile(f)
        _, main_words = words_for_symbol(data, elf, "main")
        _, show_words = words_for_symbol(data, elf, "show_flag")

    key = next(x for x in constants_from_sethi_or(main_words) if x == 0x464C4147)
    pieces = [x.to_bytes(4, "big").decode("ascii") for x in constants_from_sethi_or(show_words) if printable_word(x)]
    suffix = "".join(pieces)
    flag = "FLAG-" + suffix

    print(f"hex_key={key:08x}")
    print(flag)


if __name__ == "__main__":
    main()
