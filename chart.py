"""Generate the monthly 2020 India unemployment SVG chart from CMIE state data.

Uses only the Python standard library. Run from the repository root:
    python chart.py
"""

from __future__ import annotations

import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean

DATA_FILE = Path(__file__).resolve().parent / "Datasets" / "Unemployment_Rate_upto_11_2020.csv"
OUTPUT_SVG = Path(__file__).resolve().parent / "monthly.svg"

PEAK_MONTHS = {4, 5}
BAR_COLOR = "#116c79"
PEAK_COLOR = "#b74928"


def load_monthly_series(csv_path: Path) -> tuple[list[tuple[datetime, float]], int]:
    """Return equal-weighted monthly mean rates across states with complete coverage."""
    by_month: dict[datetime, dict[str, float]] = defaultdict(dict)

    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle, skipinitialspace=True)
        next(reader)  # skip header
        for row in reader:
            if len(row) < 4:
                continue
            state, date_str, _, rate_str = row[:4]
            dt = datetime.strptime(date_str.strip(), "%d-%m-%Y")
            by_month[dt][state.strip()] = float(rate_str)

    complete_states = set.intersection(*(set(states) for states in by_month.values()))
    series = [
        (dt, mean(by_month[dt][state] for state in complete_states))
        for dt in sorted(by_month)
    ]
    return series, len(complete_states)


def render_svg(series: list[tuple[datetime, float]], state_count: int) -> str:
    """Render a minimal, self-contained bar chart SVG."""
    width, height = 900, 340
    baseline_y = 285
    scale = 7.0

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        'font-family="system-ui, -apple-system, Arial, sans-serif" fill="#183451">',
        f'  <rect width="{width}" height="{height}" fill="#f3f7fc" rx="16"/>',
        '  <text x="32" y="40" font-size="22" font-weight="700">'
        "Mean unemployment rate (%) — India, 2020</text>",
        f'  <text x="32" y="66" font-size="14" fill="#475569">'
        f"Equal-weighted mean across {state_count} states and UTs with complete monthly data</text>",
    ]

    for tick in (10, 20):
        y = baseline_y - tick * scale
        lines.append(
            f'  <line x1="32" y1="{y:.1f}" x2="{width - 32}" y2="{y:.1f}" '
            'stroke="#cbd5e1" stroke-dasharray="4 4" stroke-width="1"/>'
        )

    for idx, (dt, rate) in enumerate(series):
        x = 72 + 84 * idx
        bar_h = rate * scale
        bar_y = baseline_y - bar_h
        fill = PEAK_COLOR if dt.month in PEAK_MONTHS else BAR_COLOR

        lines.extend([
            f'  <rect x="{x - 26}" y="{bar_y:.2f}" width="52" height="{bar_h:.2f}" rx="5" fill="{fill}"/>',
            f'  <text x="{x}" y="{bar_y - 8:.2f}" text-anchor="middle" font-size="15" font-weight="600">{rate:.1f}%</text>',
            f'  <text x="{x}" y="312" text-anchor="middle" font-size="15" fill="#334155">{dt:%b}</text>',
        ])

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main() -> None:
    series, state_count = load_monthly_series(DATA_FILE)
    OUTPUT_SVG.write_text(render_svg(series, state_count), encoding="utf-8")

    print(f"Complete coverage: {state_count} states & UTs")
    for dt, rate in series:
        marker = "  <-- peak" if dt.month in PEAK_MONTHS else ""
        print(f"  {dt:%b %Y}: {rate:5.2f}%{marker}")
    print(f"Wrote {OUTPUT_SVG.name}")


if __name__ == "__main__":
    main()
