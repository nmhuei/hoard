#!/usr/bin/env python3
import importlib.util
import shutil

mods = ["pymssql", "pyodbc"]
bins = ["tsql", "sqsh", "sqlcmd", "isql", "nmap"]

print("python_modules")
for mod in mods:
    print(f"{mod}: {bool(importlib.util.find_spec(mod))}")

print("binaries")
for name in bins:
    print(f"{name}: {shutil.which(name) or ''}")
