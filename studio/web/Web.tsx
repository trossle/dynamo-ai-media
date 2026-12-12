/* Dynamo AI website theme for reels (copied from the dynamoasi.com hero CSS, 12 Dec 2026).
   Every reel and post uses this: hero palette background, big sun disc, glossy black tray,
   dashed orbits, grain, Poppins 800 extruded headline, glass cards, teal-to-blue gradient. */
import React from "react";
import {AbsoluteFill, spring, useCurrentFrame, useVideoConfig} from "remotion";

export type Pal = {bg: string; deep: string; sun: string; acc: string; ex: string};
/* the five hero slides on dynamoasi.com, in site order */
export const PALS: Record<string, Pal> = {
  signature: {bg: "#0b5f66", deep: "#03242a", sun: "#0a2a57", acc: "#3ff0d8", ex: "#073a40"},
  green: {bg: "#0d5a49", deep: "#032019", sun: "#0b3d4f", acc: "#3ff0d8", ex: "#063b2f"},
  blue: {bg: "#1546a3", deep: "#06173d", sun: "#1fb7d8", acc: "#3ff0d8", ex: "#0b2c6b"},
  midnight: {bg: "#0a1530", deep: "#02060f", sun: "#0c4e5c", acc: "#3ff0d8", ex: "#050d22"},
  teal: {bg: "#0b7f8a", deep: "#03303a", sun: "#0b3a6e", acc: "#3ff0d8", ex: "#065760"},
};
export const W = {
  ink: "#f3fbff", muted: "rgba(243,251,255,.74)", faint: "rgba(243,251,255,.45)", line: "rgba(243,251,255,.14)",
  teal: "#2fd6c4", blue: "#2b7bff", dark: "#04121a", grad: "linear-gradient(135deg,#2fe0cc 0%,#2b7bff 100%)",
};
export const GLASS: React.CSSProperties = {background: "rgba(5,10,18,.55)", border: "1px solid rgba(255,255,255,.14)", borderRadius: 26, backdropFilter: "blur(12px)", boxShadow: "0 20px 40px rgba(0,0,0,.35)"};

const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
export const mix = (a: string, b: string, k: number) => { const A = hex(a), B = hex(b); return `rgb(${A.map((v, i) => Math.round(v * (1 - k) + B[i] * k)).join(",")})`; };
export const rgba = (h: string, a: number) => `rgba(${hex(h).join(",")},${a})`;
export const extrude = (ex: string, n = 12) => Array.from({length: n}, (_, i) => `0 ${i + 1}px 0 ${ex}`).join(", ") + ", 0 22px 30px rgba(0,0,0,.35), 0 40px 80px rgba(0,0,0,.25)";

const sp = (f: number, fps: number, at: number, damping = 15) => spring({frame: f - at * fps, fps, config: {damping, mass: 0.7, stiffness: 140}});

/* side pedestal with a gradient orb, like the two small discs on the hero tray */
const Disc: React.FC<{x: number; y: number; d: string; t: number; ph: number; acc: string}> = ({x, y, d, t, ph, acc}) => (
  <div style={{position: "absolute", left: x - 95, top: y, width: 190, height: 100}}>
    <div style={{position: "absolute", inset: 0, borderRadius: "50%", background: "radial-gradient(70% 70% at 50% 30%,#262c36,#06080b 70%)", boxShadow: "0 18px 30px rgba(0,0,0,.6), inset 0 3px 8px rgba(255,255,255,.1)"}} />
    <div style={{position: "absolute", left: 44, bottom: 44 + Math.sin(t * 1.25 + ph) * 8, width: 102, height: 102, borderRadius: "50%", display: "flex", alignItems: "center", justifyContent: "center",
      background: `radial-gradient(circle at 35% 30%,rgba(255,255,255,.35),transparent 40%),${W.grad}`, boxShadow: `0 20px 40px rgba(0,0,0,.45), 0 0 50px ${rgba(acc, 0.5)}`}}>
      <div style={{position: "absolute", inset: -14, borderRadius: "50%", border: `2px solid ${rgba(acc, 0.7)}`, transform: `scale(${1 + ((t * 0.42 + ph) % 1) * 0.35})`, opacity: 1 - ((t * 0.42 + ph) % 1)}} />
      <svg width={44} height={44} viewBox="0 0 24 24" fill="none" stroke={W.dark} strokeWidth={2.2} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
    </div>
  </div>
);

export const WebStage: React.FC<{
  pal: Pal; prog: number; sunX?: number; sunY?: number; sunD?: number; trayY?: number; trayW?: number; trayH?: number;
  trayOpacity?: number; flare?: number; flash?: number; discs?: [string, string]; discY?: number;
}> = ({pal, prog, sunX = 540, sunY = 980, sunD = 860, trayY = 1300, trayW = 1000, trayH = 270, trayOpacity = 1, flare = 0, flash = 0, discs, discY}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  return (
    <AbsoluteFill style={{background: pal.deep}}>
      <AbsoluteFill style={{background: `radial-gradient(120% 90% at 50% 40%, ${pal.bg} 0%, ${pal.bg} 35%, ${pal.deep} 100%)`, filter: `brightness(${1 + flash * 0.3})`}} />
      {/* sun */}
      <div style={{position: "absolute", left: sunX - sunD / 2, top: sunY - sunD / 2, width: sunD, height: sunD, borderRadius: "50%", opacity: 0.92,
        transform: `scale(${1 + Math.sin(t / 2.6) * 0.012 + flare * 0.04})`,
        background: `radial-gradient(circle at 50% 40%, ${mix(pal.sun, "#ffffff", 0.08)}, ${pal.sun} 62%)`,
        boxShadow: `0 0 ${160 + flare * 120}px ${20 + flare * 40}px ${rgba(pal.sun, 0.6)}`}} />
      {/* dashed orbits */}
      <svg width={1080} height={1920} style={{position: "absolute", inset: 0}}>
        {[[540, sunY + 40, 540, 175, -8], [540, sunY + 70, 640, 240, 6], [540, sunY + 90, 470, 120, 14]].map(([cx, cy, rx, ry, rot], i) => (
          <ellipse key={i} cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="rgba(243,251,255,.22)" strokeWidth={2} strokeDasharray="6 14"
            strokeDashoffset={-f * (1 + i * 0.5)} transform={`rotate(${rot + Math.sin(t / 3 + i) * 2} ${cx} ${cy})`} />
        ))}
      </svg>
      {/* tray */}
      <div style={{position: "absolute", left: 540 - trayW / 2, top: trayY, width: trayW, height: trayH, borderRadius: "50%", opacity: trayOpacity,
        background: "radial-gradient(60% 70% at 50% 35%,#20262f 0%,#0b0e13 55%,#030406 100%)",
        boxShadow: "inset 0 6px 18px rgba(255,255,255,.08), inset 0 -20px 40px rgba(0,0,0,.7), 0 50px 80px rgba(0,0,0,.55), 0 0 0 1px rgba(255,255,255,.04)"}}>
        <div style={{position: "absolute", inset: "4.5%", borderRadius: "50%", border: `2px solid ${rgba(pal.acc, 0.55)}`, opacity: 0.55}} />
        <div style={{position: "absolute", left: "14%", right: "14%", top: "8%", height: "22%", borderRadius: "50%", background: "linear-gradient(rgba(255,255,255,.10),transparent)", filter: "blur(6px)"}} />
      </div>
      {discs && <>
        <Disc x={150} y={discY ?? trayY + 40} d={discs[0]} t={t} ph={0} acc={pal.acc} />
        <Disc x={930} y={discY ?? trayY + 40} d={discs[1]} t={t} ph={0.5} acc={pal.acc} />
      </>}
      {/* grain */}
      <svg width={1080} height={1920} style={{position: "absolute", inset: 0, opacity: 0.16, mixBlendMode: "overlay"}}>
        <filter id="wgr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={Math.floor(f / 2)} stitchTiles="stitch" /></filter>
        <rect width="100%" height="100%" filter="url(#wgr)" />
      </svg>
      <div style={{position: "absolute", left: 0, top: 0, height: 7, width: `${prog * 100}%`, background: W.grad}} />
    </AbsoluteFill>
  );
};

type Beat = {t: number; kicker: string; head: string[]; acc: string};
/* hero headline: Poppins 800, #f2fbff, 12px extrusion in the palette's ex colour; the accent word in the hero accent */
export const WebHeadline: React.FC<{beats: Beat[]; pal: Pal; top?: number; max?: number; shake?: number}> = ({beats, pal, top = 136, max = 128, shake = 0}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  let bi = 0; beats.forEach((b, i) => { if (t >= b.t) bi = i; });
  const b = {...beats[bi], t: bi === 0 ? -0.5 : beats[bi].t};
  const longest = Math.max(...b.head.map((l) => l.length)); const size = Math.min(max, 990 / (longest * 0.7));
  const ex = extrude(pal.ex);
  return (
    <div key={bi} style={{position: "absolute", top, left: 0, width: 1080, textAlign: "center", transform: `translateX(${shake}px)`}}>
      <div style={{fontFamily: "Inter", fontSize: 34, fontWeight: 600, color: W.muted, opacity: sp(f, fps, b.t, 20), transform: `translateY(${(1 - sp(f, fps, b.t, 20)) * 20}px)`}}>{b.kicker}</div>
      {b.head.map((line, li) => { const s = sp(f, fps, b.t + 0.08 + li * 0.09, 13);
        return (<div key={li} style={{fontFamily: "Poppins", fontSize: size, fontWeight: 800, color: "#f2fbff", letterSpacing: "-0.035em", lineHeight: 0.98, marginTop: li ? 6 : 10, textTransform: "uppercase",
          opacity: Math.min(1, s * 1.4), transform: `perspective(900px) translateY(${(1 - s) * 70}px) rotateX(${(1 - s) * -60}deg)`, filter: `blur(${(1 - Math.min(1, s)) * 10}px)`, whiteSpace: "nowrap"}}>
          {line.split(" ").map((w, wi) => { const isAcc = w.replace(/[“”"?.!,]/g, "") === b.acc.replace(/[“”"?.!,]/g, "");
            return <span key={wi} style={{display: "inline-block", margin: "0 0.12em", color: isAcc ? pal.acc : "#f2fbff", textShadow: ex}}>{w}</span>; })}
        </div>); })}
    </div>
  );
};

/* floating glass card from the hero ("SLOT · Confirmed") */
export const WebCard: React.FC<{x: number; y: number; small: string; big: string; d: string; at: number; out?: number; rot?: number}> = ({x, y, small, big, d, at, out = 999, rot = 0}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  const s = sp(f, fps, at, 13) * (1 - sp(f, fps, out, 16));
  if (s < 0.01) return null;
  return (
    <div style={{position: "absolute", left: x, top: y + Math.sin(t * 1.05 + x) * 8, ...GLASS, borderRadius: 26, padding: "16px 24px 16px 16px", display: "flex", alignItems: "center", gap: 16, whiteSpace: "nowrap",
      opacity: Math.min(1, s * 1.3), transform: `rotate(${rot}deg) translateY(${(1 - s) * 40}px) scale(${0.85 + s * 0.15})`, filter: `blur(${(1 - Math.min(1, s)) * 14}px)`}}>
      <div style={{width: 54, height: 54, borderRadius: "50%", background: W.grad, display: "flex", alignItems: "center", justifyContent: "center", flex: "none"}}>
        <svg width={27} height={27} viewBox="0 0 24 24" fill="none" stroke={W.dark} strokeWidth={2.2} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
      </div>
      <div>
        <div style={{fontFamily: "Inter", fontSize: 17, fontWeight: 700, letterSpacing: "0.14em", textTransform: "uppercase", color: W.faint}}>{small}</div>
        <div style={{fontFamily: "Inter", fontSize: 27, fontWeight: 600, color: W.ink, marginTop: 1}}>{big}</div>
      </div>
    </div>
  );
};

export const WIC = {
  check: "M4 12.5l5 5L20 6.5",
  phone: "M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z",
  wave: "M4 10v4 M8 7v10 M12 4v16 M16 7v10 M20 10v4",
  cal: "M4 6h16v14H4z M4 10h16 M8 3v5 M16 3v5",
  chat: "M4 5h16v11H9l-5 4z",
  clock: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M12 7v5l3 2",
  bell: "M6 16V11a6 6 0 0 1 12 0v5l2 2H4z M10 20a2 2 0 0 0 4 0",
  rupee: "M6 4h12 M6 9h12 M9 4c5 0 5 9 0 9H6l8 8",
  menu: "M4 6h16 M4 12h16 M4 18h10",
  spark: "M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z",
};
