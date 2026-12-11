"""Verify the distributed payload and run both finite example suites."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = root / "SHA256SUMS"
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in expected:
            raise SystemExit("Duplicate manifest entry: " + name)
        expected[name] = digest
    present = {p.relative_to(root).as_posix() for p in root.rglob("*")
               if p.is_file() and p != manifest
               and not {".git", ".lake", "__pycache__"}.intersection(p.relative_to(root).parts)}
    if set(expected) != present:
        raise SystemExit("Manifest coverage differs: " + str(sorted(set(expected) ^ present)))
    for name, digest in expected.items():
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
            raise SystemExit("Hash mismatch: " + name)
    for source, data in [("finite_checks", "finite_expected"), ("release_checks", "release_expected")]:
        output = subprocess.check_output([sys.executable, "-B", str(root/"experiments"/(source+".py"))])
        baseline = json.loads((root/"verification"/(data+".json")).read_text())
        if json.loads(output) != baseline:
            raise SystemExit("Numerical mismatch: " + source)
    print(f"PASS: {len(expected)} payload hashes and two finite suites")


if __name__ == "__main__":
    main()
