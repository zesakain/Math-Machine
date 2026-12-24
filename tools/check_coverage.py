"""Guard the source-section coverage map against omission or locator drift.

This is structural verification. Semantic equivalence requires the human/author
audit recorded in coverage-evidence.json; this program cannot infer it.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASIC = ROOT / "books/basic-math"

# Starting printed pages from verified contents and body headings.
# Lang's TOC omits Interlude I.5 (Notation); the body has I.4 Indices and I.5 Notation.
# R1 chapter 4 has no numbered subdivisions; I is the interlude.
R1 = {
    "1": (5, 8, 14, 22, 26, 42),
    "2": (53, 57),
    "3": (61, 64, 70, 75),
    "4": (83,),
    "5": (107, 110, 120),
    "6": (133, 143, 150, 155, 163, 166),
    "7": (173, 180),
    "8": (191, 197, 203, 206),
    "9": (213, 218),
    "10": (229, 231, 236, 246),
    "11": (249, 252, 264, 266, 272, 277),
    "12": (281, 291, 297, 300, 305),
    "13": (313, 318, 330, 333, 338),
    "14": (345, 351, 359),
    "15": (375, 380),
    "16": (383, 388, 396),
    "17": (401, 406, 409, 414, 418, 424),
    "I": (93, 94, 99, 100, 102),
}
R2 = {
    "1": (7, 7, 11, 14, 18, 22, 28, 36),
    "2": (47, 48, 55, 63, 71, 79, 88, 96, 97, 104),
    "3": (121, 122, 127, 132, 139, 144, 153, 163, 170, 172, 176),
    "4": (197, 198, 206, 214, 221, 227, 239, 246, 249, 250, 257),
    "5": (277, 278, 284, 290, 298, 304, 313, 322, 328, 330, 335),
    "6": (353, 354, 357, 362, 367, 370, 378, 383, 393, 394, 398),
    "7": (411, 412, 419, 428, 448, 464, 476, 485, 497, 498, 508),
    "8": (545, 546, 553, 561, 568, 581, 591, 600, 610, 618, 628, 629, 636),
    "9": (659, 660, 669, 677, 684, 691, 699, 704, 706, 710),
    "10": (729, 730, 735, 742, 749, 755, 763, 774, 787, 788, 793),
    "11": (817, 817, 828, 836, 845, 851, 852, 855),
    "12": (867, 868, 869, 869),
}
R8 = {
    "1": (1, 8, 13, 29, 36, 46, 62),
    "2": (65, 71, 73),
    "3": (81, 95),
    "4": (110, 114, 119),
    "5": (124, 136, 148),
    "6": (162, 165, 169),
    "7": (177, 192, 200),
    "8": (210, 218, 232, 235, 245),
    "9": (261, 270, 274, 281, 290),
    "10": (296, 301, 304, 309, 312, 316, 319),
    "11": (321, 324, 331, 332, 337, 340, 346, 348),
    "12": (356, 363, 367, 377, 381, 384),
}
R2_SOLUTIONS = (41, 106, 179, 259, 338, 400, 513, 638, 713, 797, 857)


def expected_rows() -> dict[str, int]:
    expected = {}
    for reference, chapters in (("R1", R1), ("R2", R2), ("R8", R8)):
        for chapter, pages in chapters.items():
            for section, page in enumerate(pages, 1):
                locator = chapter if reference == "R1" and chapter == "4" else f"{chapter}.{section}"
                expected[f"{reference} {locator}"] = page
    expected.update({f"R2 S{i}": p for i, p in enumerate(R2_SOLUTIONS, 1)})
    expected["R2 G"] = 870
    return expected


def observed_rows() -> dict[str, int]:
    observed = {}

    def add(key: str, page: str, target: str, goal: str) -> None:
        if key in observed:
            raise ValueError(f"Duplicate source locator: {key}")
        if not target.strip() or not goal.strip():
            raise ValueError(f"Missing target/goal: {key}")
        observed[key] = int(page)

    for line in (BASIC / "COVERAGE.md").read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"\| (R[12] (?:\d+(?:\.\d+)?|I\.\d+|S\d+|G)) \| (\d+) \| (.+?) \| (.+?) \|", line)
        if match:
            add(*match.groups())
    for line in (BASIC / "geometry/README.md").read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"\| (\d+) §(\d+) \| (\d+) \| (.+?) \| (.+?) \|", line)
        if match:
            chapter, section, page, target, goal = match.groups()
            add(f"R8 {chapter}.{section}", page, target, goal)
    return observed


def check_evidence(expected: dict[str, int], require_complete: bool) -> None:
    data = json.loads((BASIC / "coverage-evidence.json").read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Evidence ledger must be an object keyed by source locator.")
    unknown = set(data) - set(expected)
    if unknown:
        raise ValueError(f"Unknown evidence locators: {sorted(unknown)}")
    for key, record in data.items():
        if not isinstance(record, dict) or not isinstance(record.get("source_pages"), str) or not record["source_pages"].strip():
            raise ValueError(f"Missing actual source pages read: {key}")
        if not isinstance(record.get("audit"), str) or not record["audit"].strip():
            raise ValueError(f"Missing substantive audit summary: {key}")
        manuscript = record.get("manuscript")
        if not isinstance(manuscript, list) or not manuscript:
            raise ValueError(f"Missing manuscript evidence: {key}")
        for item in manuscript:
            if not isinstance(item, dict) or not isinstance(item.get("path"), str) or not isinstance(item.get("heading"), str):
                raise ValueError(f"Invalid manuscript reference: {key}")
            path = (ROOT / item["path"]).resolve()
            heading = item["heading"]
            if not path.is_relative_to(BASIC.resolve()) or not path.name.startswith("ch") or path.suffix != ".md" or not path.is_file():
                raise ValueError(f"No canonical chapter evidence for {key}: {item['path']}")
            lines = path.read_text(encoding="utf-8").splitlines()
            if not heading.strip() or not any(re.match(r"^#{1,6} +" + re.escape(heading) + r"$", line) for line in lines):
                raise ValueError(f"Unknown heading for {key}: {heading}")
    missing = set(expected) - set(data)
    print(f"Evidence recorded: {len(data)}/{len(expected)} source entries (semantic audit still requires review).")
    if require_complete and missing:
        raise SystemExit(f"Basic Math not ready: {len(missing)} entries still lack completion evidence.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    expected, observed = expected_rows(), observed_rows()
    if observed != expected:
        missing = set(expected) - set(observed)
        extra = set(observed) - set(expected)
        drift = {k: (expected[k], observed[k]) for k in expected.keys() & observed.keys() if expected[k] != observed[k]}
        raise SystemExit(f"Coverage differs: missing={sorted(missing)}, extra={sorted(extra)}, page_drift={drift}")
    print(f"Source map verified: 69 R1 (68 TOC + I.5) + 119 R2 + 55 R8 = 243 curriculum entries; 12 R2 supplementary entries.")
    check_evidence(expected, args.require_complete)


if __name__ == "__main__":
    main()
