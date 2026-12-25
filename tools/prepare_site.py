"""Assemble the monolithic book and prepare the active-domain MkDocs site."""
from __future__ import annotations

import argparse
import json
import posixpath
import re
import shutil
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".site-docs"
REPO = "https://github.com/zesakain/Math-Machine/blob/main/"
DOMAINS = (
    ("basic-math", "Basic Math"),
    ("precalculus", "Precalculus"),
    ("calculus-1", "Calculus I"),
    ("linear-algebra", "Linear Algebra"),
    ("calculus-2", "Calculus II"),
    ("principles-of-computation", "Principles of Computation"),
    ("representation-and-discrete-math", "Representation of Information & Discrete Mathematics"),
    ("from-transistor-to-computer-architecture", "From Transistor to Computer Architecture"),
    ("c-basic-to-systems-programming", "C Basic to Systems Programming"),
    ("compiler-theory-and-engineering", "Compiler Theory & Engineering"),
    ("programming-language-design", "Programming Language Design"),
    ("cpp-basic-to-wizard", "C++ Basic to Wizard"),
    ("graphics-engineering-and-vulkan", "Graphics Engineering & Vulkan"),
    ("mesa-vulkan-driver-engineering", "Mesa / Vulkan Driver Engineering"),
)
SLOTS = {
    "ch00-02-arithmetic.md": "Bab 0.2 — Perkalian, pembagian, faktor dan bilangan prima",
    "ch00-03-rational.md": "Bab 0.3 — Pecahan, desimal, persen dan bilangan real",
    "ch01-03-equations.md": "Bab 1.3 — Persamaan linear, model dan evaluasi akhir",
}
LINK = re.compile(r"(\]\()([^)\s]+)(\))")
MATH = re.compile(r"^" + chr(96)*3 + r"math[ \t]*\n(.*?)^" + chr(96)*3 + r"[ \t]*$", re.M | re.S)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def chapters(slug: str) -> dict[str, str]:
    folder = ROOT / "books" / slug
    return {p.name: f"books/{slug}/{p.name}" for p in sorted(folder.glob("ch*.md"))}


def is_bridge_chapter(name: str) -> bool:
    match = re.match(r'^ch(\d+)', name)
    return match is not None and int(match[1]) >= 11


def geometry_chapters() -> dict[str, str]:
    folder = ROOT / "books" / "basic-math" / "geometry"
    return {p.name: f"books/basic-math/geometry/{p.name}" for p in sorted(folder.glob("ch*.md"))}


def rewrite_links(text: str, source: str, targets: dict[str, str] | None = None) -> str:
    """Rebase relative links from a source file to monolith or generated site."""
    def replace(match: re.Match[str]) -> str:
        raw = match[2]
        if raw.startswith(("#", "//", "mailto:")) or urlsplit(raw).scheme:
            return match[0]
        name, marker, fragment = raw.partition("#")
        # The authored home page uses generated-site-relative links. Preserve
        # them instead of constructing nonexistent repository web/ paths.
        if targets is not None and source == "web/index.md" and name in targets.values():
            return match[0]
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), name))
        if targets is None:
            destination = resolved
        else:
            mapped = targets.get(resolved)
            destination = (posixpath.relpath(mapped, posixpath.dirname(targets[source]) or ".")
                           if mapped is not None else REPO + resolved)
        return match[1] + destination + (marker + fragment if marker else "") + match[3]
    # Do not interpret multiplication such as [(a+b)](c+d) as a link.
    # Protect all fenced blocks, inline code and supported inline math.
    protected = re.compile(
        r"^\x60{3}[^\n]*\n.*?^\x60{3}[ \t]*$"
        r"|\x60[^\x60\n]*\x60"
        r"|(?<!\\)\$(?!\$)[^$\n]+?(?<!\\)\$"
        r"|\\\([^\n]*?\\\)"
        r"|(?m:^\$\$[ \t]*\n.*?^\$\$[ \t]*$)",
        re.M | re.S,
    )
    result = []
    last = 0
    for match in protected.finditer(text):
        result.append(LINK.sub(replace, text[last:match.start()]))
        result.append(match[0])
        last = match.end()
    result.append(LINK.sub(replace, text[last:]))
    return "".join(result)


def normalize_headings(text: str, slug: str, name: str, depth: int = 2) -> str:
    """Domain H2, chapter H3, lower headings retain their relative hierarchy."""
    result = []
    in_fence = False
    for i, line in enumerate(text.split("\n")):
        if line.startswith(chr(96)*3):
            in_fence = not in_fence
        elif not in_fence:
            heading = re.match(r"^(#{1,6})( .*)$", line)
            if heading:
                # Chapter 1.1 from the original Page used H1 for its subsections.
                extra = 1 if slug == "basic-math" and name == "ch01-01-language.md" and i != 0 else 0
                line = "#" * min(6, len(heading[1]) + depth + extra) + heading[2]
        result.append(line)
    return "\n".join(result)


def make_book() -> str:
    parts = [
        "# Math-Machine — Naskah matematika dan komputasi monolitik",
        "*Empat belas domain matematika dan komputasi memiliki naskah sesuai peta cakupan. Kelengkapan naskah bukan klaim penguasaan pembaca, source build penuh atau conformance hardware.*",
        "[Kurikulum](CURRICULUM.md) · [Register referensi](REFERENCES.md)",
        "Urutan: Basic Math → Precalculus → Calculus I → Linear Algebra → Calculus II → Principles of Computation → Representation of Information & Discrete Mathematics → From Transistor to Computer Architecture → C Basic to Systems Programming → Compiler Theory & Engineering → Programming Language Design → C++ Basic to Wizard → Graphics Engineering & Vulkan → Mesa / Vulkan Driver Engineering. "
        "Bagian yang belum ditulis diberi status yang eksplisit."
    ]
    for slug, label in DOMAINS:
        parts += [f"## {label}", f"[Peta domain](books/{slug}/README.md)"]
        entries = chapters(slug)
        if slug == "basic-math":
            names = sorted(set(entries) | set(SLOTS))
        else:
            names = sorted(entries)
        bridge_names = []
        if slug == 'basic-math':
            bridge_names = [name for name in names if is_bridge_chapter(name)]
            names = [name for name in names if name not in bridge_names]
        if not names:
            parts.append("*Bab lengkap belum tersedia; lihat peta domain.*")
        for name in names:
            if name not in entries:
                parts.append(f"### {SLOTS[name]}\n\n*Belum ditulis.*")
                continue
            path = entries[name]
            parts.append(normalize_headings(rewrite_links(read(path), path), slug, name).strip())
        if slug == "basic-math":
            parts += ["### High School Geometry",
                      "[Peta geometri sekolah](books/basic-math/geometry/README.md)"]
            for name, path in geometry_chapters().items():
                parts.append(normalize_headings(rewrite_links(read(path), path), slug, name, depth=3).strip())
            if bridge_names:
                parts.append('### Fondasi jembatan')
                for name in bridge_names:
                    path = entries[name]
                    parts.append(normalize_headings(rewrite_links(read(path), path), slug, name, depth=3).strip())
    parts += ["## Referensi", "Kredit per bagian terdapat dalam naskah. "
              "Lihat [register referensi lengkap](REFERENCES.md)."]
    return "\n\n".join(parts) + "\n"


def title(text: str) -> str:
    first = text.splitlines()[0]
    if not first.startswith("# "):
        raise ValueError("Each chapter must begin with an H1")
    return first[2:]


def make_book_index() -> str:
    """Lightweight reading entry point; never render the whole book in one DOM."""
    parts = [
        "# Naskah utuh — daftar isi",
        "Seluruh naskah tetap disusun menjadi satu file Markdown. Pilih bab di bawah untuk membaca dengan MathJax per halaman; browser tidak perlu merender seluruh buku sekaligus.",
        "**[Unduh naskah utuh (.zip)](downloads/math-machine.zip)** · [Lihat sumber BOOK.md](https://github.com/zesakain/Math-Machine/blob/main/BOOK.md)",
        "Arsip ZIP berisi BOOK.md, referensi, kurikulum, naskah kanonik, audit cakupan, dan diagram. Isi BOOK.md sama persis dengan monolit di repositori. Untuk membaca rumus secara offline gunakan Markdown viewer yang mendukung TeX/fenced math atau bangun situs dari repo.",
    ]
    for slug, label in DOMAINS:
        entries = chapters(slug)
        geo = geometry_chapters() if slug == "basic-math" else {}
        parts.extend([f"## {label}", f"[Peta pembelajaran](books/{slug}/README.md) · {len(entries) + len(geo)} halaman naskah."])
        ordinary = [key for key in entries if slug != "basic-math" or not is_bridge_chapter(key)]
        if ordinary:
            parts.append("\n".join(f"- [{title(read(entries[key]))}]({entries[key]})" for key in ordinary))
        if geo:
            parts.extend(["### High School Geometry", "[Peta geometri](books/basic-math/geometry/README.md)",
                          "\n".join(f"- [{title(read(path))}]({path})" for path in geo.values())])
        if slug == "basic-math":
            bridge = [key for key in entries if is_bridge_chapter(key)]
            if bridge:
                parts.extend(["### Fondasi jembatan", "\n".join(f"- [{title(read(entries[key]))}]({entries[key]})" for key in bridge)])
    parts.extend(["## Referensi", "[Register referensi](REFERENCES.md) · [Kurikulum](CURRICULUM.md)"])
    return "\n\n".join(parts) + "\n"


def write_offline_archive(book: str) -> None:
    """Distribute the exact monolith and its relative links without making another HTML page."""
    dest = DOCS / "downloads" / "math-machine.zip"
    dest.parent.mkdir(parents=True, exist_ok=True)
    paths = [ROOT / "CURRICULUM.md", ROOT / "REFERENCES.md", ROOT / "tools/check_c_examples.py", ROOT / "tools/check_compiler_examples.py", ROOT / "tools/check_language_examples.py", ROOT / "tools/check_cpp_examples.py", ROOT / "tools/check_graphics_examples.py", ROOT / "tools/check_mesa_examples.py"]
    for slug, _ in DOMAINS:
        paths.extend(p for p in (ROOT / "books" / slug).rglob("*")
                     if p.is_file() and p.suffix in {".md", ".svg", ".json"})
    with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        def add(name: str, data: bytes) -> None:
            # Fixed timestamp and mode keep the archive deterministic.
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
        add("BOOK.md", book.encode("utf-8"))
        for path in sorted(paths):
            add(path.relative_to(ROOT).as_posix(), path.read_bytes())


def prepare_site(book: str) -> None:
    if DOCS.exists():
        shutil.rmtree(DOCS)  # Fixed, generated path only.
    DOCS.mkdir()
    targets = {
        "web/index.md": "index.md",
        "CURRICULUM.md": "curriculum.md",
        "REFERENCES.md": "references.md",
        "BOOK.md": "book.md",
        "downloads/math-machine.zip": "downloads/math-machine.zip",
        "README.md": "index.md",
    }
    nav = [{"Beranda": "index.md"}]
    for slug, label in DOMAINS:
        index = f"books/{slug}/README.md"
        targets[index] = f"{slug}/index.md"
        items = [{"Peta pembelajaran": targets[index]}]
        bridge_items = []
        for path in chapters(slug).values():
            target = f"{slug}/{Path(path).name}"
            targets[path] = target
            item = {title(read(path)): target}
            if slug == 'basic-math' and is_bridge_chapter(Path(path).name):
                bridge_items.append(item)
            else:
                items.append(item)
        for asset in sorted((ROOT / "books" / slug / "assets").glob("*.svg")):
            targets[f"books/{slug}/assets/{asset.name}"] = f"{slug}/assets/{asset.name}"
        if slug == "precalculus":
            coverage = "books/precalculus/COVERAGE.md"
            targets[coverage] = "precalculus/coverage.md"
            items.insert(1, {"Audit unit Precalculus": targets[coverage]})
        if slug == "calculus-1":
            coverage = "books/calculus-1/COVERAGE.md"
            targets[coverage] = "calculus-1/coverage.md"
            items.insert(1, {"Audit unit Calculus I": targets[coverage]})
        if slug == "linear-algebra":
            coverage = "books/linear-algebra/COVERAGE.md"
            targets[coverage] = "linear-algebra/coverage.md"
            items.insert(1, {"Audit unit Linear Algebra": targets[coverage]})
        if slug == "calculus-2":
            coverage = "books/calculus-2/COVERAGE.md"
            targets[coverage] = "calculus-2/coverage.md"
            items.insert(1, {"Audit unit Calculus II": targets[coverage]})
        if slug == "principles-of-computation":
            coverage = "books/principles-of-computation/COVERAGE.md"
            targets[coverage] = "principles-of-computation/coverage.md"
            items.insert(1, {"Audit unit Principles of Computation": targets[coverage]})
        if slug not in {"basic-math", "precalculus", "calculus-1", "linear-algebra", "calculus-2", "principles-of-computation"}:
            coverage = f"books/{slug}/COVERAGE.md"
            targets[coverage] = f"{slug}/coverage.md"
            items.insert(1, {f"Audit unit {label}": targets[coverage]})
        if slug == "basic-math":
            coverage = "books/basic-math/COVERAGE.md"
            targets[coverage] = "basic-math/coverage.md"
            items.insert(1, {"Audit cakupan 1:1": targets[coverage]})
            geo = "books/basic-math/geometry"
            geo_index = f"{geo}/README.md"
            targets[geo_index] = "basic-math/geometry/index.md"
            geo_items = [{"Peta geometri": targets[geo_index]}]
            for path in geometry_chapters().values():
                target = f"basic-math/geometry/{Path(path).name}"
                targets[path] = target
                geo_items.append({title(read(path)): target})
            for asset in sorted((ROOT / geo / "assets").glob("*.svg")):
                targets[f"{geo}/assets/{asset.name}"] = f"basic-math/geometry/assets/{asset.name}"
            items.append({"High School Geometry": geo_items})
            if bridge_items:
                items.append({'Fondasi jembatan': bridge_items})
        nav.append({label: items})
    nav.extend([{"Kurikulum": "curriculum.md"}, {"Referensi": "references.md"},
                {"Naskah utuh – daftar isi": "book.md"}])
    for source, target in targets.items():
        if source in {"README.md", "downloads/math-machine.zip"}:
            continue
        if source.endswith(".svg"):
            destination = DOCS / target
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / source, destination)
            continue
        content = make_book_index() if source == "BOOK.md" else read(source)
        content = rewrite_links(content, source, targets)
        # GitHub-native math fences become MathJax display equations via Arithmatex.
        content = MATH.sub(lambda m: "\n\n$$\n" + m[1].strip() + "\n$$\n\n", content)
        write(DOCS / target, content)
    write_offline_archive(book)
    shutil.copytree(ROOT / "web" / "assets", DOCS / "assets")
    write(ROOT / "mkdocs.generated.yml",
          json.dumps({"INHERIT": "mkdocs.yml", "nav": nav}, ensure_ascii=False, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write-book", action="store_true")
    mode.add_argument("--check-book", action="store_true")
    args = parser.parse_args()
    book = make_book()
    if args.write_book:
        write(ROOT / "BOOK.md", book)
    elif read("BOOK.md") != book:
        raise SystemExit("BOOK.md is out of sync; run python tools/prepare_site.py --write-book")
    prepare_site(book)
    print(f"Prepared {len(DOMAINS)} domains and monolithic book.")


if __name__ == "__main__":
    main()
