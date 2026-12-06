#!/usr/bin/env python3
"""
tuff ash challenge helper.

The hidden tab 'hidden xander secrets' is a 26-col x 100-row grid where EVERY cell
is boroCTF{<1-3 junk-unicode symbols>}. The real flag is the ONE cell whose
background FILL is colored in the live Google Sheet (the BIG Xander Cat price
980148 == hex #0EF4B4, the fill color of the favorite cell). Google strips cell
fills from every export (xlsx/ods/csv/html), so the colored cell can only be
located in the rendered editor.

Usage:
  python3 read_cell.py A14        # print boroCTF{...} value of a coordinate
  python3 read_cell.py            # dump whole grid (coord -> value)
"""
import sys, re, os
import openpyxl

XLSX = os.path.join(os.path.dirname(__file__), 'sheet.xlsx')
wb = openpyxl.load_workbook(XLSX, data_only=False)
h = wb['hidden xander secrets']

def val(coord):
    return h[coord].value

if len(sys.argv) == 2:
    print(sys.argv[1], '->', repr(val(sys.argv[1].upper())))
else:
    for row in h.iter_rows():
        for c in row:
            if c.value:
                print(c.coordinate, c.value)
