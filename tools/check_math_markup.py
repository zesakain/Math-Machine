"""Validate the article HTML against canonical TeX, not merely class presence."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
RAW_COMMAND = re.compile(r"\\(?:frac|dfrac|tfrac|sqrt|sum|prod|theta|pi|left|right|bar|overline|mathbb|cdot|times|le|ge|ne|begin|end|binom|approx|quad|infty|angle|perp|parallel|sin|cos|tan|ln|log|operatorname|pm|mp|bmod|equiv|implies|to|mapsto|in|notin|vec|mid)(?![A-Za-z])")
INLINE = re.compile(r"(?<!\\)\$(?!\$)([^$\n]+?)(?<!\\)\$")
FENCE = re.compile(r"^(\x60{3})([^\n]*)\n(.*?)^\x60{3}[ \t]*$", re.M | re.S)
CODE = re.compile(r"\x60[^\x60\n]*\x60")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


def compact(value):
    # HTML entities are decoded by HTMLParser; normalize only insignificant runs.
    return re.sub(r"\s+", " ", value.strip())


def source_math(source):
    if re.search(r"(?m)^[ \t]+\x60{3}math[ \t]*$", source):
        raise ValueError("Indented math fence is noncanonical; put math fence at column zero")
    values = []

    def fence(m):
        if m[2].strip() == "math":
            values.append((True, compact(m[3])))
        return "\n" * m[0].count("\n")

    rest = FENCE.sub(fence, source)
    rest = CODE.sub("", rest)
    for line_number, line in enumerate(rest.splitlines(), 1):
        for match in INLINE.finditer(line):
            formula = match[1]
            if formula != formula.strip():
                raise ValueError(f"Whitespace inside inline math delimiters at line {line_number}")
            if line.lstrip().startswith("|") and re.search(r"(?<!\\)\|", formula):
                raise ValueError(f"Raw math pipe inside Markdown table at line {line_number}; use \\lvert and \\rvert")
    values.extend((False, compact(m[1])) for m in INLINE.finditer(rest))
    rest = INLINE.sub("", rest)
    if "$$" in rest or r"\(" in rest or re.search(r"(?m)^\\\[", rest) or RAW_COMMAND.search(rest):
        raise ValueError("Unprotected math or noncanonical delimiter in chapter source")
    return Counter(values)


class ArticleParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.article = False
        self.stack = []
        self.formulas = []
        self.raw = []
        self.math = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        if tag == "article" and "md-content__inner" in classes:
            self.article = True
        if not self.article or tag in VOID:
            return
        capture = "arithmatex" in classes
        skip = tag in {"pre", "code", "script", "style"}
        self.stack.append((tag, capture, skip))
        if capture:
            if self.math is not None:
                raise ValueError("Nested arithmatex math")
            self.math = []

    def handle_endtag(self, tag):
        if not self.article:
            return
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i][0] == tag:
                removed = self.stack[i:]
                del self.stack[i:]
                for _, capture, _ in reversed(removed):
                    if capture:
                        value = "".join(self.math).strip()
                        self.math = None
                        if value.startswith(r"\(") and value.endswith(r"\)"):
                            self.formulas.append((False, compact(value[2:-2])))
                        elif value.startswith(r"\[") and value.endswith(r"\]"):
                            self.formulas.append((True, compact(value[2:-2])))
                        else:
                            raise ValueError(f"Malformed rendered math delimiter: {value[:100]}")
                break
        if tag == "article":
            self.article = False

    def handle_data(self, value):
        if not self.article:
            return
        if self.math is not None:
            self.math.append(value)
        elif not any(frame[2] for frame in self.stack):
            if "$$" in value or RAW_COMMAND.search(value):
                self.raw.append(value.strip()[:180])
            # A literal single dollar directly bordering an arithmatex span
            # is checked separately on the complete HTML.


def pages():
    for domain in ("basic-math", "precalculus", "calculus-1", "linear-algebra", "calculus-2", "principles-of-computation"):
        for chapter in sorted((ROOT / "books" / domain).rglob("ch*.md")):
            rel = chapter.relative_to(ROOT / "books")
            yield chapter, ROOT / "site" / rel.parent / rel.stem / "index.html"


def main():
    errors = []
    distinct = {}
    total = 0
    count = 0
    canonical = Counter()
    for chapter, html_path in pages():
        count += 1
        label = str(chapter.relative_to(ROOT))
        source = chapter.read_text(encoding="utf-8")
        html = html_path.read_text(encoding="utf-8")
        try:
            expected = source_math(source)
            canonical.update(expected)
            parser = ArticleParser()
            parser.feed(html)
            actual = Counter(parser.formulas)
            if expected != actual:
                missing = list((expected - actual).items())[:3]
                extra = list((actual - expected).items())[:3]
                errors.append(f"{label}: expected {sum(expected.values())}, got {sum(actual.values())}; missing {missing}; extra {extra}")
            if parser.raw or re.search(r'\$<span class="arithmatex">|</span>\$', html):
                errors.append(f"{label}: literal math outside render wrapper: {parser.raw[:3]}")
            total += sum(actual.values())
            for display, tex in actual:
                distinct.setdefault((display, tex), label)
        except ValueError as exc:
            errors.append(f"{label}: {exc}")
    try:
        book = source_math((ROOT / "BOOK.md").read_text(encoding="utf-8"))
        parser = ArticleParser()
        book_html = (ROOT / "site" / "book" / "index.html").read_text(encoding="utf-8")
        parser.feed(book_html)
        if canonical != book:
            errors.append(f"BOOK.md changed chapter formulas: missing {list((canonical-book).items())[:3]}; extra {list((book-canonical).items())[:3]}")
        if book != Counter(parser.formulas) or parser.raw:
            errors.append("Monolithic HTML changed or exposed canonical TeX formulas")
        if re.search(r'\$<span class="arithmatex">|</span>\$', book_html):
            errors.append("Monolithic HTML contains literal dollar next to math")
    except ValueError as exc:
        errors.append(f"BOOK.md: {exc}")
    if errors:
        print("\n".join(errors))
        raise SystemExit(f"Math markup failed in {len(errors)} checks")
    records = [{"display": display, "tex": tex, "source": source}
               for (display, tex), source in distinct.items()]
    (ROOT / ".math-audit.json").write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    print(f"Verified {total} rendered formulas across {count} chapter pages; {len(records)} unique TeX inputs for MathJax.")


if __name__ == "__main__":
    main()
