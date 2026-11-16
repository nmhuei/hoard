#!/usr/bin/env python3
"""Run the existing draft unchanged against the declared service port."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solver"))
import solve

solve.HOST = "172.31.102.101"
solve.PORT = 10065
solve.main()
