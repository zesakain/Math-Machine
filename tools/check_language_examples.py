"""Execute explicitly marked original programming language fixtures."""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "books/programming-language-design"
MARKER = re.compile(
    r"^<!-- python-test: ([a-zA-Z0-9][a-zA-Z0-9_-]*) -->[ \t]*\n"
    r"^\x60{3}python[ \t]*\n(.*?)^\x60{3}[ \t]*$",
    re.MULTILINE | re.DOTALL,
)
DECLARED = re.compile(r"^<!-- python-test:", re.MULTILINE)


def main():
    fixtures = []
    seen = set()
    for path in sorted(DOMAIN.glob("ch*.md")):
        source = path.read_text(encoding="utf-8")
        found = list(MARKER.finditer(source))
        assert len(found) == len(DECLARED.findall(source)), f"{path}: orphan marker"
        if "final-assessment" not in path.name:
            assert found, f"{path}: no runnable fixture"
        for name, code in (m.groups() for m in found):
            assert name not in seen, f"duplicate fixture {name}"
            seen.add(name)
            fixtures.append((name, code, path.relative_to(ROOT).as_posix()))
    assert fixtures
    evidence = {
        "revision": os.environ.get("GITHUB_SHA", "local-unverified"),
        "platform": platform.platform(),
        "python": sys.version,
        "runs": [],
    }
    print(evidence["python"], flush=True)
    with tempfile.TemporaryDirectory(prefix="math-machine-pld-") as temp:
        for name, code, source in fixtures:
            cwd = Path(temp) / name
            cwd.mkdir()
            path = cwd / "fixture.py"
            path.write_text(code, encoding="utf-8")
            args = [sys.executable, "-B", str(path)]
            ran = subprocess.run(args, cwd=cwd, timeout=60, text=True,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                env={**os.environ, "LC_ALL": "C", "PYTHONOPTIMIZE": "0"})
            if ran.returncode:
                print(f"FAIL {name} {source}", ran.stdout, ran.stderr, flush=True)
                ran.check_returncode()
            row = {"name": name, "source": source, "sha256": hashlib.sha256(code.encode()).hexdigest(),
                   "argv": args, "stdout": ran.stdout, "stderr": ran.stderr,
                   "exit_status": ran.returncode}
            evidence["runs"].append(row)
            print(f"PASS {name} sha256={row['sha256']}; exit={ran.returncode} stdout={ran.stdout.strip()!r}", flush=True)
    (ROOT / "pld-example-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print(f"PLD: {len(fixtures)} marked fixtures, {len(evidence['runs'])} actual Python executions.", flush=True)

if __name__ == "__main__":
    main()
