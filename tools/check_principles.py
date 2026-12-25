"""Audit published Principles of Computation units; scope remains provisional."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
base = root / 'books/principles-of-computation'
map_data = json.loads((base / 'coverage-units.json').read_text())
evidence = json.loads((base / 'coverage-evidence.json').read_text())
units = {u['id']: u for u in map_data['units']}
assert len(units) == len(map_data['units']), 'Duplicate unit ID'
assert set(evidence) <= set(units), 'Unknown evidence locator'
for key, entry in evidence.items():
    assert entry['source_pages'] == units[key]['source_pages'], f'{key}: source locator drift'
    assert entry['audit'].strip(), f'{key}: missing audit'
    assert entry['manuscript'], f'{key}: no manuscript'
    for record in entry['manuscript']:
        path = (root / record['path']).resolve()
        assert path.is_relative_to(base), f'{key}: invalid manuscript path'
        assert path.is_file(), f'{key}: missing manuscript'
        assert '## ' + record['heading'] in path.read_text().splitlines(), f'{key}: heading missing'
coverage = (base / 'COVERAGE.md').read_text()
for key in units:
    assert key in coverage, f'{key}: missing human-facing coverage record'
print(f'Principles of Computation: {len(evidence)}/{len(units)} recorded units; scope {map_data["status"]}, no final denominator claim.')
