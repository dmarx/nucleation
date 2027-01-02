// templates/ice/draw.js
// Draws life.js's crystal on a canvas, frame by frame: play, pause, and stop for good. Nothing is drawn
// while the canvas is out of sight.
import { ease, H, project, shapes, W } from "./crystal.js";
import { begin, step } from "./life.js";

const DARK = .6; // how far what sinks goes into the dark

function paint(g, list) {
  for (const p of list) {
    g.globalAlpha = Math.min(1, p.a);
    const path = new Path2D(p.d);
    if (p.fill) { g.fillStyle = p.fill; g.fill(path, p.evenodd ? "evenodd" : "nonzero"); }
    else { g.strokeStyle = p.stroke; g.lineWidth = p.w; g.stroke(path); }
  }
}

// A cell is kept as a picture: a finished one for good, a growing one for a thirtieth of a second.
function sprite(c, k, scale) {
  const [x, y] = project(c.x, c.y, c.z + c.h * c.g);
  const low = project(c.x, c.y, c.z)[1];
  const r = c.R + 2;
  const left = Math.floor((x - r) * k);
  const top = Math.floor((y - r * .5) * k);
  const pic = document.createElement("canvas");
  pic.width = Math.ceil((x + r) * k) - left;
  pic.height = Math.ceil(Math.max(y + r * .5, low + r * .5) * k) - top;
  const g = pic.getContext("2d");
  g.setTransform(k, 0, 0, k, -left, -top);
  paint(g, shapes(c, c.g));
  const by = scale / k;
  return { pic, left: left * by, top: top * by, by };
}

export function animate(canvas, seed) {
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new Error("this browser draws no canvas");
  const s = begin(seed);
  let scale = 1, playing = false, visible = true, asked = 0, last = 0;
  let pace = 16, slow = false; // where frames come slowly, a cup is drawn coarser while it grows

  function draw() {
    const { w } = s;
    // Drawn on whole pixels, to keep the ice sharp, then slid by what is left over.
    const down = Math.round(w.cam * scale);
    canvas.style.transform = `translateY(${(w.cam - down / scale) * canvas.clientWidth / W}px)`;
    const air = ctx.createRadialGradient(360, 255, 0, 360, 255, 1000);
    air.addColorStop(0, "#11171c");
    air.addColorStop(1, "#020304");
    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.globalAlpha = 1;
    ctx.fillStyle = air;
    ctx.fillRect(0, 0, W, H);
    for (const c of w.cells) {
      if (c.g <= .01 || c.x < -200 || c.x > W + 200 || project(c.x, c.y, c.z + c.h * c.g)[1] + w.cam - c.R * .5 > H) continue;
      const done = c.g >= 1;
      if (!c.sprite || c.sprite.done !== done || (!done && s.t - c.sprite.at >= 1 / (slow ? 20 : 30))) {
        c.sprite = Object.assign(sprite(c, done || !slow ? scale : scale / 2, scale), { done, at: s.t });
      }
      const { pic, left, top, by } = c.sprite;
      ctx.setTransform(1, 0, 0, 1, 0, down);
      ctx.globalAlpha = 1;
      ctx.drawImage(pic, left, top, pic.width * by, pic.height * by);
    }
    const dark = ctx.createLinearGradient(0, 150, 0, H);
    dark.addColorStop(0, "#02030400");
    dark.addColorStop(1, "#020304");
    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.globalAlpha = DARK * ease(w.cam / 300);
    ctx.fillStyle = dark;
    ctx.fillRect(0, 0, W, H);
  }

  function fit() {
    const wide = Math.round(canvas.clientWidth * Math.min(2, devicePixelRatio));
    if (!wide || canvas.width === wide) return;
    canvas.width = wide;
    canvas.height = Math.round(wide / 4);
    scale = wide / W;
    for (const c of s.w.cells) c.sprite = null;
    draw();
  }

  function tick(now) {
    asked = 0;
    const took = now - last;
    last = now;
    if (took < 250) pace += (took - pace) * .1;
    slow = slow ? pace > 18 : pace > 24;
    step(s, Math.min(.05, took / 1000));
    draw();
    go();
  }
  const go = () => { if (playing && visible && !asked) asked = requestAnimationFrame(tick); };
  const halt = () => { cancelAnimationFrame(asked); asked = 0; };

  const size = new ResizeObserver(fit);
  const sight = new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) go(); else halt(); });
  size.observe(canvas);
  sight.observe(canvas);
  return {
    play() { playing = true; last = performance.now(); go(); },
    pause() { playing = false; halt(); },
    stop() { playing = false; halt(); size.disconnect(); sight.disconnect(); },
  };
}
