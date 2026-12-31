# static/nucleus.py
# nucleation's banner: three seeds, each ordering the points around it into a sunflower (Vogel's
# phyllotaxis: each point at the golden angle from the last, at a radius growing with its square root),
# loosening into scattered points past an uneven edge. A few of each sunflower's spiral arms (its
# parastichies, every 21st or 34th point) are tinted, so the spirals show as streaks.
# Seeded, so a rerun writes the same file. Usage: python3 nucleus.py OUT.svg
import math, random, sys
W, H = 1200, 300
INK, BLUE, RUST, PAPER = "#1f2328", "#3d6a8a", "#b4532a", "#faf8f4"
STREAKS = ["#b4532a", "#c98a2e", "#3d8a7a", "#6a5a9a"]  # rust, amber, teal, violet
GOLDEN = math.pi * (3 - math.sqrt(5))
# x, y, ordered radius, spacing, turn, skew (x stretch), lobes (edge unevenness), streak arms {family: [arms]}
SEEDS = [
    (840, 132, 168, 7.0, 0.0, 1.12, (0.16, 3, 0.4), {21: [2, 9, 15], 34: [5, 22]}),
    (285, 214, 78, 5.4, 1.3, 0.92, (0.22, 2, 1.7), {21: [4, 13], 34: [27]}),
    (585, 236, 32, 4.2, 2.1, 1.0, (0.30, 3, 0.9), {13: [6]}),
]
rnd = random.Random(23)
dots, top = [], []
for i, (sx, sy, R, c, turn, skew, (amp, k, phase), arms) in enumerate(SEEDS):
    streak = {(fam, a): STREAKS[(i + j) % len(STREAKS)] for j, (fam, lst) in enumerate(sorted(arms.items())) for a in lst}
    for n in range(1, int((R / c) ** 2 * 3.0)):
        r, a = c * math.sqrt(n), n * GOLDEN + turn
        edge = R * (1 + amp * math.sin(k * a + phase))  # a lobed rim, not a circle
        loose = max(0.0, (r - edge) / (R * .9))
        o = max(0.0, 1 - loose) ** 1.5
        j = loose * c * 2.4
        x = sx + skew * r * math.cos(a) + rnd.gauss(0, j)
        y = sy + r * math.sin(a) + rnd.gauss(0, j)
        if not (-4 < x < W + 4 and -4 < y < H + 4) or (o < .05 and rnd.random() < .5): continue
        size = (0.9 + 1.9 * o) * (0.75 + 0.25 * min(1, r / R))
        hue = next((col for (fam, arm), col in streak.items() if n % fam == arm), None)
        if hue and o > .15:
            top.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{size * 1.1:.1f}" fill="{hue}" opacity="{.35 + .6 * o:.2f}"/>')
        else:
            dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{size:.1f}" fill="{INK if o > .8 else BLUE}" opacity="{.22 + .6 * o:.2f}"/>')
for _ in range(240):  # the uncrystallized field between them, thicker toward the left
    x = W * rnd.random() ** 1.25
    dots.append(f'<circle cx="{x:.0f}" cy="{rnd.uniform(0, H):.0f}" r="{rnd.uniform(.7, 1.5):.1f}" fill="{BLUE}" opacity=".22"/>')
seeds = "".join(f'<circle cx="{s[0]}" cy="{s[1]}" r="{(4.5, 3.2, 2.4)[i]}" fill="{RUST}"/>' for i, s in enumerate(SEEDS))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">'
       f'<title id="t">Scattered points settling into sunflower spirals around three seeds</title>'
       f'<rect width="{W}" height="{H}" fill="{PAPER}"/>{"".join(dots)}{"".join(top)}{seeds}</svg>\n')
open(sys.argv[1], "w").write(svg)
print(sys.argv[1], len(svg), "bytes,", len(dots) + len(top), "points,", len(top), "tinted")
