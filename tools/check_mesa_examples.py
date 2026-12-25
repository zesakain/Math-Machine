"""Audit exact public Mesa release sources and execute original CPU/packaged software trace fixtures."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tarfile
import tempfile

ROOT=Path(__file__).resolve().parents[1]
DOMAIN=ROOT/"books/mesa-vulkan-driver-engineering"
MESA_ARCHIVE="https://archive.mesa3d.org/mesa-26.2.4.tar.xz"
MESA_SHA256="bce5f7fbebb934373b86c999a064d52fb5065878dc57f287f95346648ec832e9"
MARKER=re.compile(
    r"^<!-- python-test: ([a-zA-Z0-9][a-zA-Z0-9_-]*) -->[ \t]*\n"
    r"^\x60{3}python[ \t]*\n(.*?)^\x60{3}[ \t]*$",
    re.MULTILINE|re.DOTALL)
DECLARED=re.compile(r"^<!-- python-test:",re.MULTILINE)
ENV={**os.environ,"LC_ALL":"C","PYTHONOPTIMIZE":"0","UBSAN_OPTIONS":"halt_on_error=1"}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git_blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def command(args,cwd,extra=None,timeout=60):
    result=subprocess.run(args,cwd=cwd,check=False,timeout=timeout,text=True,
        stdout=subprocess.PIPE,stderr=subprocess.PIPE,env={**ENV,**(extra or {})})
    if result.returncode:
        print("FAIL",args,result.stdout,result.stderr,flush=True)
        result.check_returncode()
    return {"argv":args,"stdout":result.stdout,"stderr":result.stderr,"exit":result.returncode}

def audit_archive(base):
    manifest=json.loads((DOMAIN/"source-files.json").read_text(encoding="utf-8"))
    assert manifest["commit"]=="96cb43121031992b85767f9c1be8f3f48e22b1d2"
    assert manifest["archive_sha256"]==MESA_SHA256 and manifest["archive_url"]==MESA_ARCHIVE
    files=manifest["files"]
    assert len(files)>=16
    archive=base/"mesa.tar.xz"
    downloaded=command(["curl","--fail","--location","--proto","=https",
        "--silent","--show-error","--retry","2","--max-time","180",
        MESA_ARCHIVE,"--output",str(archive)],base,timeout=210)
    with archive.open("rb") as inp:
        digest=hashlib.file_digest(inp,"sha256").hexdigest()
    assert digest==MESA_SHA256, f"official archive digest mismatch: {digest}"
    verified={}
    prefix="mesa-26.2.4/"
    # Stream archive, never extract paths or execute its files.
    with tarfile.open(archive,"r|xz") as src:
        for member in src:
            name=member.name
            if name.startswith("./"):
                name=name[2:]
            if not name.startswith(prefix):
                continue
            path=name[len(prefix):]
            if path not in files:
                continue
            assert member.isfile(), path
            inp=src.extractfile(member)
            assert inp is not None
            data=inp.read()
            actual=git_blob(data)
            assert actual==files[path], f"{path}: {actual} != {files[path]}"
            verified[path]={"git_blob":actual,"sha256":sha(data),"bytes":len(data)}
    assert set(verified)==set(files), f"Missing archive members: {sorted(set(files)-set(verified))}"
    print(f"Mesa release archive SHA256={digest}; {len(verified)}/{len(files)} selected source blobs match.",flush=True)
    return {"archive_sha256":digest,"url":MESA_ARCHIVE,"download":downloaded,"files":verified}

def fixture_source(text,kind,name,language):
    pattern=rf"^<!-- {re.escape(kind)}-test: {re.escape(name)} -->[ \t]*\n^\x60{{3}}{language}[ \t]*\n(.*?)^\x60{{3}}[ \t]*$"
    matches=re.findall(pattern,text,re.MULTILINE|re.DOTALL)
    assert len(matches)==1
    return matches[0]

def software_trace(base):
    gev=ROOT/"books/graphics-engineering-and-vulkan/ch15-01a-vulkan-compute-capstone.md"
    text=gev.read_text(encoding="utf-8")
    shader=fixture_source(text,"glsl-comp","gev-capstone-storage","glsl")
    host=fixture_source(text,"vulkan-compute","gev-capstone-storage","cpp")
    cwd=base/"mesa-software-trace"
    cwd.mkdir()
    (cwd/"shader.comp").write_text(shader,encoding="utf-8")
    (cwd/"main.cpp").write_text(host,encoding="utf-8")
    built_shader=command(["glslangValidator","-V","--target-env","vulkan1.0","-S","comp",
        "shader.comp","-o","shader.spv"],cwd)
    validated=command(["spirv-val","--target-env","vulkan1.0","shader.spv"],cwd)
    disassembled=command(["spirv-dis","shader.spv"],cwd)
    ir=disassembled["stdout"]
    assert "OpEntryPoint GLCompute" in ir and "LocalSize 64 1 1" in ir
    assert "OpIMul" in ir and "OpIAdd" in ir and "OpStore" in ir
    manifests=sorted(Path("/usr/share/vulkan/icd.d").glob("*lvp*.json"))
    native=[p for p in manifests if platform.machine() in p.name]
    manifest=native[0] if len(native)==1 else manifests[0] if len(manifests)==1 else None
    assert manifest is not None,"Lavapipe manifest unavailable/ambiguous"
    built_host=command(["g++","-std=c++20","-O2","-Wall","-Wextra","-Wpedantic",
        "-Werror","-UNDEBUG","-fsanitize=undefined","-fno-sanitize-recover=undefined",
        "main.cpp","-o","fixture","-lvulkan","-pthread"],cwd)
    extra={"VK_DRIVER_FILES":str(manifest),"MESA_SPIRV_DEBUG":"asm","MESA_SHADER_CACHE_DISABLE":"true"}
    ran=command([str(cwd/"fixture"),str(cwd/"shader.spv")],cwd,extra=extra)
    assert "CPU device:" in ran["stdout"] and "257 storage-buffer results correct" in ran["stdout"]
    assert "validation error count=0; software compute PASS" in ran["stdout"]
    # Runtime trace must be diagnostic from Mesa process, not offline spirv-dis.
    diagnostic=ran["stderr"]+"\n"+ran["stdout"]
    assert "EntryPoint" in diagnostic and ("GLCompute" in diagnostic or "LocalSize" in diagnostic), (
        "Mesa SPIR-V diagnostic was not observed; runtime outcome alone does not satisfy trace gate")
    print(f"Mesa packaged software compute and translator diagnostic PASS; {ran['stdout'].strip()!r}; runtime trace bytes={len(diagnostic.encode())}",flush=True)
    packages=command(["dpkg-query","-W","libvulkan-dev","mesa-vulkan-drivers",
        "vulkan-validationlayers","glslang-tools","spirv-tools"],base)
    return {"source_path":gev.relative_to(ROOT).as_posix(),"host_sha256":sha(host.encode()),
        "shader_sha256":sha(shader.encode()),"spv_sha256":sha((cwd/"shader.spv").read_bytes()),
        "manifest":str(manifest),"manifest_sha256":sha(manifest.read_bytes()),
        "environment":extra,"glslang":built_shader,"spirv_val":validated,
        "offline_spirv_dis":disassembled,"host_build":built_host,
        "runtime":ran,"packages":packages,
        "compiler":command(["g++","--version"],base)}

def main():
    seen=set()
    fixtures=[]
    for chapter in sorted(DOMAIN.glob("ch*.md")):
        text=chapter.read_text(encoding="utf-8")
        found=list(MARKER.finditer(text))
        assert len(found)==len(DECLARED.findall(text)),f"{chapter}: orphan marker"
        if "final-assessment" not in chapter.name:
            assert found,f"{chapter}: missing fixture"
        for name,code in (m.groups() for m in found):
            assert name not in seen,name
            seen.add(name)
            fixtures.append((name,code,chapter.relative_to(ROOT).as_posix()))
    assert fixtures
    evidence={"revision":os.environ.get("GITHUB_SHA","local-unverified"),"python":sys.version,
        "platform":platform.platform(),"cpu":[]}
    with tempfile.TemporaryDirectory(prefix="math-machine-mde-") as tmp:
        base=Path(tmp)
        evidence["source_audit"]=audit_archive(base)
        for name,code,source in fixtures:
            cwd=base/name
            cwd.mkdir()
            (cwd/"fixture.py").write_text(code,encoding="utf-8")
            ran=command([sys.executable,"-B",str(cwd/"fixture.py")],cwd)
            evidence["cpu"].append({"name":name,"source":source,"sha256":sha(code.encode()),"run":ran})
            print(f"PASS {name} CPU model stdout={ran['stdout'].strip()!r}",flush=True)
        evidence["software_trace"]=software_trace(base)
    (ROOT/"mde-example-evidence.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
    print(f"MDE: {len(fixtures)} CPU models, {len(evidence['source_audit']['files'])} verified source files, one actual packaged ICD runtime+translator trace.",flush=True)

if __name__=="__main__":
    main()
