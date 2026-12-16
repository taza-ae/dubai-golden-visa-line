"""Draw the charts from results/*.csv. Pure Python, writes SVG.

figures/  : two neutral charts (white background) for encyclopaedias and newsrooms, CC BY 4.0
img/      : the same charts in light and dark for the README
Usage: python figures/build_figures.py
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
BLUE, ORANGE, GREEN = "#257de0", "#f47230", "#00b894"
THEMES = {
    "light": dict(bg="#ffffff", ink="#202122", ink2="#54595d", grid="#dcdcdc", axis="#a2a9b1", band="#eef3f8"),
    "dark": dict(bg="#0d1117", ink="#e6edf3", ink2="#9da7b3", grid="#30363d", axis="#6e7681", band="#161b22"),
}
FONT = "font-family=\"-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif\""

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")

def quarters():
    rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "results", "by_quarter.csv"))) if r["segment"] == "ready" and r["quarter"] >= "2018"]
    return rows

def chart_quarters(t, credit=True):
    W, H, L, R, T, B = 960, 560, 70, 30, 96, 110
    rows = quarters()
    n = len(rows)
    X = lambda i: L + (W - L - R) * (i + 0.5) / n
    ymax = 3.5
    Y = lambda v: T + (H - T - B) * (1 - v / ymax)  # noqa
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {FONT}>',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
         f'<text x="{L}" y="34" font-size="22" font-weight="700" fill="{t["ink"]}">Ready homes in Dubai: sales just above AED 2M per sale just below</text>',
         f'<text x="{L}" y="60" font-size="15" fill="{t["ink2"]}">Registered sales within 5% above the price, divided by those within 5% below, by quarter</text>']
    # shade: after the AED 2M route took effect
    i0 = next(i for i, r in enumerate(rows) if r["quarter"] == "2022-Q4")
    o.append(f'<rect x="{X(i0) - (W - L - R) / n / 2:.1f}" y="{T}" width="{W - R - X(i0) + (W - L - R) / n / 2:.1f}" height="{H - T - B}" fill="{t["band"]}"/>')
    o.append(f'<text x="{X(i0) - (W - L - R) / n / 2 + 8:.1f}" y="{T - 8}" font-size="13" fill="{t["ink2"]}">AED 2M property route in force from 3 Oct 2022 →</text>')
    for v in (0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5):
        o.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{t["axis"] if v == 1 else t["grid"]}"/>')
        o.append(f'<text x="{L - 10}" y="{Y(v) + 5:.1f}" font-size="13" text-anchor="end" fill="{t["ink2"]}">{v:g}</text>')
    for i, r in enumerate(rows):
        if r["quarter"].endswith("Q1"):
            o.append(f'<text x="{X(i) + (W - L - R) / n * 1.5:.1f}" y="{H - B + 24}" font-size="13" text-anchor="middle" fill="{t["ink2"]}">{r["quarter"][:4]}</text>')
            o.append(f'<line x1="{X(i) - (W - L - R) / n / 2:.1f}" x2="{X(i) - (W - L - R) / n / 2:.1f}" y1="{H - B}" y2="{H - B + 6}" stroke="{t["axis"]}"/>')
    def line(key, colour, width, dash=""):
        pts = [(X(i), Y(min(ymax, float(r[key])))) for i, r in enumerate(rows) if r[key]]
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        o.append(f'<polyline points="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linejoin="round" {dash}/>')
        return pts
    line("placebo_median_ratio_5pct", t["ink2"], 2, 'stroke-dasharray="5 4"')
    pts = line("ratio_5pct", BLUE, 3)
    for x, y in pts:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{BLUE}"/>')
    ly = H - 56
    o.append(f'<line x1="{L}" x2="{L + 26}" y1="{ly - 5}" y2="{ly - 5}" stroke="{BLUE}" stroke-width="3"/><text x="{L + 34}" y="{ly}" font-size="13" fill="{t["ink"]}">AED 2,000,000</text>')
    o.append(f'<line x1="{L + 170}" x2="{L + 196}" y1="{ly - 5}" y2="{ly - 5}" stroke="{t["ink2"]}" stroke-width="2" stroke-dasharray="5 4"/><text x="{L + 204}" y="{ly}" font-size="13" fill="{t["ink"]}">middle of the other AED 100,000 steps from 1M to 3.5M</text>')
    if credit:
        o.append(f'<text x="{L}" y="{ly + 22}" font-size="12" fill="{t["ink2"]}">Kept sales of flats and villas under the DLD procedure "Sell". Few sales a quarter before 2021 (30–100 in the two bands), so early quarters jump.</text>')
        o.append(f'<text x="{L}" y="{ly + 40}" font-size="12" fill="{t["ink2"]}">Taza (taza.ae) · Dubai Land Department open data · CC BY 4.0</text>')
    o.append("</svg>")
    return "\n".join(o)

def chart_placebos(t, credit=True):
    rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "results", "ratio_placebos.csv"))) if r["segment"] == "ready" and r["band_pct"] == "5.0"]
    main = next(r for r in csv.DictReader(open(os.path.join(ROOT, "results", "ratios.csv"))) if r["segment"] == "ready" and r["band_pct"] == "5.0")
    pts = [(int(r["step_aed"]), float(r["change"])) for r in rows] + [(2_000_000, float(main["change"]))]
    pts.sort()
    W, H, L, R, T, B = 960, 520, 70, 30, 96, 70
    xmin, xmax, ymin, ymax = 500_000, 5_100_000, -0.6, 0.6
    X = lambda v: L + (W - L - R) * (v - xmin) / (xmax - xmin)
    Y = lambda v: T + (H - T - B) * (ymax - max(ymin, min(ymax, v))) / (ymax - ymin)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {FONT}>',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
         f'<text x="{L}" y="34" font-size="22" font-weight="700" fill="{t["ink"]}">The AED 2M step against every other AED 100,000 step</text>',
         f'<text x="{L}" y="60" font-size="15" fill="{t["ink2"]}">Ready homes: change in sales just above per sale just below (5% bands), Oct 2022 to Dec 2026 against 2018–2021</text>']
    for v in (-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6):
        o.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{t["axis"] if v == 0 else t["grid"]}"/>')
        o.append(f'<text x="{L - 10}" y="{Y(v) + 5:.1f}" font-size="13" text-anchor="end" fill="{t["ink2"]}">{v * 100:+.0f}%</text>')
    for m in range(1, 6):
        o.append(f'<text x="{X(m * 1e6):.1f}" y="{H - B + 24}" font-size="13" text-anchor="middle" fill="{t["ink2"]}">AED {m}M</text>')
    bw = (W - L - R) / 46 * 0.62
    for x, v in pts:
        c = BLUE if x == 2_000_000 else t["axis"]
        y0, y1 = Y(0), Y(v)
        o.append(f'<rect x="{X(x) - bw / 2:.1f}" y="{min(y0, y1):.1f}" width="{bw:.1f}" height="{abs(y1 - y0):.1f}" fill="{c}"/>')
    x2, v2 = 2_000_000, float(main["change"])
    o.append(f'<text x="{X(x2) + 10:.1f}" y="{Y(v2) - 6:.1f}" font-size="14" font-weight="700" fill="{BLUE}">AED 2M: {v2 * 100:+.0f}%</text>')
    ly = H - 22
    o.append(f'<text x="{L}" y="{ly}" font-size="13" fill="{t["ink"]}">Grey: the other steps. Steps whose bands touch the AED 2M bands (1.9M, 2.1M) are shown but not used in the comparison.</text>')
    if credit:
        o.append(f'<text x="{W - R}" y="{ly + 18}" font-size="12" text-anchor="end" fill="{t["ink2"]}">Taza (taza.ae) · Dubai Land Department open data · CC BY 4.0</text>')
    o.append("</svg>")
    return "\n".join(o)

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "img"), exist_ok=True)
    open(os.path.join(HERE, "Dubai_home_sales_around_AED_2M_by_quarter.svg"), "w").write(chart_quarters(THEMES["light"]))
    open(os.path.join(HERE, "Dubai_AED_2M_step_against_other_price_steps.svg"), "w").write(chart_placebos(THEMES["light"]))
    for k, t in THEMES.items():
        open(os.path.join(ROOT, "img", f"quarters-{k}.svg"), "w").write(chart_quarters(t))
        open(os.path.join(ROOT, "img", f"steps-{k}.svg"), "w").write(chart_placebos(t))
    print("ok")
