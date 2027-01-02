// templates/ice/Ice.jsx
// The front page's banner: the crystal of static/nucleus.webp growing and climbing without end
// (life.js), over the still picture, which is what a reader sees until it starts, if it can't run, and
// if they ask for less motion and don't press Play.
import { useEffect, useRef, useState } from "react";
import { Image } from "mantle";
import { W } from "./crystal.js";
import { animate } from "./draw.js";

const calm = () => typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;
const frame = { position: "relative", overflow: "hidden", background: "#05080b", aspectRatio: "4 / 1", maxWidth: W, margin: "0 auto" };
const over = { position: "absolute", inset: 0, width: "100%", height: "100%", willChange: "transform" };
const button = { position: "absolute", right: 8, bottom: 8, font: "inherit", fontSize: 13, lineHeight: 1, padding: "6px 10px",
  color: "#e6f1f7", background: "#05080bb0", border: "1px solid #e6f1f766", borderRadius: 4, cursor: "pointer" };

export function Ice({ still, alt, seed = 33 }) {
  const canvas = useRef(null);
  const running = useRef(null);
  const [playing, setPlaying] = useState(false);
  const [works, setWorks] = useState(false);

  useEffect(() => {
    setWorks(true);
    setPlaying(!calm());
    return () => { running.current?.stop(); running.current = null; };
  }, [seed]);

  useEffect(() => {
    if (!playing) { running.current?.pause(); return; }
    try {
      running.current ??= animate(canvas.current, seed);
      running.current.play();
    } catch (error) {
      console.warn(`the banner keeps its still picture: ${error?.message ?? error}`);
      setWorks(false);
    }
  }, [playing, seed]);

  return (
    <div style={frame}>
      <Image src={still} alt={alt} style={{ display: "block", width: "100%", height: "100%" }} />
      {works && <canvas ref={canvas} aria-hidden="true" style={over} />}
      {works && <button type="button" style={button} onClick={() => setPlaying(!playing)}>{playing ? "Pause" : "Play"}</button>}
    </div>
  );
}
