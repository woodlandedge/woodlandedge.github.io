"""Generuje sylwetkę skraju lasu do sekcji hero.

Wierzchołki drzew w pierwszym rzędzie układają się w linię pomiaru
(z jednym „pikiem” jak na wykresie monitoringu). Wynik: hero-forest.svg
"""
import random

W, H = 1440, 240
GROUND = H - 10
random.seed(7)


def conifer(x, top, h):
    """Wielopiętrowy świerk: wierzchołek w (x, top), podstawa na ziemi."""
    w = h * 0.46
    tiers = [(0.30, 0.16), (0.60, 0.30), (0.95, 0.50)]  # (wysokość, połowa szerokości)
    pts = [(x, top)]
    prev_inner = 0.0
    for i, (ty, tw) in enumerate(tiers):
        y = top + h * ty
        pts.append((x + w * tw, y))
        if i < len(tiers) - 1:
            inner = tw * 0.55
            pts.append((x + w * inner, y))
    base = top + h
    pts.append((x + w * 0.07, base))
    right = pts[1:]
    left = [(2 * x - px, py) for (px, py) in reversed(right)]
    poly = pts + [(x + w * 0.07, base), (x - w * 0.07, base)] + left
    return "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in poly) + " Z"


def row(start, end, step_lo, step_hi, h_lo, h_hi, pulse=None):
    trees = []
    x = start
    i = 0
    while x < end:
        h = random.uniform(h_lo, h_hi)
        # las gęstnieje i rośnie w prawo
        t = (x - start) / (end - start)
        h *= 0.55 + 0.45 * t
        if pulse and i in pulse:
            h = pulse[i]
        trees.append((x, GROUND - h, h))
        x += random.uniform(step_lo, step_hi) * (1.25 - 0.45 * t)
        i += 1
    return trees


back = row(500, W + 40, 26, 40, 120, 190)
front_raw = row(560, W + 30, 30, 46, 95, 160)

# „pik” w środku lasu: spadek, wysoki szczyt, spadek – jak na wykresie
mid = len(front_raw) // 2 + 3
front = []
for i, (x, top, h) in enumerate(front_raw):
    if i == mid - 1:
        h = 70
    elif i == mid:
        h = 196
    elif i == mid + 1:
        h = 58
    front.append((x, GROUND - h, h))

lantern = front[mid]

back_paths = "".join(f'<path d="{conifer(x, t, h)}"/>' for x, t, h in back)
front_paths = "".join(f'<path d="{conifer(x, t, h)}"/>' for x, t, h in front)

line_pts = [(0, GROUND), (front[0][0] - 60, GROUND)] + [(x, t) for x, t, _ in front]
line = " ".join(f"{x:.1f},{y:.1f}" for x, y in line_pts)

svg = f'''<svg class="forest" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMax slice" aria-hidden="true" focusable="false">
  <g class="forest-back">{back_paths}</g>
  <g class="forest-front">{front_paths}</g>
  <rect class="forest-ground" x="0" y="{GROUND}" width="{W}" height="{H - GROUND}"/>
  <polyline class="forest-line" points="{line}" pathLength="1"/>
  <circle class="forest-glow" cx="{lantern[0]:.1f}" cy="{lantern[1]:.1f}" r="22"/>
  <circle class="forest-lamp" cx="{lantern[0]:.1f}" cy="{lantern[1]:.1f}" r="6"/>
</svg>'''

open("/home/claude/we-site/build/hero-forest.svg", "w").write(svg)
print(len(front), "drzew z przodu,", len(back), "z tyłu; latarnia w", round(lantern[0]), round(lantern[1]))
