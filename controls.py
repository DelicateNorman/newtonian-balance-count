"""The minimum checker must not accept a spurious seventh minimum."""

import json
import runpy
from pathlib import Path

prog = runpy.run_path("minima.py")
check = prog["validate"]
data = json.loads(Path("example.json").read_text())
if check(data) != (4, 6):
    raise AssertionError("example")
for reason, extra in [
    ("insufficient curvature or accuracy", ["-0.534724956493248828", "0", "1e-8"]),
    ("insufficient curvature or accuracy", ["10", "10", "1e-8"]),
    ("overlap", data["balls"][1]),
    ("ball near pole", ["1", "0", "1e-4"]),
    ("radius", ["0", "3", "0"]),
]:
    try:
        check(dict(data, balls=data["balls"] + [extra]))
    except ValueError as exc:
        if str(exc) != reason:
            raise
        print("rejected", extra, reason)
    else:
        raise AssertionError(extra)
