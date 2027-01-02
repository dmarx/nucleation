// templates/ice/life.js
// The crystal growing, from bare ground on without end: `begin(seed)`, then `step(s, dt)` moves it on.
// One rate holds throughout: a cup takes RATE * (.5 + .16 sqrt(height)) seconds, in the opening and ever
// after, and the camera rises at RISE, about what the crystal's top does, once the ice has come up to it.
import { clamp, ease, H, HEIGHT, makeWorld, project, W } from "./crystal.js";

const RATE = 0.42, RISE = 32, LINE = 3, WIDEST = 70; // LINE: how many copies deep a line goes before it ends
// full: how closely the crystal follows the skyline; open: how deep the valley is; wander: how far it strays.
const SET = { full: .8, open: 170, wander: .6 };
const span = (c) => RATE * (0.5 + 0.16 * Math.sqrt(c.h));
const soon = (most) => RATE * most * Math.random();

function begin(seed) {
  const w = makeWorld(seed), s = { w, t: 0, v: 0, here: 0, buds: [], look: 0 }, held = new Set(w.cells);
  const time = (c, t) => { c.start = t; c.dur = span(c); c.g = 0; for (const k of c.children) if (held.has(k)) time(k, t + c.dur * .97 + soon(.25)); };
  for (const c of w.cells) if (c.root) time(c, RATE * (Math.random() * 2.2) ** 1.15);
  // What the skyline kept out of the opening grows as soon as the climb makes room for it.
  for (const c of w.unformed) if (!c.root) s.buds.push({ c, at: c.parent.start + c.parent.dur });
  w.cap = WIDEST; w.sky = (x) => valley(s, x);
  w.lead = (c) => s.v * span(c); // the skyline rises while a cup grows: it may start that much early
  w.cells.sort((a, b) => a.far - b.far);
  return s;
}

/** The skyline now. The valley strays left and right and its ridges shift as the crystal climbs. */
function valley(s, x) {
  const on = ease(s.w.cam / 300), far = s.w.cam / 100 * SET.wander, u = clamp(0, 1, x / W);
  const lean = Math.exp(.55 * SET.wander * on * Math.sin(far * .5)), depth = 170 + (SET.open - 170) * on;
  return 45 + depth * Math.sin(Math.PI * u ** lean) ** 2 + 14 * Math.sin(x / 41 + on * far);
}

function step(s, dt) {
  const { w } = s; s.t += dt;
  for (const c of w.cells) if (c.g < 1) {
    const x = (s.t - c.start) / c.dur; c.g = x >= 1 ? 1 : x <= 0 ? 0 : 1 - (1 - x) ** 1.6;
    if (c.g === 1 && c.late && (c.gen ?? 0) < LINE) for (const k of c.children) s.buds.push({ c: k, at: s.t + soon(.25) });
  }
  // The camera sets off as the ice reaches the skyline, and never slows again.
  s.v = Math.min(RISE, Math.max(s.v, Math.min(s.v + dt * RISE / 1.5, RISE * ease((s.here - .2) / .5)))); w.cam += dt * s.v;
  for (const c of [...w.cells]) if (c.g === 1 && project(c.x, c.y, c.z + c.h)[1] + w.cam - c.R * .45 > H + 4) w.remove(c);
  if (s.t >= s.look) { s.look = s.t + .1; fill(s); }
  s.buds = s.buds.filter((b) => b.at > s.t || waits(s, b.c));
}

/** Bud `c` grows now, or is given up (false); true if it has still to wait for room under the skyline. */
function waits(s, c) {
  const { w } = s;
  if (c.parent?.gone && !c.root || c.x < -120 || c.x > W + 120 || Math.abs(c.y) > 190) return false;
  if (c.h !== undefined && !w.fits(c)) return true;
  const crowd = (o) => o !== c.parent && Math.hypot(o.x - c.x, o.y - c.y) < .55 * Math.max(o.R, c.R) && Math.abs(o.z + o.h - c.z - HEIGHT * c.R) < .7 * c.R;
  if (!c.root && (c.R < 7 || w.cells.some(crowd))) return false;
  if (!w.form(c)) return true;
  if (c.parent) c.gen = (c.parent.gen ?? 0) + 1;
  c.start = s.t; c.dur = span(c); c.g = 0; c.late = true;
  w.cells.sort((a, b) => a.far - b.far);
  return false;
}

// Where the crystal has fallen behind the skyline, a fresh wide cup starts: in the hollow of one that
// stands nearby, leaning toward the gap, or from below the frame if none does.
function fill(s) {
  const { w } = s, level = (c) => project(c.x, c.y, c.z + c.h * c.g)[1] + w.cam; let here = 0;
  for (let x = 20; x < W; x += 40) {
    const by = w.cells.filter((c) => c.g > 0 && Math.abs(c.x - x) < 90), sky = w.sky(x);
    const top = Math.min(H + 60, ...by.filter((c) => Math.abs(c.x - x) < c.R * .8).map(level));
    if (top - sky < 60) here++;
    if (!s.v || top - sky < 120 - 90 * SET.full || s.buds.some((b) => b.fresh && Math.abs(b.c.x - x) < 50)) continue;
    if (by.some((c) => c.fresh && c.g < 1 && Math.abs(c.x - x) < 50)) continue; // one is on its way
    const hosts = by.filter((c) => c.g === 1 && !c.host && c.R > 16 && Math.abs(c.x - x) < c.R + 25 && level(c) > sky + 25 && level(c) < H + 20);
    hosts.sort((a, b) => level(a) - level(b));
    const on = hosts[Math.floor(hosts.length * .4 * Math.random())]; let c;
    if (on) {
      const R = clamp(18, 80, 46 * Math.exp(w.rnd.gauss(0, .3))), flare = clamp(.3, .65, on.R * .6 / R), lean = clamp(-.45, .45, (x - on.x) / on.R);
      c = { x: on.x + lean * on.R, y: on.y * .9, z: on.z + on.h * .6, R, flare }; on.host = true;
    } else if (top > H - 40) c = Object.assign(w.nucleus(x + w.rnd.uniform(-20, 20)), { R: 46 * Math.exp(w.rnd.gauss(0, .25)) });
    else continue;
    Object.assign(c, { root: true, sized: true, gen: 0, fresh: true }); s.buds.push({ c, at: s.t + soon(.5), fresh: true });
  }
  s.here = here / 30;
}

export { begin, step };
