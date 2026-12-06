#!/usr/bin/env python3
import importlib.util

spec = importlib.util.spec_from_file_location("row2", "solve/attempt-codex-01/extract_row2_password.py")
row2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(row2)

for password in ["FCRC53", "fcrc53"]:
    ok, flags, snippet = row2.login(password)
    print(f"PW {password} ok={ok} flags={flags}")
    print(snippet[:2500])
