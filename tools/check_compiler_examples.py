"""Execute explicitly marked original compiler teaching fixtures with pinned source evidence."""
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
DOMAIN = ROOT / "books/compiler-theory-and-engineering"
MARKER = re.compile(
    r"^<!-- (python|llvm-ir)-test: ([a-zA-Z0-9][a-zA-Z0-9_-]*) -->[ \t]*\n"
    r"^\x60{3}(python|llvm)[ \t]*\n(.*?)^\x60{3}[ \t]*$",
    re.MULTILINE | re.DOTALL,
)
DECLARED = re.compile(r"^<!-- (?:python|llvm-ir)-test:", re.MULTILINE)


def command(args, cwd, timeout=60):
    return subprocess.run(
        args, cwd=cwd, check=True, timeout=timeout, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        env={**os.environ, "LC_ALL": "C", "PYTHONOPTIMIZE": "0"},
    )


def main():
    fixtures = []
    seen = set()
    for path in sorted(DOMAIN.glob("ch*.md")):
        source = path.read_text(encoding="utf-8")
        found = list(MARKER.finditer(source))
        assert len(found) == len(DECLARED.findall(source)), f"{path}: invalid or orphan marker"
        if "final-assessment" not in path.name:
            assert found, f"{path}: no runnable fixture"
        for kind, name, language, code in (m.groups() for m in found):
            assert (kind, language) in {("python", "python"), ("llvm-ir", "llvm")}, name
            assert name not in seen, f"duplicate fixture {name}"
            seen.add(name)
            fixtures.append((kind, name, language, code, path.relative_to(ROOT).as_posix()))
    assert fixtures
    evidence = {
        "revision": os.environ.get("GITHUB_SHA", "local-unverified"),
        "platform": platform.platform(),
        "python": sys.version,
        "clang": "",
        "runs": [],
    }
    with tempfile.TemporaryDirectory(prefix="math-machine-cte-") as temp:
        base = Path(temp)
        evidence["clang"] = command(["clang", "--version"], base).stdout
        print(evidence["python"], evidence["clang"], flush=True)
        for kind, name, language, code, source in fixtures:
            modes = ("python",) if kind == "python" else ("-O0", "-O2")
            for mode in modes:
                cwd = base / f"{name}-{mode.lstrip('-')}"
                cwd.mkdir()
                if kind == "python":
                    path = cwd / "fixture.py"
                    path.write_text(code, encoding="utf-8")
                    args = [sys.executable, "-B", str(path)]
                else:
                    path = cwd / "fixture.ll"
                    path.write_text(code, encoding="utf-8")
                    args = ["clang", "-x", "ir", "-Werror",
                            "-Wno-override-module", mode, "fixture.ll", "-o", "fixture"]
                try:
                    first = command(args, cwd)
                    ran = first if kind == "python" else command([str(cwd / "fixture")], cwd, timeout=20)
                except subprocess.CalledProcessError as exc:
                    print(f"FAIL {name} {source} {mode}: {exc.cmd}", flush=True)
                    print(exc.stdout or "", flush=True)
                    print(exc.stderr or "", flush=True)
                    raise
                row = {
                    "name": name, "source": source, "kind": kind, "mode": mode,
                    "sha256": hashlib.sha256(code.encode()).hexdigest(),
                    "argv": args,
                    "compile_stdout": first.stdout if kind == "llvm-ir" else "",
                    "compile_stderr": first.stderr if kind == "llvm-ir" else "",
                    "stdout": ran.stdout, "stderr": ran.stderr, "exit_status": ran.returncode,
                }
                evidence["runs"].append(row)
                print(f"PASS {name} {kind} {mode} sha256={row['sha256']}; exit={ran.returncode} stdout={ran.stdout.strip()!r}", flush=True)
    (ROOT / "cte-example-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print(f"CTE: {len(fixtures)} marked fixtures, {len(evidence['runs'])} actual Python/LLVM IR executions.", flush=True)


if __name__ == "__main__":
    main()
