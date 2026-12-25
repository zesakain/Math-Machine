"""Execute marked original CPU, GLSL/SPIR-V and software Vulkan examples."""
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
DOMAIN = ROOT / "books/graphics-engineering-and-vulkan"
TYPES = r"python|cxx20|glsl-comp|glsl-vert|glsl-frag|vulkan-compute"
MARKER = re.compile(
    rf"^<!-- ({TYPES})-test: ([a-zA-Z0-9][a-zA-Z0-9_-]*) -->[ \t]*\n"
    r"^\x60{3}(python|cpp|glsl)[ \t]*\n(.*?)^\x60{3}[ \t]*$",
    re.MULTILINE | re.DOTALL,
)
DECLARED = re.compile(rf"^<!-- (?:{TYPES})-test:", re.MULTILINE)
ENV = {**os.environ, "LC_ALL": "C", "PYTHONOPTIMIZE": "0",
       "UBSAN_OPTIONS": "halt_on_error=1"}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def command(args, cwd, extra=None, timeout=60):
    result = subprocess.run(args, cwd=cwd, check=False, timeout=timeout,
        text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        env={**ENV, **(extra or {})})
    if result.returncode:
        print("FAIL", args, result.stdout, result.stderr, flush=True)
        result.check_returncode()
    return {"argv":args, "stdout":result.stdout, "stderr":result.stderr, "exit":result.returncode}

def software_manifest():
    matches = sorted(Path("/usr/share/vulkan/icd.d").glob("*lvp*.json"))
    native = [p for p in matches if platform.machine() in p.name]
    if len(native)==1:
        return native[0]
    assert len(matches)==1, f"Expected one Lavapipe manifest, found {matches}"
    return matches[0]

def main():
    fixtures = []
    seen = set()
    for p in sorted(DOMAIN.glob("ch*.md")):
        text = p.read_text(encoding="utf-8")
        found = list(MARKER.finditer(text))
        assert len(found)==len(DECLARED.findall(text)), f"{p}: orphan marker"
        if "final-assessment" not in p.name:
            assert found, f"{p}: no marked fixture"
        for kind,name,language,code in (m.groups() for m in found):
            assert (kind,language) in {("python","python"),("cxx20","cpp"),
                ("glsl-comp","glsl"),("glsl-vert","glsl"),("glsl-frag","glsl"),
                ("vulkan-compute","cpp")}, name
            assert (kind,name) not in seen
            seen.add((kind,name))
            fixtures.append((kind,name,code,p.relative_to(ROOT).as_posix()))
    assert fixtures
    evidence={"revision":os.environ.get("GITHUB_SHA","local-unverified"),
        "platform":platform.platform(),"python":sys.version,"tools":{},"runs":[]}
    with tempfile.TemporaryDirectory(prefix="math-machine-gev-") as tmp:
        base=Path(tmp)
        for exe,args in (("g++",["--version"]),("clang++",["--version"]),
                         ("glslangValidator",["--version"]),("spirv-val",["--version"])):
            evidence["tools"][exe]=command([exe,*args],base)
        evidence["tools"]["packages"]=command(["dpkg-query","-W","libvulkan-dev",
            "glslang-tools","spirv-tools","mesa-vulkan-drivers","vulkan-validationlayers"],base)
        manifest=software_manifest()
        evidence["software_icd"]={"path":str(manifest),"sha256":sha(manifest.read_bytes()),
                                 "json":json.loads(manifest.read_text())}
        print(evidence["tools"], evidence["software_icd"], flush=True)
        env={"VK_DRIVER_FILES":str(manifest)}
        shaders={}
        for kind,name,code,source in fixtures:
            if not kind.startswith("glsl-"):
                continue
            stage=kind.split("-")[1]
            cwd=base/f"{kind}-{name}"
            cwd.mkdir()
            src=cwd/f"shader.{stage}"
            dst=cwd/"shader.spv"
            src.write_text(code,encoding="utf-8")
            built=command(["glslangValidator","-V","--target-env","vulkan1.0",
                "-S",stage,str(src),"-o",str(dst)],cwd)
            validated=command(["spirv-val","--target-env","vulkan1.0",str(dst)],cwd)
            shaders[(stage,name)]=dst
            row={"kind":kind,"name":name,"source":source,"source_sha256":sha(code.encode()),
                 "spv_sha256":sha(dst.read_bytes()),"compile":built,"validation":validated}
            evidence["runs"].append(row)
            print(f"PASS {kind} {name} shader+SPIR-V validation sha256={row['spv_sha256']}",flush=True)
        for kind,name,code,source in fixtures:
            if kind.startswith("glsl-"):
                continue
            if kind=="python":
                cwd=base/f"{kind}-{name}"
                cwd.mkdir()
                src=cwd/"fixture.py"
                src.write_text(code,encoding="utf-8")
                result=command([sys.executable,"-B",str(src)],cwd)
                evidence["runs"].append({"kind":kind,"name":name,"source":source,
                    "source_sha256":sha(code.encode()),"run":result})
                print(f"PASS {kind} {name} stdout={result['stdout'].strip()!r}",flush=True)
                continue
            for compiler in ("g++","clang++"):
                modes=("-O2",) if kind=="vulkan-compute" else ("-O0","-O2")
                for opt in modes:
                    cwd=base/f"{kind}-{name}-{compiler}-{opt[1:]}"
                    cwd.mkdir()
                    (cwd/"main.cpp").write_text(code,encoding="utf-8")
                    args=[compiler,"-std=c++20",opt,"-Wall","-Wextra","-Wpedantic",
                          "-Werror","-UNDEBUG","-g","main.cpp","-o","fixture","-pthread"]
                    if opt=="-O2":
                        args.extend(["-fsanitize=undefined","-fno-sanitize-recover=undefined"])
                    if kind=="vulkan-compute":
                        assert ("comp",name) in shaders, f"{name}: missing shader"
                        args.append("-lvulkan")
                    built=command(args,cwd)
                    run_args=[str(cwd/"fixture")]
                    if kind=="vulkan-compute":
                        run_args.append(str(shaders["comp",name]))
                    result=command(run_args,cwd,env if kind=="vulkan-compute" else None)
                    if kind=="vulkan-compute":
                        assert "software compute PASS" in result["stdout"]
                        assert "CPU device:" in result["stdout"]
                        assert "validation error count=0" in result["stdout"]
                    evidence["runs"].append({"kind":kind,"name":name,"source":source,
                        "source_sha256":sha(code.encode()),"compiler":compiler,
                        "mode":opt,"compile":built,"run":result})
                    print(f"PASS {name} {kind} {compiler} {opt} stdout={result['stdout'].strip()!r}",flush=True)
    (ROOT/"gev-example-evidence.json").write_text(json.dumps(evidence,indent=2)+"\n")
    print(f"GEV: {len(fixtures)} marked fixtures, {len(evidence['runs'])} actual execution/compile-validation records.",flush=True)

if __name__=="__main__":
    main()
