// templates/ice/crystal.js
// The crystal of static/nucleus.webp, as static/nucleus.py grows it: the same cells from the same seed.
// `makeWorld(seed)` is one that can go on growing, and `shapes(cell, g)` what to draw of a cell a share
// `g` grown.
function pyRandom(seed) {
  const mt = new Uint32Array(624), mul = (a, b) => Math.imul(a, b) >>> 0;
  let i = 1, at = 624, spare = null;
  mt[0] = 19650218;
  for (let k = 1; k < 624; k++) mt[k] = mul(1812433253, mt[k - 1] ^ (mt[k - 1] >>> 30)) + k;
  for (let k = 624; k; k--) { mt[i] = (mt[i] ^ mul(mt[i - 1] ^ (mt[i - 1] >>> 30), 1664525)) + seed; if (++i >= 624) { mt[0] = mt[623]; i = 1; } }
  for (let k = 623; k; k--) { mt[i] = (mt[i] ^ mul(mt[i - 1] ^ (mt[i - 1] >>> 30), 1566083941)) - i; if (++i >= 624) { mt[0] = mt[623]; i = 1; } }
  mt[0] = 0x80000000;
  const bits = () => {
    if (at >= 624) {
      for (let k = 0; k < 624; k++) { const y = (mt[k] & 0x80000000) | (mt[(k + 1) % 624] & 0x7fffffff); mt[k] = mt[(k + 397) % 624] ^ (y >>> 1) ^ (y & 1 ? 0x9908b0df : 0); }
      at = 0;
    }
    let y = mt[at++]; y ^= y >>> 11; y ^= (y << 7) & 0x9d2c5680; y ^= (y << 15) & 0xefc60000; return (y ^ (y >>> 18)) >>> 0;
  };
  const random = () => ((bits() >>> 5) * 67108864 + (bits() >>> 6)) / 9007199254740992;
  return { random, uniform: (a, b) => a + (b - a) * random(),
    below(n) { const k = 32 - Math.clz32(n); let r; do r = bits() >>> (32 - k); while (r >= n); return r; },
    gauss(mu, s) {
      let z = spare; spare = null;
      if (z === null) { const x = random() * 2 * Math.PI, g = Math.sqrt(-2 * Math.log(1 - random())); z = Math.cos(x) * g; spare = Math.sin(x) * g; }
      return mu + z * s;
    } };
}
const W = 1200, H = 300, SIN = 0.5, COS = 0.866, GROUND = H + 30, QSUM = 0.9, HEIGHT = 1.6, CURL = 0.12, JITTER = 0.3, MIN_R = 5, FLARE = 0.6;
const rad = (d) => d * Math.PI / 180, unit = (k) => [Math.cos(rad(60 * (k % 6))), Math.sin(rad(60 * (k % 6)))];
const project = (x, y, z) => [x, GROUND - COS * z + SIN * y];
const sky = (x) => 45 + 170 * Math.sin(Math.PI * x / W) ** 2 + 14 * Math.sin(x / 41);
const clamp = (lo, hi, v) => Math.min(hi, Math.max(lo, v)), ease = (x) => (x = clamp(0, 1, x), x * x * (3 - 2 * x));

// Where a spiral's shrinking segments converge: a horn.
function horn(k, heading, turn, q) {
  const [u, v] = unit(k), a = q * Math.cos(rad(heading)), b = q * Math.sin(rad(heading));
  const c = 1 - q * Math.cos(rad(turn)), d = -q * Math.sin(rad(turn)), m = c * c + d * d;
  return [u + (a * c + b * d) / m, v + (b * c - a * d) / m];
}
const horns = ({ b, q1, q2 }) => [horn(b + 5, 60 * b + 60, 60, q1), horn(b + 1, 60 * b - 60, -60, q2)];

/** A crystal that can go on growing: its cells, the vapour between them, and how one forms. */
function makeWorld(seed) {
  const rnd = pyRandom(seed), grid = new Map(), w = { rnd, cells: [], unformed: [], n: 0, cam: 0, cap: Infinity, sky, lead: () => 0 };
  for (let i = 0; i < 14; i++) { rnd.random(); rnd.random(); rnd.below(2); rnd.random(); } // nucleus.py's patches, at strength 0
  const cellAt = (x, y) => Math.floor(x / 60) + "," + Math.floor(y / 60);
  w.vapour = (x, y, z, skip) => {
    let crowd = 0;
    for (let i = -2; i < 3; i++) for (let j = -2; j < 3; j++) for (const c of grid.get(cellAt(x + 60 * i, y + 60 * j)) ?? []) {
      const top = c.z + c.h, level = c === skip ? 0 : top >= z ? 1 : top >= z - 20 ? 0.25 : 0;
      if (level) crowd += level * (c.R / 40) ** 2 * Math.exp(-((c.x - x) ** 2 + (c.y - y) ** 2) / 4050);
    }
    return 1 / (1 + crowd / 1.5);
  };
  const reach = (c) => { // its two horns: where, how rich the air, how wide a copy's base
    const ends = horns(c.break), rich = ends.map(([u, v]) => w.vapour(c.x + u * c.R, c.y + v * c.R, c.z + c.h, c)), [ha, hb] = rich;
    const gap = Math.hypot(ends[0][0] - ends[1][0], ends[0][1] - ends[1][1]), lag = Math.max(0.3, Math.min(ha, hb) / Math.max(ha, hb));
    const lead = clamp(0.3, 1, 0.35 + 0.7 * (ha + hb) / 2) * gap / (1 + lag);
    return { ends, rich, sizes: ha >= hb ? [lead, lead * lag] : [lead * lag, lead] };
  };
  /** The copy that would grow now on horn `i` of `c`. */
  w.copy = (c, i, { ends, rich, sizes } = reach(c)) => {
    const r = c.R * sizes[i], flare = clamp(0.3, 0.9, (0.85 - 0.6 * Math.min(rich[i], 1)) * Math.exp(rnd.gauss(0, JITTER)));
    const R = Math.min(w.cap, r / flare);
    return { x: c.x + ends[i][0] * c.R, y: c.y + ends[i][1] * c.R, z: c.z + c.h - 0.5 * HEIGHT * r, R, flare: Math.min(.95, r / R), parent: c, horn: i };
  };
  w.fits = (c) => project(c.x, c.y, c.z + c.h)[1] + w.cam + w.lead(c) >= w.sky(c.x);
  /** `c` takes its shape from the vapour around it now. False if it would cross the skyline. */
  w.form = (c) => {
    if (c.h === undefined) {
      const rich = w.vapour(c.x, c.y, c.z + HEIGHT * c.R);
      if (c.root && !c.sized) c.R *= 0.6 + 0.8 * rich;
      c.h = HEIGHT * c.R * (0.6 + 0.8 * rich) * Math.exp(rnd.gauss(0, JITTER));
    }
    const near = [0, 1, 2, 3, 4, 5].map((k) => w.vapour(c.x + 1.15 * c.R * unit(k)[0], c.y + 1.15 * c.R * unit(k)[1], c.z + c.h));
    const b = near.indexOf(Math.min(...near)), va = near[(b + 5) % 6], vb = near[(b + 1) % 6];
    const q1 = clamp(QSUM / 2 - .15, QSUM / 2 + .15, QSUM * va / (va + vb));
    c.break = { b, q1, q2: QSUM - q1, from: rnd.uniform(.05, .85) };
    const at = reach(c);
    c.terraces = [];
    for (let d = 0; d < 0.6 * c.h;) { d += rnd.random() > .12 ? rnd.uniform(1.2, 2.4) : rnd.uniform(3.5, 6); c.terraces.push(d); }
    c.children = [];
    if (!w.fits(c)) return false;
    const key = c.key = cellAt(c.x, c.y); grid.has(key) ? grid.get(key).push(c) : grid.set(key, [c]);
    c.far = COS * c.y + SIN * (c.z + c.h / 2); c.lift = w.cam / COS; w.cells.push(c);
    c.children = [0, 1].map((i) => w.copy(c, i, at)).filter((k) => k.R >= MIN_R);
    return true;
  };
  w.remove = (c) => {
    const list = grid.get(c.key); list.splice(list.indexOf(c), 1);
    w.cells.splice(w.cells.indexOf(c), 1); c.gone = true;
  };
  w.nucleus = (x) => ({ x, R: Math.min(110, 38 * Math.exp(rnd.gauss(0, 0.25))), y: rnd.uniform(-160, 160), z: rnd.uniform(-120, -30) + w.cam / COS, flare: FLARE, root: true });
  // The opening crystal, as nucleus.py grows it: lowest first.
  const waiting = [];
  for (let i = 0; i < 90; i++) waiting.push(Object.assign(w.nucleus(i < 25 ? W * rnd.random() : W * rnd.random() ** 1.6), { n: w.n++ }));
  while (waiting.length && w.cells.length < 4000) {
    let low = 0;
    waiting.forEach((c, i) => { const o = waiting[low]; if (c.z < o.z || (c.z === o.z && c.n < o.n)) low = i; });
    const c = waiting.splice(low, 1)[0];
    if (!w.form(c)) { w.unformed.push(c); continue; }
    for (const k of c.children) { k.n = w.n++; waiting.push(k); }
  }
  return w;
}

// A layer's outline, its break a share `o` open: the lost corner's two edges draw back as they curl.
const WHOLE = { pts: [0, 1, 2, 3, 4, 5].map(unit), gap: -1 };
function outline({ b, q1, q2 }, o) {
  if (o <= 0) return WHOLE;
  const spiral = (k, h, turn, q) => {
    let [u, v] = unit(k); const pts = [];
    for (let L = q, first = true; L > CURL; L *= q, h += turn, first = false) { const l = first ? 1 + (q - 1) * o : L * o; u += l * Math.cos(rad(h)); v += l * Math.sin(rad(h)); pts.push([u, v]); }
    return pts;
  };
  const pts = [1, 2, 3, 4, 5].map((i) => unit(b + i)).concat(spiral(b + 5, 60 * b + 60, 60, q1));
  return { pts: pts.concat(spiral(b + 1, 60 * b - 60, -60, q2).reverse()), gap: pts.length - 1 };
}
const LIGHT = [-0.55, 0.45, 0.7].map((v) => v / Math.hypot(0.55, 0.45, 0.7));
const P = ([x, y]) => x.toFixed(1) + " " + y.toFixed(1), closed = (pts) => "M" + pts.map(P).join("L") + "Z";
const open = (pts, gap) => gap < 0 ? closed(pts) : "M" + pts.slice(gap + 1).concat(pts.slice(0, gap + 1)).map(P).join("L");
const ICE = "#e6f1f7";

/** What to draw of `c`, a share `g` grown, back to front: {d, fill | stroke, a(lpha), w(idth)}. */
function shapes(c, g = 1) {
  const out = [], seed = g >= 1 ? 1 : 0.15 + 0.85 * ease(g / .15), { from } = c.break;
  const rb = c.R * c.flare * seed, wide = (t) => rb + (c.R - c.R * c.flare) * seed * t ** .8, rt = wide(g), h = c.h * g, zt = c.z + h;
  const gone = outline(c.break, g >= 1 ? 1 : ease((g - from) / Math.min(.3, 1 - from)));
  const light = Math.min(1.1, 0.65 + 0.45 * Math.min(1, (zt - (c.lift ?? 0) + 100) / (H + 200))) * (1 + 0.6 * (1 - Math.min(1, rt / 40)));
  const ring = (pts, r, z) => pts.map(([u, v]) => project(c.x + u * r, c.y + v * r, z));
  const lit = ([u1, v1], [u2, v2]) => {
    let nx = v2 - v1, ny = u1 - u2; const L = Math.hypot(nx, ny); if (L < 1e-9) return null;
    nx /= L; ny /= L; if (nx * (u1 + u2) + ny * (v1 + v2) < 0) { nx = -nx; ny = -ny; }
    return { front: ny > 1e-9, lit: Math.max(0, nx * LIGHT[0] + ny * LIGHT[1] + 0.25 * LIGHT[2]) };
  };
  const top = gone.pts, low = ring(top, rb, c.z), rim = ring(top, rt, zt), walls = [];
  top.forEach((p, i) => {
    if (i === gone.gap) return;
    const j = (i + 1) % top.length, f = lit(p, top[j]); if (!f) return;
    const s = { d: closed([low[i], low[j], rim[j], rim[i]]), fill: ICE, a: (f.front ? .10 + .42 * f.lit : .04 + .10 * f.lit) * light };
    f.front ? walls.push(s) : out.push(s);
  });
  out.push({ d: closed(rim), fill: "#05080b", a: .72 });
  const deep = Math.max(c.terraces.at(-1) ?? 1, 1) * g;
  let d = ""; for (const t of c.terraces) if (t <= deep) d += open(ring(top, rt * (0.88 - 0.6 * t / deep), zt - t), gone.gap);
  out.push({ d, stroke: ICE, a: Math.min(1, .5 * light), w: .5 }, ...walls);
  const n = Math.max(4, Math.floor(c.h * COS / 3)), ridges = new Map(); let under = "";
  for (let i = 1; i < n && i / n < g; i++) {
    const t = i / n, o = from <= t ? gone : WHOLE, r = wide(t), pts = ring(o.pts, r, c.z + c.h * t);
    o.pts.forEach((p, j) => {
      const q = o.pts[(j + 1) % o.pts.length];
      if (j === o.gap || Math.hypot(q[0] - p[0], q[1] - p[1]) * r < .3) return;
      const f = lit(p, q), a = pts[j], b = pts[(j + 1) % pts.length]; if (!f) return;
      const op = Math.round((f.front ? .30 + .6 * f.lit : .08 + .12 * f.lit) * light * 10) / 10;
      ridges.set(op, (ridges.get(op) ?? "") + "M" + P(a) + "L" + P(b));
      if (f.front) under += "M" + P([a[0], a[1] + 1.1]) + "L" + P([b[0], b[1] + 1.1]);
    });
  }
  out.push({ d: under, stroke: "#000", a: .35, w: .7 });
  for (const [a, d] of [...ridges].sort((x, y) => x[0] - y[0])) out.push({ d, stroke: ICE, a, w: .8 });
  const inner = ring(top, Math.max(0, rt - Math.max(1.5, 0.07 * rt)), zt);
  // The band stops at the break rather than crossing it.
  const band = gone.gap < 0 ? closed(rim) + closed(inner) : open(rim, gone.gap) + "L" + open(inner, gone.gap).slice(1).split("L").reverse().join("L") + "Z";
  out.push({ d: band, fill: ICE, a: .45 * light, evenodd: true });
  out.push({ d: open(rim, gone.gap) + open(inner, gone.gap), stroke: "#f8fcfe", a: .92 * light, w: 1.1 });
  return out;
}

export { clamp, ease, H, HEIGHT, makeWorld, project, shapes, W };
