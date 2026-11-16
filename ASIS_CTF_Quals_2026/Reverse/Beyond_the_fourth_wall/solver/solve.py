#!/usr/bin/env python3
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / 'challenge' / 'Beyond' / 'scouting_report.c'


def main():
    data = SRC.read_text()
    blocks = re.findall(r'/\*([x]+)\*/', data)
    print(f'comment_blocks={len(blocks)}')
    print('lengths=', [len(x) for x in blocks[:64]])
    print('raw=', ''.join(map(lambda x: str(len(x)), blocks)))
    print('TODO: apply challenge-specific fourth-wall decoder')


if __name__ == '__main__':
    main()
