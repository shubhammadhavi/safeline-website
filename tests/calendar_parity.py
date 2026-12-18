"""Compare with the immutable pre-migration generator across publication boundaries."""

import shutil
import sys
import tempfile
from pathlib import Path

import parity

for clock in ("2026-12-18T12:59:59", "2026-12-18T13:00:00", "2027-03-16T00:00:00"):
    with tempfile.TemporaryDirectory() as tmp:
        parity.CLOCK = clock
        old, new = Path(tmp) / "before", Path(tmp) / "after"
        shutil.copytree(parity.ROOT / ".baseline/src", old / "src")
        parity.copy_reference_inputs(new / "src")
        script = old / "src/build.py"
        script.write_text(script.read_text().replace("2026-12-18T23:40:00", clock))
        expected = parity.expected_refresh(parity.build(old))
        actual = parity.build(new)
        if actual != expected:
            sys.exit(f"Output changed at {clock}")
        print(clock, sum(map(len, actual.values())), "files matched expected output")
