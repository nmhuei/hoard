#!/usr/bin/env python3
import importlib.util
import itertools

spec = importlib.util.spec_from_file_location("row2", "solve/attempt-codex-01/extract_row2_password.py")
row2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(row2)

letters = "fcrc"
for bits in itertools.product([str.lower, str.upper], repeat=len(letters)):
    pw = "".join(fn(ch) for fn, ch in zip(bits, letters)) + "53"
    ok, flags, snippet = row2.login(pw)
    wrong_case = "Password case is wrong" in snippet
    invalid = "Invalid credentials" in snippet
    print(f"TRY {pw} ok={ok} wrong_case={wrong_case} invalid={invalid} flags={flags}")
    if flags or (not wrong_case and not invalid):
        print(snippet[:3000])
