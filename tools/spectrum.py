import math, random
W, H, BASE = 1200, 420, 300
X0, X1, T0, T1 = 40, 1160, 2017.0, 2027.0
def x(t): return X0 + (t - T0) * (X1 - X0) / (T1 - T0)
# n, kind, start, end, height, label (EN), label (FR), tier
feats = [
 (1, "line", 2017.5, 2017.5, 120, "DUT", "DUT", 0),
 (2, "band", 2017.55, 2019.45, 48, "Research visits", "Stages de recherche", 1),
 (3, "line", 2018.5, 2018.5, 112, "BSc", "Licence", 0),
 (4, "line", 2020.5, 2020.5, 150, "MSc", "Master", 0),
 (5, "band", 2020.75, 2023.8, 96, "PhD research, MONARIS", "Doctorat, MONARIS", 1),
 (6, "line", 2023.8, 2023.8, 92, "PhD", "Doctorat", 0),
 (7, "band", 2023.83, 2024.7, 108, "Postdoc, CNRS", "Postdoc, CNRS", 1),
 (8, "band", 2025.0, 2027.0, 46, "Data Scientist cert.", "Certif. Data Scientist", 2),
 (9, "band", 2025.5, 2026.83, 118, "AI developer, DILA", "Dév. IA, DILA", 1),
]
def comp(f, t):
    n, k, a, b, h = f[:5]
    if k == "line": return h * math.exp(-((t - a) ** 2) / (2 * 0.032 ** 2))
    c, half = (a + b) / 2, (b - a) / 2
    return h / (1 + ((t - c) / half) ** 8)
def ts():
    t, out = T0, []
    while t <= T1 + 1e-9: out.append(t); t += 0.0125
    return out
random.seed(11)
noise, env = 0, []
for t in ts():
    noise = 0.55 * noise + random.gauss(0, 0.9)
    env.append((x(t), BASE - sum(comp(f, t) for f in feats) - noise))
P = lambda pts: "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
import sys
lang = sys.argv[1]
if len(sys.argv) > 2 and sys.argv[2] == "compact":
    # Phone version: the whole axis at a readable scale, numbers only (the line list names them).
    CW, CH, CB = 400, 250, 168
    cx = lambda t: 14 + (t - T0) * (CW - 28) / (T1 - T0)
    sy = 0.62
    o = [f'<svg class="spectrum spectrum-compact" viewBox="0 0 {CW} {CH}" role="img" aria-labelledby="fig1-cap">']
    o.append(f'<g class="regions"><path d="M{cx(2017):.0f} 18 V24 H{cx(2024.75):.0f} V18"/><path d="M{cx(2024.95):.0f} 18 V24 H{cx(2027):.0f} V18"/>'
             f'<text x="{cx(2017):.0f}" y="12">{"Chemistry" if lang=="en" else "Chimie"}</text><text class="r-data" x="{cx(2024.95):.0f}" y="12">Data science</text></g>')
    for f in feats:
        n, k, a, b = f[:4]
        lo, hi = (a - 0.15, a + 0.15) if k == "line" else (max(T0, a - 0.6), min(T1, b + 0.6))
        pts = [(cx(t), CB - comp(f, t) * sy) for t in ts() if lo <= t <= hi]
        pts = [(pts[0][0], CB)] + pts + [(pts[-1][0], CB)]
        o.append(f'<path class="comp" data-n="{n}" d="{P(pts)} Z"/>')
    random.seed(11); nz = 0; e = []
    for t in ts()[::2]:
        nz = 0.55 * nz + random.gauss(0, 0.6)
        e.append((cx(t), CB - sum(comp(f, t) for f in feats) * sy - nz))
    o.append(f'<path class="trace" pathLength="1" d="{P(e)}"/>')
    o.append(f'<path class="axis" d="M{cx(T0):.1f} {CB+0.5} H{cx(T1):.1f}"/>')
    o.append('<path class="ticks" d="' + " ".join(f"M{cx(y):.1f} {CB+1} v6" for y in range(2017, 2028)) + '"/>')
    o.append('<g class="years">' + "".join(f'<text x="{cx(y):.1f}" y="{CB+22}">{y}</text>' for y in range(2017, 2028, 2)) + "</g>")
    for f in feats:
        n, k, a, b, h, en, fr, tier = f
        if k == "line":
            pk = CB - sum(comp(g, a) for g in feats) * sy
            o.append(f'<g class="asg" data-n="{n}" style="--i:{n}"><path d="M{cx(a):.1f} {pk-5:.1f} V44"/><text x="{cx(a):.1f}" y="40"><tspan class="no">{n}</tspan></text></g>')
        else:
            y = CB + 40 + (tier - 1) * 26
            x1, x2 = cx(a), cx(min(b, T1))
            o.append(f'<g class="asg band" data-n="{n}" style="--i:{n}"><path d="M{x1:.1f} {y-5} V{y} H{x2:.1f}{"" if b > T1 else f" V{y-5}"}"/><text x="{x1:.1f}" y="{y+16}"><tspan class="no">{n}</tspan></text></g>')
    o.append("</svg>")
    print(chr(10).join(o)); sys.exit()
o = []
o.append(f'<svg class="spectrum spectrum-wide" viewBox="0 0 {W} {H}" role="img" aria-labelledby="fig1-cap">')
# region bar
o.append(f'<g class="regions"><path d="M{x(2017):.0f} 22 V30 H{x(2024.75):.0f} V22"/><path d="M{x(2024.95):.0f} 22 V30 H{x(2027):.0f} V22"/>'
         f'<text x="{x(2017):.0f}" y="14">{"Physical chemistry · spectroscopy" if lang=="en" else "Chimie physique · spectroscopie"}</text>'
         f'<text class="r-data" x="{x(2024.95):.0f}" y="14">Data science</text></g>')
# components
for f in feats:
    n, k, a, b = f[:4]
    lo, hi = (a - 0.15, a + 0.15) if k == "line" else (max(T0, a - 0.6), min(T1, b + 0.6))
    pts = [(x(t), BASE - comp(f, t)) for t in ts() if lo <= t <= hi]
    pts = [(pts[0][0], BASE)] + pts + [(pts[-1][0], BASE)]
    o.append(f'<path class="comp" data-n="{n}" d="{P(pts)} Z"/>')
o.append(f'<path class="trace" pathLength="1" d="{P(env)}"/>')
# axis
o.append(f'<path class="axis" d="M{X0} {BASE+0.5} H{X1}"/>')
ticks = []
for i in range(0, 101):
    t = T0 + i / 10
    L = 8 if i % 10 == 0 else 4
    ticks.append(f"M{x(t):.1f} {BASE+1} v{L}")
o.append(f'<path class="ticks" d="{" ".join(ticks)}"/>')
o.append('<g class="years">' + "".join(f'<text x="{x(y):.1f}" y="{BASE+26}">{y}</text>' for y in range(2017, 2028)) + "</g>")
# assignments
for f in feats:
    n, k, a, b, h, en, fr, tier = f
    lab = en if lang == "en" else fr
    if k == "line":
        peak = BASE - sum(comp(g, a) for g in feats)
        o.append(f'<g class="asg" data-n="{n}" style="--i:{n}"><path d="M{x(a):.1f} {peak-8:.1f} V70"/><text x="{x(a):.1f}" y="60"><tspan class="no">{n}</tspan> {lab}</text></g>')
    else:
        y = BASE + 44 + (tier - 1) * 34
        x1, x2 = x(a), x(min(b, T1))
        o.append(f'<g class="asg band" data-n="{n}" style="--i:{n}"><path d="M{x1:.1f} {y-6} V{y} H{x2:.1f}{"" if b > T1 else f" V{y-6}"}"/><text x="{x1:.1f}" y="{y+18}"><tspan class="no">{n}</tspan> {lab}</text></g>')
o.append("</svg>")
print("\n".join(o))
