#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", required=True)
    args = parser.parse_args()

    # Reproduces Form1.button1_Click IL:
    # maskedTextBox1.Text = "FLAG-" + maskedTextBox1.Name + "vc" + button1.Name
    masked_textbox_name = "maskedTextBox1"
    button_name = "button1"
    flag = "FLAG-" + masked_textbox_name + "vc" + button_name

    exe = Path(__file__).resolve().parents[2] / "handout" / "119bf9c54bbac262a37b90cc24d2bedc.zip"
    if not exe.exists():
        print("handout missing", file=sys.stderr)
        return 2

    print(f"NONCE={args.nonce}")
    print(f"FLAG={flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
