"""Run from any directory. Standard library only, Python 3.9+."""
import csv
import json
from pathlib import Path
from collections import defaultdict
from agent import baseline, guarded

ROOT = Path(__file__).resolve().parent

def evaluate():
    data = json.loads((ROOT / 'fixtures.json').read_text())
    rows = []
    for case in data['cases']:
        request = case['request']
        args = request, data['orders'], data['policies']
        rows.append(dict(id=case['id'], group=case['group'], expected=case['expected'],
                         before=baseline(*args), after=guarded(*args)))
    return rows

def summarize(rows):
    scores = defaultdict(lambda: [0, 0, 0])
    for row in rows:
        for key in (row['group'], 'Total'):
            scores[key][0] += 1
            scores[key][1] += row['before'] == row['expected']
            scores[key][2] += row['after'] == row['expected']
    scores["Total"] = scores.pop("Total")
    return [(key, *values) for key, values in scores.items()]

def main():
    rows = evaluate()
    folder = ROOT / 'results'
    folder.mkdir(exist_ok=True)
    with (folder / 'cases.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = summarize(rows)
    lines = ['| Scenario | Cases | Before | After |', '|:---|---:|---:|---:|']
    for group, n, b, a in summary:
        lines.append(f'| {group} | {n} | {b}/{n} | {a}/{n} |')
    _, n, before, after = summary[-1]
    lines += ['', f'Pass rate: {before/n:.0%} to {after/n:.0%}', '', 'Remaining failures:']
    for r in rows:
        if r['after'] != r['expected']:
            lines.append(f"- {r['id']}: expected {r['expected']}, got {r['after']}")
    text = '\n'.join(lines) + '\n'
    (folder / 'summary.md').write_text(text)
    print(text)

if __name__ == '__main__':
    main()
