"""Validate frozen From Transistor to Computer Architecture pedagogical scope and evidence."""
import argparse
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
base = root / 'books/from-transistor-to-computer-architecture'
map_data = json.loads((base / 'coverage-units.json').read_text())
evidence = json.loads((base / 'coverage-evidence.json').read_text())
units = {u['id']: u for u in map_data['units']}
assert map_data['status'] in {'provisional','frozen'}
assert len(units) == len(map_data['units'])
expected = set(units)
if map_data['status'] == 'frozen':
    assert map_data['unit_count'] == len(units)
    expected = {f'{c}.{n:02d}' for c,cfg in map_data['chapters'].items() for n in range(1,cfg['count']+1)}
    assert set(units) == expected
assert len({u['heading'] for u in units.values()}) == len(units)
assert set(evidence) <= set(units), 'Unknown evidence locator'
for key, unit in units.items():
    assert unit['heading'].startswith(key + ' — ') and unit['source_pages']
    if map_data['status'] == 'frozen':
        assert unit['source_status'].strip()
for key, entry in evidence.items():
    assert entry['source_pages'] == units[key]['source_pages'], f'{key}: source locator drift'
    assert entry['audit'].strip() and entry['manuscript'], f'{key}: no audit/manuscript'
    for record in entry['manuscript']:
        path = (root / record['path']).resolve()
        assert path.is_relative_to(base) and path.is_file(), f'{key}: invalid manuscript path'
        assert record['heading'] == units[key]['heading'], f'{key}: evidence heading differs from map'
        assert '## ' + record['heading'] in path.read_text().splitlines(), f'{key}: heading missing'
# Every authored unit H2 must correspond to exactly one mapped evidence heading.
authored = {}
for chapter in sorted(base.glob('ch*.md')):
    for line in chapter.read_text().splitlines():
        match = re.fullmatch(r'## (TCA\d{2}\.\d{2}) — (.+)', line)
        if match:
            key = match.group(1)
            assert key in evidence, f'{chapter}: unrecorded unit {key}'
            assert key not in authored, f'{key}: duplicate authored unit'
            assert line == '## ' + units[key]['heading'], f'{chapter}: heading drift'
            authored[key] = chapter.relative_to(root).as_posix()
assert set(authored) == set(evidence), 'Authored heading/evidence coverage mismatch'
for key, path in authored.items():
    assert any(r['path'] == path for r in evidence[key]['manuscript']), f'{key}: evidence manuscript mismatch'
coverage = (base / 'COVERAGE.md').read_text()
rows = re.findall(r'^\| (TCA\d{2}\.\d{2}) \| (.*?) \| (.*?) \| (.*?) \|$', coverage, flags=re.M)
assert len(rows) == len(units) and {r[0] for r in rows} == expected
for key, title, locator, status in rows:
    assert title == units[key]['heading'].split(' — ', 1)[1], key
    assert locator == '; '.join(units[key]['source_pages']), key
    assert (status.startswith('Terbit:') or status.startswith('[Naskah]')) == (key in evidence), key
summary = re.findall(r'^\| (TCA\d{2}) — [^|]+ \| (\d+) \| (\d+) \| (\d+) \|$', coverage, flags=re.M)
if map_data['status'] == 'frozen':
    assert len(summary) == len(map_data['chapters'])
    for key,total,done,remaining in summary:
        count = map_data['chapters'][key]['count']
        written = sum(k.startswith(key + '.') for k in evidence)
        assert (int(total),int(done),int(remaining)) == (count,written,count-written),key
    assert f'{len(evidence)}/{len(units)}' in coverage
parser = argparse.ArgumentParser()
parser.add_argument('--require-complete', action='store_true')
args = parser.parse_args()
if args.require_complete:
    assert map_data['status'] == 'frozen'
    assert set(evidence) == expected, 'From Transistor to Computer Architecture manuscript evidence incomplete'
print(f'From Transistor to Computer Architecture: {len(evidence)} recorded units, scope {map_data["status"]}.')
