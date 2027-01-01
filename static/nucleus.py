# static/nucleus.py
# nucleation's banner: hexagonal ice cups grown from cups, after the photograph the site first opened on.
#
# The cell. A crystal cell is a hollow hexagonal cup, its walls stacked plates. Its rim breaks once: one
# side is lost from part way up, and the two ends of the lost side curl inward as hexagonal spirals
# turning opposite ways, each segment after a 60-degree turn shorter than the last (the two ratios
# summing to QSUM), the spirals' cores the horns. Every cell shares one lattice orientation, as one
# crystal does.
#
# The growth (after Nelson and Swanson, "Lateral facet growth of ice and snow", ACP 2019, appendix B).
# Crystals compete for vapour: a point is starved by crystals whose tops stand at or above it nearby, so
# the frontier of the mass is rich and a crowded hollow is starved. A cell's rim breaks at its most
# starved corner; the spiral heading into richer vapour is the longer; a copy grows on each horn, its
# base filling the gap between the horns in proportion to the vapour there and its top widening the
# richer that vapour is. Cells grow lowest first, each against what has grown already, and stop at a
# skyline (`sky`). Heights and flares carry a little per-cell noise (JITTER); nuclei vary in size.
#
# The view: an orthographic camera looking down 30 degrees, light from the upper left. Seeded: a rerun
# writes the same file; the banner is seed 33. Usage: python3 nucleus.py OUT.svg [seed]
# static/nucleus.webp is OUT.svg rendered at twice its size (2400 x 600) by a headless browser.
import math, random, sys

W, H = 1200, 300
SIN_E, COS_E = 0.5, 0.866
GROUND = H + 30
QSUM = 0.9             # a break's two spiral ratios sum to this: smaller ratios end the spirals sooner, so the horns stand further apart (0.70 R at 0.9, 0.45 R at 1.115)
LOW_NUCLEI = 25                  # extra nuclei along the bottom of the mass, where it crowds
HEIGHT = 1.6           # a cell's height, as a share of its radius
CURL = 0.12            # a spiral stops when its segments get shorter than this share of the rim
NUCLEI = 65           # crystals in the frame
MIN_R = 5.0            # copies smaller than this are not drawn: below it they read as lace, not ice
FLARE = 0.6            # a cell's base, as a share of its top: it widens as it rises, as the photograph's do
ICE = "#e6f1f7"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
rnd = random.Random(int(args[1]) if len(args) > 1 else 33)
def project(x, y, z): return x, GROUND - COS_E * z + SIN_E * y

def outline(broken):
    """A layer's outline in its own plane, for a rim of radius 1, as a closed loop: the hexagon with each
    broken corner b replaced by two spirals, from the corners either side of it, turning opposite ways,
    each segment after a 60-degree turn shorter than the last by that spiral's ratio. Breaks never share
    an edge, so a rim has at most three. Returns (points, the indices of the horns (the spirals' cores),
    and the indices i whose segment to i + 1 crosses a notch, which is not drawn)."""
    vert = lambda k: (math.cos(math.radians(60 * (k % 6))), math.sin(math.radians(60 * (k % 6))))
    breaks = {b % 6: (q1, q2) for b, q1, q2 in broken}
    def spiral(k, heading, turn, q):
        pts, (u, v), L, h = [], vert(k), q, heading
        while L > CURL:
            u, v = u + L * math.cos(math.radians(h)), v + L * math.sin(math.radians(h))
            pts.append((u, v)); L *= q; h += turn
        return pts
    start = next(k for k in range(6) if k not in breaks)  # begin at a corner that stands
    pts, cores, gaps = [], [], set()
    for k in range(start, start + 6):
        if k % 6 not in breaks:
            pts.append(vert(k)); continue
        q1, q2 = breaks[k % 6]
        a = spiral(k - 1, 60 * k + 60, 60, q1)       # from the corner before, along the edge toward k
        c = spiral(k + 1, 60 * k - 60, -60, q2)      # from the corner after, back along its edge
        pts += a; cores.append(len(pts) - 1); gaps.add(len(pts) - 1)
        pts += c[::-1]; cores.append(len(pts) - len(c))
    return pts, cores, gaps

def horns(broken):
    """A rim's horns in its own plane, for a rim of radius 1: the spirals' cores, two to each break."""
    pts, cores, _ = outline(broken)
    return [pts[i] for i in cores]

def spath(pts, gaps):
    """A closed outline as a stroke that leaves out the segments crossing a notch."""
    d, pen = [], False
    n = len(pts)
    for i in range(n + 1):
        x, y = pts[i % n]
        d.append(("L" if pen else "M") + f"{x:.1f} {y:.1f}")
        pen = (i % n) not in gaps
    return "".join(d)


def true_cores(broken):
    """Each break's two horns, exactly: the points its spirals' shrinking segments converge to, in the
    plane of a rim of radius 1. (The drawn spiral stops at CURL, short of these.)"""
    import cmath
    vert = lambda k: cmath.exp(1j * math.radians(60 * (k % 6)))
    out = []
    for b, q1, q2 in broken:
        a = vert(b - 1) + q1 * cmath.exp(1j * math.radians(60 * b + 60)) / (1 - q1 * cmath.exp(1j * math.radians(60)))
        c = vert(b + 1) + q2 * cmath.exp(1j * math.radians(60 * b - 60)) / (1 - q2 * cmath.exp(1j * math.radians(-60)))
        out += [(a.real, a.imag), (c.real, c.imag)]
    return out

def unit(k): return math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))

def rim_width(R): return max(1.5, 0.07 * R)   # the rim band's width, as drawn
MARGIN = 0.04          # how far inside the rim's inner edge a copy stands, as a share of the parent

class Cell:
    """One crystal cell: centre (x, y), base height z, top radius R. Its height, break, spiral ratios and
    copies are chosen when it grows (`grow`), from the vapour around it at that moment."""
    def __init__(self, x, y, z, R, depth):
        self.x, self.y, self.z, self.R, self.depth = x, y, z, R, depth
        self.flare = FLARE
        self.h = HEIGHT * R
        self.breaks, self.horn_sizes, self.horn_vapour, self.children = [], [], [], []
        self.terraces = []
    def slice(self, t):
        """The outline a share t up the cell: the breaks that have opened by then."""
        return outline([(b, q1, q2) for b, q1, q2, tb in self.breaks if tb <= t])
    def images(self):
        """Its copies: one on each horn of its break, sized from the vapour there, its base sunk halfway
        into the hollow."""
        for (u, v), size, hv in zip(true_cores([(b, q1, q2) for b, q1, q2, _ in self.breaks]), self.horn_sizes, self.horn_vapour):
            r = self.R * size                   # its base, which fits the gap between the horns
            flare = min(0.9, max(0.3, (0.85 - 0.6 * min(hv, 1.0)) * math.exp(rnd.gauss(0, JITTER))))  # widens into rich vapour
            child = Cell(self.x + u * self.R, self.y + v * self.R, self.z + self.h - 0.5 * HEIGHT * r, r / flare, self.depth + 1)
            child.flare = flare
            yield child

# The vapour field. Crystals compete for vapour: a point is starved by crystals whose tops stand at or
# above it nearby (they take the vapour first and shield it); crystals below it do not compete. So the
# frontier of the mass is rich wherever it is, and a crowded hollow is starved.
# vapour = PATCH(x, y) / (1 + crowd / C0), PATCH a smooth random field of richer and poorer air.
SIGMA, C0, GRID_V = 45.0, 1.5, 60.0
PATCH_AMP, PATCH_N, PATCH_SIZE = 0.0, 14, 140.0
placed = {}                    # spatial grid of the cells grown so far
patches = [(rnd.uniform(0, W), rnd.uniform(-200, 200), rnd.choice((-1, 1)) * rnd.uniform(.5, 1)) for _ in range(PATCH_N)]

def patch(x, y):
    return max(0.2, 1 + PATCH_AMP * sum(a * math.exp(-((x - px) ** 2 + (y - py) ** 2) / (2 * PATCH_SIZE ** 2)) for px, py, a in patches))

def place(c):
    placed.setdefault((int(c.x // GRID_V), int(c.y // GRID_V)), []).append(c)

def vapour(x, y, z):
    crowd = 0.0
    gx, gy = int(x // GRID_V), int(y // GRID_V)
    for i in (-2, -1, 0, 1, 2):
        for j in (-2, -1, 0, 1, 2):
            for c in placed.get((gx + i, gy + j), ()):
                top = c.z + c.h
                level = 1.0 if top >= z else (0.25 if top >= z - 20 else 0.0)
                if level:
                    d2 = (c.x - x) ** 2 + (c.y - y) ** 2
                    crowd += level * (c.R / 40.0) ** 2 * math.exp(-d2 / (2 * SIGMA * SIGMA))
    return patch(x, y) / (1 + crowd / C0)

def grow(c, root=False):
    """Make a cell's choices from the vapour around it now: a nucleus is larger where vapour is rich; a
    cell grows taller where it is; its rim breaks at the corner facing the least vapour; of the two
    spirals, the one heading into richer vapour is the longer; its copies fill the gap between the horns
    in proportion to the vapour there, the richer horn leading."""
    v_top = vapour(c.x, c.y, c.z + c.h)
    if root: c.R *= 0.6 + 0.8 * v_top
    c.h = HEIGHT * c.R * (0.6 + 0.8 * v_top) * math.exp(rnd.gauss(0, JITTER))
    ztop = c.z + c.h
    at = lambda k, s=1.15: vapour(c.x + s * c.R * math.cos(math.radians(60 * k)), c.y + s * c.R * math.sin(math.radians(60 * k)), ztop)
    corner_v = [at(k) for k in range(6)]
    b = min(range(6), key=lambda k: corner_v[k])
    c.corner_vapour = corner_v
    va, vb = corner_v[(b - 1) % 6], corner_v[(b + 1) % 6]
    q1 = min(QSUM / 2 + .15, max(QSUM / 2 - .15, QSUM * va / (va + vb)))
    c.breaks = [(b, q1, QSUM - q1, rnd.uniform(.05, .85))]
    (ax, ay), (cx_, cy_) = true_cores([(b, q1, QSUM - q1)])
    gap = math.hypot(ax - cx_, ay - cy_)
    ha, hb = vapour(c.x + ax * c.R, c.y + ay * c.R, ztop), vapour(c.x + cx_ * c.R, c.y + cy_ * c.R, ztop)
    fill = min(1.0, max(0.3, 0.35 + 0.7 * (ha + hb) / 2))
    lag = max(0.3, min(ha, hb) / max(ha, hb))
    lead = fill * gap / (1 + lag)
    c.horn_sizes = [lead, lead * lag] if ha >= hb else [lead * lag, lead]
    c.horn_vapour = [ha, hb]
    steps, d = [], 0.0                           # the hollow's terraces: irregular, with the odd wide step
    while d < 0.6 * c.h:
        d += rnd.uniform(1.2, 2.4) if rnd.random() > .12 else rnd.uniform(3.5, 6.0)
        steps.append(d)
    c.terraces = steps

def grow_all(roots):
    """Grow every cell, lowest first, so each measures its vapour against what has already grown."""
    import heapq
    heap = [(r.z, i, r, True) for i, r in enumerate(roots)]
    heapq.heapify(heap)
    n, cells = len(roots), []
    while heap and len(cells) < MAX_CELLS:
        _, _, c, is_root = heapq.heappop(heap)
        grow(c, root=is_root)
        if project(c.x, c.y, c.z + c.h)[1] < sky(c.x): continue   # it would cross the skyline: it never forms
        place(c); cells.append(c)
        c.children = [k for k in c.images() if k.R >= MIN_R]
        for k in c.children:
            n += 1; heapq.heappush(heap, (k.z, n, k, False))
    if len(cells) >= MAX_CELLS: print(f"stopped at the cap of {MAX_CELLS} cells", file=sys.stderr)
    return cells

MAX_CELLS = 4000
def sky(x): return 45 + 170 * math.sin(math.pi * x / W) ** 2 + 14 * math.sin(x / 41)   # the skyline growth stops at, in screen y: by default the frame's top
JITTER = 0.3           # per-cell log-normal noise on height and flare
def inside(px, py, poly):
    hit = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > py) != (y2 > py) and px < x1 + (py - y1) * (x2 - x1) / (y2 - y1): hit = not hit
    return hit

# Nuclei form on the ground; where vapour is rich they grow larger. Height and large crystals come from
# growth into rich vapour, not from where nuclei start.
GROUND_Z = (-120, -30)
SIZE_SPREAD = 0.25      # log-normal spread of nucleus sizes (0: uniform 25-55)
roots = []
for i in range(NUCLEI + LOW_NUCLEI):
    x = W * rnd.random() if i < LOW_NUCLEI else W * rnd.random() ** 1.6
    R0 = min(110.0, 38.0 * math.exp(rnd.gauss(0, SIZE_SPREAD))) if SIZE_SPREAD else rnd.uniform(25, 55)
    roots.append(Cell(x, rnd.uniform(-160, 160), rnd.uniform(*GROUND_Z), R0, 0))
cells = grow_all(roots)
for r in roots: assert GROUND_Z[0] <= r.z <= GROUND_Z[1], "a nucleus in the air"
# The check: each break opened at its cell's lowest-vapour corner, as measured when the cell grew.
for c in cells:
    assert c.breaks[0][0] == min(range(6), key=lambda k: c.corner_vapour[k]), "a break not on the starved side"
assert all(project(c.x, c.y, c.z + c.h)[1] >= sky(c.x) - 1e-9 for c in cells), "a cell above the skyline"
print(f"{len(roots)} nuclei on the ground; {len(cells)} cells", file=sys.stderr)

# The check: each copy on one of its parent's horns, siblings' bases clear of each other.
bad = 0
def check(c):
    """Each copy is centred on one of its parent's horns: a core of its parent's top outline."""
    global bad
    horns_ = [(c.x + u * c.R, c.y + v * c.R) for u, v in true_cores([(b, q1, q2) for b, q1, q2, _ in c.breaks])]
    for child in c.children:
        if min(math.dist((child.x, child.y), h) for h in horns_) > 1e-6: bad += 1
    for i, a in enumerate(c.children):
        for b2 in c.children[i + 1:]:
            if math.dist((a.x, a.y), (b2.x, b2.y)) < a.R * a.flare + b2.R * b2.flare - 1e-6: bad += 1   # siblings' bases overlapping
for c in cells: check(c)
print(f"{len(cells)} cells, {bad} copies off their parent's horns or overlapping a sibling", file=sys.stderr)
assert not bad

def path(pts, close=False): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")

LIGHT = (lambda v: tuple(x / math.sqrt(sum(y * y for y in v)) for x in v))((-0.55, 0.45, 0.7))  # from the upper left, toward the viewer
VIEW = (0.0, COS_E, SIN_E)

def draw(c):
    """A cell: its walls as faces lit by LIGHT, back ones dim through the ice; its hollow dark with
    terraces; the layers' striations; the rim."""
    out = []
    n = max(4, int(c.h * COS_E / 3.0))
    light = min(1.1, 0.65 + 0.45 * min(1.0, (c.z + c.h + 100) / (H + 200)))
    light *= 1 + 0.6 * (1 - min(1.0, c.R / 40))   # small prisms catch the light: the photograph's brightest details
    rb, rt = c.R * c.flare, c.R
    top_pts, cores, gaps = c.slice(1.0)
    m = len(top_pts)
    back, front = [], []
    for i in range(m):
        if i in gaps: continue                    # a notch: no wall across it
        (u1, v1), (u2, v2) = top_pts[i], top_pts[(i + 1) % m]
        du, dv = u2 - u1, v2 - v1
        L = math.hypot(du, dv)
        if L < 1e-9: continue
        nx, ny = dv / L, -du / L                  # the wall's outward horizontal normal
        if nx * (u1 + u2) + ny * (v1 + v2) < 0: nx, ny = -nx, -ny
        quad = [project(c.x + u1 * rb, c.y + v1 * rb, c.z), project(c.x + u2 * rb, c.y + v2 * rb, c.z),
                project(c.x + u2 * rt, c.y + v2 * rt, c.z + c.h), project(c.x + u1 * rt, c.y + v1 * rt, c.z + c.h)]
        lit = max(0.0, nx * LIGHT[0] + ny * LIGHT[1] + 0.25 * LIGHT[2])
        facing = nx * VIEW[0] + ny * VIEW[1]
        if facing > 0:
            front.append(f'<path d="{path(quad, True)}" fill="{ICE}" fill-opacity="{(.10 + .42 * lit) * light:.3f}"/>')
        else:
            back.append(f'<path d="{path(quad, True)}" fill="{ICE}" fill-opacity="{(.04 + .10 * lit) * light:.3f}"/>')
    out += back
    rim = [project(c.x + u * rt, c.y + v * rt, c.z + c.h) for u, v in top_pts]
    out.append(f'<path d="{path(rim, True)}" fill="#05080b" fill-opacity=".72"/>')
    deep = max(c.terraces[-1], 1.0) if c.terraces else 1.0   # the hollow's terraces, irregular as grown
    terr = "".join(spath([project(c.x + u * c.R * (0.88 - 0.6 * d / deep), c.y + v * c.R * (0.88 - 0.6 * d / deep), c.z + c.h - d)
                          for u, v in top_pts], gaps) for d in c.terraces)
    out.append(f'<path d="{terr}" stroke="{ICE}" stroke-opacity="{min(1, .5 * light):.2f}" stroke-width=".5" fill="none"/>')
    out += front
    # The wall's plates: each layer's outer edge is a ridge, bright where it faces the light, with a dark
    # line just under each front edge, where the plate overhangs the smaller one below.
    ridges, shadows = {}, []
    for i in range(1, n):
        t = i / n
        pts, _, g = c.slice(t)
        z = c.z + c.h * t
        rr = c.R * (c.flare + (1 - c.flare) * t ** 0.8)
        P = [(c.x + u * rr, c.y + v * rr) for u, v in pts]
        for j in range(len(P)):
            if j in g: continue
            (ax, ay), (bx, by) = P[j], P[(j + 1) % len(P)]
            L = math.hypot(bx - ax, by - ay)
            if L < .3: continue
            nx, ny = (by - ay) / L, -(bx - ax) / L
            if nx * ((ax + bx) / 2 - c.x) + ny * ((ay + by) / 2 - c.y) < 0: nx, ny = -nx, -ny
            lit = max(0.0, nx * LIGHT[0] + ny * LIGHT[1] + 0.25 * LIGHT[2])
            a, b = project(ax, ay, z), project(bx, by, z)
            seg = f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}"
            front = ny > 0
            op = round(((.30 + .6 * lit) if front else (.08 + .12 * lit)) * light, 1)
            ridges.setdefault(op, []).append(seg)
            if front: shadows.append(f"M{a[0]:.1f} {a[1] + 1.1:.1f}L{b[0]:.1f} {b[1] + 1.1:.1f}")
    out.append(f'<path d="{"".join(shadows)}" stroke="#000" stroke-opacity=".35" stroke-width=".7" fill="none"/>')
    out += [f'<path d="{"".join(v)}" stroke="{ICE}" stroke-opacity="{k}" stroke-width=".8" fill="none"/>' for k, v in sorted(ridges.items())]
    # The rim: the top plate has thickness, a light band between an outer and an inner edge.
    inset = rim_width(c.R) / c.R
    inner = [project(c.x + u * rt * (1 - inset), c.y + v * rt * (1 - inset), c.z + c.h) for u, v in top_pts]
    out.append(f'<path d="{path(rim, True)}{path(inner[::-1], True)}" fill="{ICE}" fill-opacity="{.45 * light:.2f}" fill-rule="evenodd"/>')
    out.append(f'<path d="{spath(rim, gaps)}{spath(inner, gaps)}" fill="none" stroke="#f8fcfe" stroke-opacity="{.92 * light:.2f}" stroke-width="1.1"/>')
    return "".join(out)

vd = (0.0, COS_E, SIN_E)
# Painter's order along the camera's line of sight: farthest first.
body = [draw(c) for c in sorted(cells, key=lambda c: COS_E * c.y + SIN_E * (c.z + c.h / 2))
        if project(c.x, c.y, c.z + c.h)[1] - c.R < H + 10 and -200 < c.x < W + 200]
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">'
       '<title id="t">A crystal of hexagonal ice, each part breaking into smaller copies of itself</title>'
       '<defs><radialGradient id="g" cx=".3" cy=".85" r=".95"><stop offset="0" stop-color="#11171c"/><stop offset="1" stop-color="#020304"/></radialGradient></defs>'
       f'<rect width="{W}" height="{H}" fill="url(#g)"/>{"".join(body)}</svg>\n')
open(args[0], "w").write(svg)
print(args[0], len(svg), "bytes", file=sys.stderr)
