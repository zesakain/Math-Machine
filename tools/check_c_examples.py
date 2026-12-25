"""Compile and execute explicit, original teaching fixtures, never arbitrary prose snippets."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "books/c-basic-to-systems-programming"
MARKER = re.compile(
    r"^<!-- (c17|posix|c23)-test: ([a-zA-Z0-9][a-zA-Z0-9_-]*) -->[ \t]*\n"
    r"^\x60{3}c[ \t]*\n(.*?)^\x60{3}[ \t]*$",
    re.MULTILINE | re.DOTALL,
)
DECLARED = re.compile(r"^<!-- (?:c17|posix|c23)-test:", re.MULTILINE)


def command(args, cwd, timeout=40):
    return subprocess.run(
        args, cwd=cwd, timeout=timeout, check=True, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        env={**os.environ, "LC_ALL": "C", "UBSAN_OPTIONS": "halt_on_error=1"},
    )


def main():
    fixtures = []
    seen = set()
    for p in sorted(DOMAIN.glob("ch*.md")):
        source = p.read_text(encoding="utf-8")
        matches = list(MARKER.finditer(source))
        assert len(matches) == len(DECLARED.findall(source)), f"{p}: orphan marker or malformed code fence"
        # Every canonical C domain installment except final evaluation has at least
        # one explicitly tested program; ordinary fragments are not executable tasks.
        if "final-assessment" not in p.name:
            assert matches, f"{p}: missing executable example"
        for kind, name, code in (m.groups() for m in matches):
            assert name not in seen, f"Duplicate fixture: {name}"
            assert "int main(" in code or "int main (" in code, f"{name}: complete main required"
            seen.add(name)
            fixtures.append((kind, name, code, p.relative_to(ROOT).as_posix()))
    assert fixtures, "No marked C fixtures"
    report = {"revision": os.environ.get("GITHUB_SHA", "local-unverified"), "machine": platform.platform(), "compilers": {}, "runs": []}
    with tempfile.TemporaryDirectory(prefix="math-machine-csp-") as temp:
        base = Path(temp)
        for cc in ("gcc", "clang"):
            version = command([cc, "--version"], base).stdout
            report["compilers"][cc] = version
            print(version, flush=True)
            for kind, name, code, source in fixtures:
                for opt, sanitized in (("-O0", False), ("-O2", True)):
                    cwd = base / f"{cc}-{name}-{opt[1:]}"
                    cwd.mkdir()
                    src = cwd / "main.c"
                    exe = cwd / "fixture"
                    src.write_text(code, encoding="utf-8")
                    std = "-std=c23" if kind == "c23" else "-std=c17"
                    args = [cc, std, opt, "-g", "-Wall", "-Wextra", "-Wpedantic", "-Werror", "-UNDEBUG"]
                    if kind == "posix" and not re.search(r"^\s*#\s*define\s+_POSIX_C_SOURCE\b", code, re.MULTILINE):
                        args.append("-D_POSIX_C_SOURCE=200809L")
                    if sanitized:
                        args.extend(["-fsanitize=undefined", "-fno-sanitize-recover=undefined"])
                    args.extend(["main.c", "-o", "fixture", "-pthread", "-lm"])
                    try:
                        built = command(args, cwd)
                        ran = command([str(exe)], cwd, timeout=20)
                    except subprocess.CalledProcessError as exc:
                        print(f"FAIL {name} ({source}) {cc} {opt} {kind}: {exc.cmd}", flush=True)
                        print(exc.stdout or "", flush=True)
                        print(exc.stderr or "", flush=True)
                        raise
                    row = {
                        "fixture": name, "source": source, "kind": kind,
                        "code_sha256": hashlib.sha256(code.encode()).hexdigest(),
                        "compiler": cc, "argv": args,
                        "stdout": ran.stdout, "stderr": ran.stderr,
                        "compile_stdout": built.stdout, "compile_stderr": built.stderr,
                        "exit_status": ran.returncode, "ubsan": sanitized,
                    }
                    report["runs"].append(row)
                    print(f"PASS {cc} {opt} {kind} {name} sha256={row['code_sha256']}; exit={ran.returncode} stdout={ran.stdout.strip()!r}", flush=True)
    out = ROOT / "csp-example-evidence.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"CSP: {len(fixtures)} distinct marked fixtures, {len(report['runs'])} real compile-and-run passes (GCC/Clang, O0 and O2+UBSan).", flush=True)


if __name__ == "__main__":
    main()
