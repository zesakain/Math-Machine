"""Validate the frozen pedagogical Linear Algebra unit map; semantics remain an author audit."""
from pathlib import Path
import argparse
import json
import re

root = Path(__file__).resolve().parents[1]
pc = root / "books/linear-algebra"
spec = json.loads((pc / "coverage-units.json").read_text(encoding="utf-8"))
units = spec["units"]
evidence = json.loads((pc / "coverage-evidence.json").read_text(encoding="utf-8"))
expected = {
    f"{chapter}.{n:02d}" for chapter, entry in spec["chapters"].items()
    for n in range(1, entry["count"] + 1)
}
assert spec["version"] == "LA-v1" and spec["unit_count"] == 147
assert len(units) == spec["unit_count"] and set(units) == expected
assert list(spec["chapters"]) == [f"LA{i:02d}" for i in range(1, 14)]
assert all(u["chapter"] == i.split(".")[0] for i, u in units.items())
assert sum(u["depth"] == "asesmen" for u in units.values()) == 13
assert set(evidence) <= expected
assert len({u["title"] for u in units.values()}) == len(units)

doc = (pc / "COVERAGE.md").read_text(encoding="utf-8")
rows = re.findall(r"^\| (LA\d{2}\.\d{2}) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$", doc, flags=re.M)
assert len(rows) == len(units) and {row[0] for row in rows} == expected
for unit_id, title, depth, source, status in rows:
    entry = units[unit_id]
    assert (title, depth, source) == (entry["title"], entry["depth"], entry["source_pages"]), unit_id
    assert status.startswith("Terbit:") == (unit_id in evidence), unit_id
    assert bool(source)
for unit_id, entry in evidence.items():
    assert entry["source_pages"] == units[unit_id]["source_pages"], unit_id
    assert "(calon)" not in entry["source_pages"], unit_id
    assert entry["audit"].strip() and entry["assessment"].strip(), unit_id
    assert entry["manuscript"], unit_id
    for ref in entry["manuscript"]:
        path = root / ref["path"]
        assert path.parent == pc and path.name.startswith("ch"), unit_id
        headings = re.findall(r"^#{1,6} (.+)$", path.read_text(encoding="utf-8"), flags=re.M)
        assert ref["heading"] in headings, (unit_id, ref["heading"])
assert f"{len(evidence)}/{len(units)}" in doc
summary = re.findall(r"^\| (LA\d{2}) — [^|]+ \| (\d+) \| (\d+) \| (\d+) \|$", doc, flags=re.M)
assert len(summary) == len(spec["chapters"])
for chapter, total, complete, remaining in summary:
    count = spec["chapters"][chapter]["count"]
    written = sum(key.startswith(chapter + ".") for key in evidence)
    assert (int(total), int(complete), int(remaining)) == (count, written, count-written), chapter
parser = argparse.ArgumentParser()
parser.add_argument("--require-complete", action="store_true")
args = parser.parse_args()
if args.require_complete:
    assert set(evidence) == expected, "Linear Algebra manuscript evidence incomplete"
    assert all("(calon)" not in u["source_pages"] for u in units.values())
print(f"Linear Algebra {spec['version']}: {len(evidence)}/{len(units)} pedagogical units have manuscript evidence; {len(units)-len(evidence)} open.")
