#!/usr/bin/env python3
"""
Franklin — BoroCTF 2026 Rev 200 pts
Dumps GSUB ligature rules from the Franklin TrueType font to recover the flag.

Usage:
    pip install fonttools
    python3 solve_franklin.py <path-to-Franklin-font>
    # default path: handout/Franklin (relative to challenge root)
"""

import sys
from fontTools.ttLib import TTFont

GLYPH_CHAR = {
    "braceleft": "{",
    "braceright": "}",
    "underscore": "_",
    "zero": "0",
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
    "space": " ",
}

def glyph_to_char(name: str) -> str:
    return GLYPH_CHAR.get(name, name)

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "handout/Franklin"
    font = TTFont(path)

    gsub = font.get("GSUB")
    if gsub is None:
        print("No GSUB table found.")
        return

    for lookup in gsub.table.LookupList.Lookup:
        for subtable in lookup.SubTable:
            if not hasattr(subtable, "ligatures"):
                continue
            for first_glyph, ligature_list in subtable.ligatures.items():
                for lig in ligature_list:
                    components = [first_glyph] + lig.Component
                    decoded = "".join(glyph_to_char(g) for g in components)
                    print(f"Ligature input : {components}")
                    print(f"Decoded string : {decoded}")
                    print(f"Result glyph   : {lig.LigGlyph}")
                    print()

if __name__ == "__main__":
    main()
