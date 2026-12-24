"""Smoke-test the generated output, not only the MkDocs configuration."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
site = root / "site"
domains = ("basic-math", "precalculus", "calculus-1", "linear-algebra", "calculus-2")
assert (site / "index.html").is_file(), "Missing home page"
for slug in domains:
    domain = site / slug / "index.html"
    assert domain.is_file(), f"Missing domain {slug}"
chapter_pages = []
for slug in domains:
    for chapter in sorted((root / "books" / slug).glob("ch*.md")):
        page = site / slug / chapter.stem / "index.html"
        assert page.is_file(), f"Missing {page}"
        html = page.read_text(encoding="utf-8")
        source = chapter.read_text(encoding="utf-8")
        if chr(96)*3 + "math" in source:
            assert 'class="arithmatex"' in html, f"Math markup missing in {page}"
            assert "language-math" not in html, f"Unconverted math fence in {page}"
        chapter_pages.append(page)
coverage = site / "basic-math/coverage/index.html"
assert coverage.is_file(), "Missing source coverage audit"
coverage_html = coverage.read_text(encoding="utf-8")
assert "243/243" in coverage_html, "Missing coverage result"
assert "R1 I.5" in coverage_html, "Missing body-only Interlude section"
geo = root / "books/basic-math/geometry"
assert (site / "basic-math/geometry/index.html").is_file(), "Missing geometry subdomain"
for chapter in sorted(geo.glob("ch*.md")):
    page = site / "basic-math/geometry" / chapter.stem / "index.html"
    assert page.is_file(), f"Missing {page}"
    html = page.read_text(encoding="utf-8")
    if chr(96)*3 + "math" in chapter.read_text(encoding="utf-8"):
        assert 'class="arithmatex"' in html, f"Math markup missing in {page}"
        assert "language-math" not in html, f"Unconverted math fence in {page}"
    chapter_pages.append(page)
for asset in (geo / "assets").glob("*.svg"):
    assert (site / "basic-math/geometry/assets" / asset.name).is_file(), f"Missing diagram {asset.name}"
assert len(chapter_pages) >= 4, "Expected existing arithmetic/algebra and geometry chapters"
assert (site / "references" / "index.html").is_file(), "Missing references"
assert (site / "book" / "index.html").is_file(), "Missing monolithic reading page"
assert (site / "assets" / "mathjax.js").is_file(), "Missing MathJax configuration"
print(f"Verified all {len(domains)} domains, {len(chapter_pages)} chapters, references and book.")
