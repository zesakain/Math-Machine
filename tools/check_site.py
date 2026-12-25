"""Smoke-test the generated output, not only the MkDocs configuration."""
from pathlib import Path
import json
import re
import zipfile
from html.parser import HTMLParser

root = Path(__file__).resolve().parents[1]
site = root / "site"
from prepare_site import DOMAINS
domains = tuple(slug for slug, _ in DOMAINS)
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
bridge = [p for p in sorted((root / 'books/basic-math').glob('ch*.md'))
          if int(re.match(r'^ch(\d+)', p.name)[1]) >= 11]
if bridge:
    book = (root / 'BOOK.md').read_text(encoding='utf-8')
    geometry_marker = book.index('### High School Geometry')
    bridge_marker = book.index('### Fondasi jembatan')
    assert geometry_marker < bridge_marker, 'Geometry must precede bridge in BOOK'
    for chapter in geo.glob('ch*.md'):
        heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
        assert geometry_marker < book.index('#### '+heading) < bridge_marker
    for chapter in bridge:
        heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
        assert bridge_marker < book.index('#### '+heading)
    nav = json.loads((root / 'mkdocs.generated.yml').read_text(encoding='utf-8'))['nav']
    basic = next(item['Basic Math'] for item in nav if 'Basic Math' in item)
    assert next(i for i, item in enumerate(basic) if 'High School Geometry' in item) < next(i for i, item in enumerate(basic) if 'Fondasi jembatan' in item)
    bridge_nav = next(item['Fondasi jembatan'] for item in basic if 'Fondasi jembatan' in item)
    assert len(bridge_nav) == len(bridge)
for asset in (root / 'books/basic-math/assets').glob('*.svg'):
    assert (site / 'basic-math/assets' / asset.name).is_file(), f'Missing bridge diagram {asset.name}'
assert len(chapter_pages) >= 4, "Expected existing arithmetic/algebra and geometry chapters"
assert (site / "references" / "index.html").is_file(), "Missing references"
assert (site / "book" / "index.html").is_file(), "Missing monolithic reading page"
assert (site / "assets" / "mathjax.js").is_file(), "Missing MathJax configuration"
print(f"Verified all {len(domains)} domains, {len(chapter_pages)} chapters, references and book.")

# Link rebasing must never reinterpret arithmetic grouping as a URL.
from prepare_site import rewrite_links
source = 'books/basic-math/ch02-01b-laws.md'
inline = '$[(2a+1)(b-3)](c+6)$'
round_math = r'\([(x+y)](z)\)'
fence = chr(96)*3
display = fence + 'math\n' + r'\begin{bmatrix}1&2\\3&4\end{bmatrix}[(x)](y)' + '\n' + fence
code = fence + 'text\n[example](file.md)\n' + fence
inline_code = chr(96) + '[x](y)' + chr(96)
for item in (inline, round_math, display, code, inline_code):
    assert rewrite_links(item, source) == item, f'Protected math/code changed: {item}'
assert rewrite_links('[real link](README.md)', source) == '[real link](books/basic-math/README.md)'
assert rewrite_links(inline + '\n\n[real link](README.md)', source) == inline + '\n\n[real link](books/basic-math/README.md)'

dollar_display = '$$\n' + r'[(x+1)](x-1)' + '\n$$'
assert rewrite_links(dollar_display, source) == dollar_display

# Homepage cards and text links must point to generated site pages.
home = (site / 'index.html').read_text(encoding='utf-8')
for href in ('basic-math/', 'basic-math/geometry/', 'basic-math/coverage/', 'precalculus/', 'calculus-1/', 'linear-algebra/', 'calculus-2/', 'curriculum/', 'references/', 'book/'):
    assert f'href="{href}"' in home, f'Homepage link missing: {href}'
assert 'github.com/zesakain/Math-Machine/blob/main/web/' not in home, 'Homepage link incorrectly rebased to repository web path'

# Split exercise sections must preserve authored numbering, e.g. 111–126.
determinants = (site / 'basic-math' / 'ch14-02-matrices-determinants' / 'index.html').read_text(encoding='utf-8')
assert determinants.count('<ol start="111">') == 2, 'Question and solution lists must both start at 111'

# Precalculus must follow the complete Basic Math bridge, and assets must deploy.
precalc = list((root / 'books/precalculus').glob('ch*.md'))
if precalc:
    book = (root / 'BOOK.md').read_text(encoding='utf-8')
    assert book.index('### Fondasi jembatan') < book.index('## Precalculus')
    for chapter in precalc:
        heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
        assert book.index('## Precalculus') < book.index('### '+heading) < book.index('## Calculus I')
    for asset in (root / 'books/precalculus/assets').glob('*.svg'):
        assert (site / 'precalculus/assets' / asset.name).is_file(), f'Missing Precalculus diagram {asset.name}'

if precalc:
    pc_coverage = site / "precalculus/coverage/index.html"
    assert pc_coverage.is_file(), "Missing Precalculus coverage map"
    units = json.loads((root / "books/precalculus/coverage-units.json").read_text(encoding="utf-8"))["units"]
    evidence = json.loads((root / "books/precalculus/coverage-evidence.json").read_text(encoding="utf-8"))
    pc_html = pc_coverage.read_text(encoding="utf-8")
    assert f"{len(evidence)}/{len(units)}" in pc_html
    assert "PC11.14" in pc_html


# Calculus I begins only after the completed Precalculus manuscript.
calc1 = list((root / 'books/calculus-1').glob('ch*.md'))
if calc1:
    book = (root / 'BOOK.md').read_text(encoding='utf-8')
    for chapter in calc1:
        heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
        assert book.index('## Calculus I') < book.index('### '+heading) < book.index('## Linear Algebra')
    ci_coverage = site / 'calculus-1/coverage/index.html'
    assert ci_coverage.is_file(), 'Missing Calculus I coverage map'
    ci_units = json.loads((root / 'books/calculus-1/coverage-units.json').read_text(encoding='utf-8'))['units']
    ci_evidence = json.loads((root / 'books/calculus-1/coverage-evidence.json').read_text(encoding='utf-8'))
    ci_html = ci_coverage.read_text(encoding='utf-8')
    assert f'{len(ci_evidence)}/{len(ci_units)}' in ci_html
    assert 'CI11.11' in ci_html

la = list((root / 'books/linear-algebra').glob('ch*.md'))
book = (root / 'BOOK.md').read_text(encoding='utf-8')
for chapter in la:
    heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
    assert book.index('## Linear Algebra') < book.index('### '+heading) < book.index('## Calculus II')
la_coverage = site / 'linear-algebra/coverage/index.html'
assert la_coverage.is_file(), 'Missing Linear Algebra coverage map'
la_units = json.loads((root / 'books/linear-algebra/coverage-units.json').read_text(encoding='utf-8'))['units']
la_evidence = json.loads((root / 'books/linear-algebra/coverage-evidence.json').read_text(encoding='utf-8'))
la_html = la_coverage.read_text(encoding='utf-8')
assert f'{len(la_evidence)}/{len(la_units)}' in la_html
assert 'LA13.04' in la_html

calc2 = list((root / 'books/calculus-2').glob('ch*.md'))
for chapter in calc2:
    heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
    assert book.index('## Calculus II') < book.index('### '+heading)
cii_coverage = site / 'calculus-2/coverage/index.html'
assert cii_coverage.is_file(), 'Missing Calculus II coverage map'
cii_units = json.loads((root / 'books/calculus-2/coverage-units.json').read_text(encoding='utf-8'))['units']
cii_evidence = json.loads((root / 'books/calculus-2/coverage-evidence.json').read_text(encoding='utf-8'))
cii_html = cii_coverage.read_text(encoding='utf-8')
assert f'{len(cii_evidence)}/{len(cii_units)}' in cii_html
assert 'CII24.08' in cii_html

# The final homepage must reflect all frozen coverage counts.
for marker in ('942/942','255/255','148/148','147/147','245/245'):
    assert marker in home, f'Missing final homepage coverage marker: {marker}'
for href in ('basic-math/coverage/','precalculus/coverage/','calculus-1/coverage/','linear-algebra/coverage/','calculus-2/coverage/','calculus-2/ch24-01e-final-mastery/'):
    assert f'href="{href}"' in home, f'Missing final home link: {href}'
assert (site / 'calculus-2/ch24-01e-final-mastery/index.html').is_file(), 'Missing final mastery chapter'

# Computing pages extend the book after the mathematics baseline.
pco = root / 'books/principles-of-computation'
assert (site / 'principles-of-computation/coverage/index.html').is_file()
assert 'href="principles-of-computation/"' in home
assert 'href="principles-of-computation/coverage/"' in home
for chapter in pco.glob('ch*.md'):
    heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
    assert book.index('## Calculus II') < book.index('## Principles of Computation') < book.index('### '+heading)
    assert (site / 'principles-of-computation' / chapter.stem / 'index.html').is_file()
for asset in (pco / 'assets').glob('*.svg'):
    assert (site / 'principles-of-computation/assets' / asset.name).is_file()

# Additional computing domains are active only when their source ledger exists.
for slug, label in DOMAINS[6:]:
    folder = root / 'books' / slug
    assert (site / slug / 'coverage/index.html').is_file(), f'Missing {slug} coverage map'
    assert f'href="{slug}/"' in home and f'href="{slug}/coverage/"' in home
    for chapter in folder.glob('ch*.md'):
        heading = chapter.read_text(encoding='utf-8').splitlines()[0][2:]
        assert book.index('## '+label) < book.index('### '+heading)
        assert (site / slug / chapter.stem / 'index.html').is_file()
# The complete source manuscript is now intentionally NOT one giant HTML page.
# Read the contents links inside the article, excluding the sidebar/navigation.
class BookContentsParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.article = False
        self.links = []
        self.headings = []
        self.h2 = False

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == 'article' and 'md-content__inner' in (attributes.get('class') or '').split():
            self.article = True
        if not self.article:
            return
        if tag == 'a' and 'href' in attributes:
            self.links.append(attributes['href'])
        if tag == 'h2':
            self.h2 = True

    def handle_endtag(self, tag):
        if tag == 'article':
            self.article = False
        if tag == 'h2':
            self.h2 = False

    def handle_data(self, data):
        if self.h2 and data.strip() and data.strip() != '¶':
            self.headings.append(data.strip())

from collections import Counter
from prepare_site import DOMAINS, chapters, geometry_chapters
book_page = site / 'book' / 'index.html'
assert book_page.stat().st_size < 512 * 1024, 'Book hub is oversized; chapter content must stay on individual pages'
contents_html = book_page.read_text(encoding='utf-8')
assert 'class="arithmatex"' not in contents_html, 'Math belongs on individual chapter pages, not the hub'
contents = BookContentsParser()
contents.feed(contents_html)
assert contents.headings == [label for _, label in DOMAINS] + ['Referensi'], contents.headings
expected_paths = []
for slug, _ in DOMAINS:
    ordinary = list(chapters(slug).values())
    if slug == 'basic-math':
        from prepare_site import is_bridge_chapter
        ordinary = ([p for p in ordinary if not is_bridge_chapter(Path(p).name)] +
                    list(geometry_chapters().values()) +
                    [p for p in ordinary if is_bridge_chapter(Path(p).name)])
    expected_paths.extend(ordinary)
expected = ['../' + str(Path(p).relative_to('books').with_suffix('')).replace('\\', '/') + '/' for p in expected_paths]
chapter_hrefs = [href for href in contents.links if href in set(expected)]
assert chapter_hrefs == expected, 'Book hub must contain every chapter once and in canonical order'
assert '../downloads/math-machine.zip' in contents.links, 'Missing direct offline download'
archive_path = site / 'downloads' / 'math-machine.zip'
with zipfile.ZipFile(archive_path) as archive:
    assert archive.testzip() is None, 'Corrupt offline archive'
    assert archive.read('BOOK.md') == (root / 'BOOK.md').read_bytes(), 'Offline monolith differs from canonical book'
    assert archive.read('tools/check_c_examples.py') == (root / 'tools/check_c_examples.py').read_bytes(), 'Offline C fixture runner differs from repository'
    assert archive.read('tools/check_compiler_examples.py') == (root / 'tools/check_compiler_examples.py').read_bytes(), 'Offline compiler fixture runner differs from repository'
    assert archive.read('tools/check_language_examples.py') == (root / 'tools/check_language_examples.py').read_bytes(), 'Offline programming language fixture runner differs from repository'
    assert archive.read('tools/check_cpp_examples.py') == (root / 'tools/check_cpp_examples.py').read_bytes(), 'Offline C++ fixture runner differs from repository'
    assert archive.read('tools/check_graphics_examples.py') == (root / 'tools/check_graphics_examples.py').read_bytes(), 'Offline graphics fixture runner differs from repository'
    assert archive.read('tools/check_mesa_examples.py') == (root / 'tools/check_mesa_examples.py').read_bytes(), 'Offline Mesa fixture runner differs from repository'
    for p in expected_paths:
        assert archive.read(p) == (root / p).read_bytes(), f'Offline archive missing or changed chapter {p}'
    for slug, _ in DOMAINS:
        for p in (root / 'books' / slug).rglob('*.svg'):
            assert archive.read(p.relative_to(root).as_posix()) == p.read_bytes(), f'Offline archive missing or changed diagram {p}'
print(f'Book hub: {book_page.stat().st_size} bytes; {len(chapter_hrefs)} ordered chapter links; zero embedded equations; verified offline archive {archive_path.stat().st_size} bytes.')

# A filename is the source of truth for chapter numbering, and canonical H1 is
# the source of truth for sidebar, hub and domain index captions.
from prepare_site import title
nav = json.loads((root / 'mkdocs.generated.yml').read_text())['nav']
for slug, label in [('linear-algebra', 'Linear Algebra'), ('calculus-2', 'Calculus II')]:
    index_text = (root / 'books' / slug / 'README.md').read_text()
    domain_nav = next(entry[label] for entry in nav if label in entry)
    for path in (root / 'books' / slug).glob('ch*.md'):
        match = re.match(r'ch(\d+)-(\d+)([a-z]?)', path.name)
        assert match, path
        prefix = f'Bab {int(match[1])}.{int(match[2])}' + (f' {match[3].upper()}' if match[3] else '') + ' — '
        heading = title(path.read_text())
        assert heading.startswith(prefix), f'Inconsistent chapter title: {path}: {heading}'
        assert {heading: f'{slug}/{path.name}'} in domain_nav, f'Sidebar chapter title differs: {path}'
        assert f'[{heading}]({path.name})' in index_text, f'Index chapter title differs: {path}'
print('Linear Algebra and Calculus II canonical H1/sidebar/domain index numbering match.')
