"""Rebuild in isolation, including the date ledger, with a frozen IST clock."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLOCK = "2026-12-18T23:40:00"
GOLD = ROOT / "tests/golden.json"


def copy_reference_inputs(destination: Path):
    """Use exactly the original guide corpus for historical comparisons.
    The release and scheduling checks build the entire current corpus separately.
    """
    originals = json.loads(GOLD.read_text())["site"]

    def ignore_new_guides(folder, names):
        if Path(folder) == ROOT / "src/guides":
            return {n for n in names if n.endswith(".md") and Path(n).stem + ".php" not in originals}
        return set()

    shutil.copytree(ROOT / "src", destination, ignore=ignore_new_guides)


def hashes(folder):
    return {
        str(f.relative_to(folder)): hashlib.sha256(f.read_bytes()).hexdigest()
        for f in sorted(folder.rglob("*"))
        if f.is_file()
    }


def build(folder):
    # Historical builds cannot use a lastmod later than their simulated date.
    ledger = folder / "src/sitemap-dates.json"
    dates = json.loads(ledger.read_text())
    for entry in dates.values():
        entry[1] = min(CLOCK[:10], entry[1])
    ledger.write_text(json.dumps(dates))
    for mode in ("preview", "deploy"):
        subprocess.run(
            [sys.executable, "-B", "build.py", mode],
            cwd=folder / "src",
            env=dict(os.environ, BUILD_AT=CLOCK),
            check=True,
            stdout=subprocess.DEVNULL,
        )
    return {name: hashes(folder / name) for name in ("site", "preview")}


def expected_refresh(expected):
    """Apply exact page and asset hashes for the content refresh, including timed variants."""
    changes = json.loads((ROOT / "tests/refresh-hashes.json").read_text())
    for path, variants in changes.items():
        folder, name = path.split("/", 1)
        digest = variants if isinstance(variants, str) else variants.get(CLOCK)
        if digest:
            expected[folder][name] = digest
    return expected


if __name__ == "__main__":
    folder = ROOT / ".baseline"
    if sys.argv[1:] == ["original"]:
        file = folder / "src/build.py"
        file.write_text(
            file.read_text().replace(
                "datetime.now(IST)", f'datetime.fromisoformat("{CLOCK}").replace(tzinfo=IST)'
            )
        )
    else:
        folder = ROOT / ".candidate"
        if (folder / "src").exists():
            shutil.rmtree(folder / "src")
        copy_reference_inputs(folder / "src")
    result = build(folder)
    expected = json.loads(GOLD.read_text())
    if folder.name == ".candidate":
        expected_refresh(expected)
    changes = [
        f"{m}/{k}"
        for m, d in result.items()
        for k in d.keys() | expected[m].keys()
        if d.get(k) != expected[m].get(k)
    ]
    print(sum(map(len, result.values())), "files checked", len(changes), "differences", changes[:10])
    sys.exit(bool(changes))
