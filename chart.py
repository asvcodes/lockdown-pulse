"""Rebuild the README figure from the unmerged 2020 state series."""
import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parent
months = defaultdict(dict)
with (root / "Datasets/Unemployment_Rate_upto_11_2020.csv").open(newline="") as f:
    rows = csv.reader(f, skipinitialspace=True)
    next(rows)
    for state, date, _, rate, *_ in rows:
        months[datetime.strptime(date, "%d-%m-%Y")][state] = float(rate)

states = set.intersection(*(set(rows) for rows in months.values()))
print(len(states), "states and territories with complete coverage")
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 340" font-family="Arial,sans-serif" fill="#183451">',
       '<rect width="900" height="340" fill="#f3f7fc" rx="16"/>',
       '<text x="32" y="40" font-size="23" font-weight="bold">Mean unemployment rate (%)    /    India, 2020</text>',
       f'<text x="32" y="68" font-size="16">Equal weight for each of {len(states)} states and territories with data in every month</text>']
for i, date in enumerate(sorted(months)):
    rate = mean(months[date][s] for s in states)
    print(date.strftime("%b"), round(rate, 2))
    x, height = 72 + 84*i, 7*rate
    color = "#b74928" if date.month in (4, 5) else "#116c79"
    svg.extend([f'<rect x="{x-26}" y="{285-height:.2f}" width="52" height="{height:.2f}" rx="4" fill="{color}"/>',
                f'<text x="{x}" y="{275-height:.2f}" text-anchor="middle" font-size="18">{rate:.1f}</text>',
                f'<text x="{x}" y="312" text-anchor="middle" font-size="17">{date:%b}</text>'])
(root / "monthly.svg").write_text("\n".join(svg + ["</svg>"]), encoding="utf-8")
