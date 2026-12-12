import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from "remotion";
import {loadFont} from "@remotion/fonts";
import word from "./word.json";

[500, 600, 700, 800].forEach((w) => loadFont({family: "Poppins", url: staticFile(`fonts/poppins-latin-${w}-normal.woff2`), weight: String(w)}));
[400, 500, 600, 700].forEach((w) => loadFont({family: "Inter", url: staticFile(`fonts/inter-latin-${w}-normal.woff2`), weight: String(w)}));

/* website theme tokens (dynamoasi.com) */
const TXT = "#f3fbff", TXT2 = "rgba(243,251,255,.78)", HAIR = "rgba(243,251,255,.16)", ACC = "#2fd6c4", INK = "#04121a", BASE = "#04080e";
const GRAD = "linear-gradient(135deg, #2fe0cc 0%, #2b7bff 100%)";
const BG = "radial-gradient(120% 90% at 50% 40%, #0b7f8a 0%, #0b7f8a 30%, #06323c 68%, #04080e 100%)";
const GLASS: React.CSSProperties = {background: "rgba(5,10,18,.6)", border: `1px solid ${HAIR}`, borderRadius: 22, backdropFilter: "blur(14px)"};
const EXTRUDE = Array.from({length: 12}, (_, i) => `0 ${i + 1}px 0 #0a3f45`).join(", ") + ", 0 22px 40px rgba(0,0,0,.45)";

type G = {w: string; t0: number; t1: number; spk: string};
type D = {
  id: string; total: number; frames: number; beats: {t: number; kicker: string; head: string[]; acc: string}[];
  ev: Record<string, number>; groups: G[][]; cards: {icon: string; micro: string; title: string; sub: string}[];
  cardHead: string[]; typed: string; pill: string; envMix: number[]; envCall: number[]; steps: string[][];
};
const Ctx = React.createContext<D>(null as unknown as D);
const clamp = {extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const};
const useT = () => { const f = useCurrentFrame(); const {fps} = useVideoConfig(); return {f, fps, t: f / fps}; };
const sp = (f: number, fps: number, at: number, damping = 15, mass = 0.7) => spring({frame: f - at * fps, fps, config: {damping, mass, stiffness: 140}});
const hash = (a: number, b: number) => { const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); };
const vb = (word as {vb: string}).vb; const paths = (word as {paths: string[]}).paths;
const mmss = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;

const Mark: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size * 0.92} viewBox="218 229 678 626">
    <defs><linearGradient id="mk" gradientUnits="userSpaceOnUse" x1="219" y1="230" x2="894" y2="853"><stop offset="0" stopColor="#2fe0cc" /><stop offset="1" stopColor="#2b7bff" /></linearGradient></defs>
    <g fill="url(#mk)">
      <rect x="272" y="230" width="89" height="623" /><rect x="272" y="230" width="311" height="89" /><rect x="272" y="764" width="311" height="89" />
      <path d="M582.5 230 A311.5 311.5 0 0 1 582.5 853 L582.5 764 A222.5 222.5 0 0 0 582.5 319 Z" />
      <rect x="219" y="408" width="54" height="87" /><rect x="219" y="588" width="54" height="87" /><rect x="451" y="408" width="390" height="87" /><rect x="451" y="588" width="390" height="87" />
    </g>
  </svg>
);
const Logo: React.FC = () => (
  <div style={{display: "flex", alignItems: "center", gap: 14}}>
    <Mark size={46} />
    <svg width={176} height={25.4} viewBox={vb} style={{color: TXT}}>{paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg>
    <span style={{fontFamily: "Poppins", fontSize: 30, fontWeight: 800, color: ACC, letterSpacing: 3}}>AI</span>
  </div>
);
const Ico: React.FC<{d: string; size?: number; c?: string; w?: number}> = ({d, size = 34, c = "#fff", w = 1.9}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
const PHONE = "M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z";
const IC: Record<string, string> = {
  speaker: "M4 9h4l5-4v14l-5-4H4z M16 8.5a5 5 0 0 1 0 7 M18.5 6a8.5 8.5 0 0 1 0 12",
  video: "M3 7h12v10H3z M15 10.5l6-3.5v10l-6-3.5",
  mute: "M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0z M5.5 11a6.5 6.5 0 0 0 13 0 M12 17.5V21 M4 4l16 16",
  add: "M12 5v14 M5 12h14",
  keypad: "M6 5h.01 M12 5h.01 M18 5h.01 M6 11h.01 M12 11h.01 M18 11h.01 M6 17h.01 M12 17h.01 M18 17h.01 M12 21h.01",
  tag: "M3 12V4h8l10 10-8 8z M7.5 8.5h.01",
  coin: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M9 8h6 M9 11h6 M12 11c0 3-2 4-3.5 4L14 17",
  shop: "M4 9l1.5-5h13L20 9 M4 9h16v11H4z M9 20v-6h6v6",
  box: "M3 7l9-4 9 4-9 4z M3 7v10l9 4 9-4V7 M12 11v10",
  clock: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M12 7v5l3 2",
  flame: "M12 22c4 0 7-3 7-7 0-4-3-6-4-9-1 2-2 3-4 3 0-2-1-4-2-5 0 4-4 6-4 11 0 4 3 7 7 7z",
  moon: "M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z",
  chat: "M4 5h16v11H9l-5 4z",
  play: "M7 4l13 8-13 8z",
  spark: "M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z",
};

/* ---------- background: teal glow, sun, orbits, tray, grain ---------- */
const Stage: React.FC = () => {
  const d = React.useContext(Ctx); const {f, fps, t} = useT(); const ev = d.ev;
  const e = d.envMix[Math.min(f, d.frames - 1)] || 0;
  const flare = sp(f, fps, ev.call - 0.3, 9) * (1 - sp(f, fps, ev.call + 0.8, 20));
  const hit = Math.max(0, 1 - Math.abs(t - ev.crack - 0.05) / 0.25);
  const phoneOut = sp(f, fps, ev.b - 0.2, 16);
  const prog = t / d.total;
  return (
    <AbsoluteFill style={{background: BASE}}>
      <AbsoluteFill style={{background: BG, transform: `scale(${1.04 + Math.sin(t / 2.4) * 0.02})`, filter: `saturate(${1 - hit * 0.5}) brightness(${1 + hit * 0.25})`}} />
      <div style={{position: "absolute", left: 540 - 340, top: 600 - phoneOut * 60, width: 680, height: 680, borderRadius: "50%",
        background: "radial-gradient(circle at 45% 40%, #6fe6f5 0%, #1fb7d8 38%, #138fb0 70%, rgba(19,143,176,0) 72%)",
        boxShadow: `0 0 ${140 + flare * 170 + e * 40}px ${40 + flare * 60}px rgba(31,183,216,${0.45 + flare * 0.3})`, opacity: (0.55 + flare * 0.3) * (1 - phoneOut * 0.35)}} />
      <svg width={1080} height={1920} style={{position: "absolute", inset: 0}}>
        {[[540, 960, 520, 170, -8], [540, 990, 610, 230, 6], [540, 1010, 470, 120, 14]].map(([cx, cy, rx, ry, rot], i) => (
          <ellipse key={i} cx={cx} cy={cy} rx={rx * (1 + hit * 0.06)} ry={ry} fill="none" stroke="rgba(255,255,255,.22)" strokeWidth={2} strokeDasharray="6 14"
            strokeDashoffset={-f * (1 + i * 0.5)} transform={`rotate(${rot + Math.sin(t / 3 + i) * 2} ${cx} ${cy})`} />
        ))}
      </svg>
      <div style={{position: "absolute", left: 60, top: 1352, width: 960, height: 170, borderRadius: "50%", opacity: 1 - phoneOut * 0.55,
        background: "radial-gradient(ellipse at 50% 40%, #20262f 0%, #0b0e13 60%, #030406 100%)", boxShadow: "0 0 0 2px rgba(47,214,196,.35), 0 30px 80px rgba(0,0,0,.7), inset 0 6px 20px rgba(255,255,255,.06)"}} />
      <AbsoluteFill style={{background: "radial-gradient(120% 80% at 50% 45%, transparent 60%, rgba(0,0,0,0.5))"}} />
      <svg width={1080} height={1920} style={{position: "absolute", inset: 0, opacity: 0.09, mixBlendMode: "overlay"}}>
        <filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={Math.floor(f / 2)} /></filter>
        <rect width="100%" height="100%" filter="url(#gr)" />
      </svg>
      <div style={{position: "absolute", left: 0, top: 0, height: 7, width: `${prog * 100}%`, background: GRAD}} />
    </AbsoluteFill>
  );
};

const Headline: React.FC = () => {
  const d = React.useContext(Ctx); const {f, fps, t} = useT();
  let bi = 0; d.beats.forEach((b, i) => { if (t >= b.t) bi = i; });
  const b = {...d.beats[bi], t: bi === 0 ? -0.5 : d.beats[bi].t};
  const longest = Math.max(...b.head.map((l) => l.length)); const size = Math.min(104, 960 / (longest * 0.68));
  const shake = t > d.ev.crack && t < d.ev.crack + 0.3 ? Math.sin(f * 2.7) * 10 * (1 - (t - d.ev.crack) / 0.3) : 0;
  return (
    <div key={bi} style={{position: "absolute", top: 140, left: 0, width: 1080, textAlign: "center", transform: `translateX(${shake}px)`}}>
      <div style={{fontFamily: "Inter", fontSize: 34, fontWeight: 500, color: TXT2, opacity: sp(f, fps, b.t, 20), transform: `translateY(${(1 - sp(f, fps, b.t, 20)) * 20}px)`}}>{b.kicker}</div>
      {b.head.map((line, li) => { const s = sp(f, fps, b.t + 0.08 + li * 0.09, 13);
        return (<div key={li} style={{fontFamily: "Poppins", fontSize: size, fontWeight: 800, color: "#f2fbff", letterSpacing: "-0.035em", lineHeight: 1.08, marginTop: li ? 0 : 8, textTransform: "uppercase",
          opacity: Math.min(1, s * 1.4), transform: `translateY(${(1 - s) * 60}px) scale(${0.9 + s * 0.1})`, textShadow: EXTRUDE}}>
          {line.split(" ").map((w, wi) => { const isAcc = w.replace(/[“”]/g, "") === b.acc; const a = sp(f, fps, b.t + 0.35 + li * 0.09, 11);
            return isAcc ? <span key={wi} style={{display: "inline-block", margin: "0 10px", padding: "0 20px", borderRadius: 20, background: GRAD, color: INK, textShadow: "none",
              transform: `rotate(${-2.5 * a}deg) scale(${0.85 + a * 0.15})`, boxShadow: `0 12px 0 #0a3f45, 0 0 ${50 * a}px rgba(47,214,196,0.55)`}}>{w}</span> : <span key={wi} style={{display: "inline-block", margin: "0 10px"}}>{w}</span>; })}
        </div>); })}
    </div>
  );
};

const TAGS: Record<string, string> = {A: "NEHA · AI AGENT · REAL CALL", C: "CALLER · REAL CALL"};
const Captions: React.FC = () => {
  const d = React.useContext(Ctx); const {f, fps, t} = useT();
  let gi = -1; d.groups.forEach((g, i) => { if (t >= g[0].t0 - 0.05) gi = i; });
  if (gi < 0) return null; const g = d.groups[gi]; if (t > g[g.length - 1].t1 + 0.7) return null;
  const spk = g[0].spk; const s = sp(f, fps, g[0].t0 - 0.05, 16, 0.5);
  return (
    <div style={{position: "absolute", top: 1548, left: 40, width: 1000, textAlign: "center"}}>
      {spk !== "V" && <div style={{display: "inline-block", fontFamily: "Inter", fontSize: 24, fontWeight: 700, letterSpacing: 3, padding: "7px 18px", borderRadius: 99, marginBottom: 12,
        color: spk === "A" ? INK : TXT, background: spk === "A" ? GRAD : "rgba(5,10,18,.6)", border: spk === "A" ? "none" : `1px solid ${HAIR}`}}>{TAGS[spk]}</div>}
      <div style={{fontFamily: "Poppins", fontSize: 60, fontWeight: 800, letterSpacing: "-0.02em", lineHeight: 1.15, transform: `scale(${0.92 + s * 0.08})`, textShadow: "0 4px 24px rgba(0,0,0,0.85)"}}>
        {g.map((w, i) => { const said = t >= w.t0 - 0.03; const cur = said && (i === g.length - 1 || t < g[i + 1].t0 - 0.03);
          return <span key={i} style={{display: "inline-block", margin: "0 9px", color: cur ? ACC : said ? TXT : "rgba(243,251,255,0.35)", transform: `translateY(${cur ? -4 : 0}px)`}}>{w.w}</span>; })}
      </div>
    </div>
  );
};

/* ---------- dark 3D iPhone with the teal in-call screen ---------- */
const StatusBar: React.FC<{clock: string; batt: number}> = ({clock, batt}) => (
  <div style={{position: "absolute", top: 16, left: 0, right: 0, height: 40, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 30px 0 42px", color: "#fff", fontFamily: "Inter", zIndex: 5}}>
    <div style={{fontSize: 22, fontWeight: 600}}>{clock}</div>
    <div style={{display: "flex", alignItems: "center", gap: 6}}>
      <div style={{display: "flex", alignItems: "flex-end", gap: 2.5, height: 15}}>{[6, 9, 12, 15].map((h, i) => <div key={i} style={{width: 4, height: h, borderRadius: 1.2, background: "#fff"}} />)}</div>
      <div style={{fontSize: 16, fontWeight: 600}}>5G</div>
      <div style={{position: "relative", width: 34, height: 16, border: "2px solid rgba(255,255,255,0.55)", borderRadius: 5, padding: 1.5}}><div style={{width: `${batt}%`, height: "100%", borderRadius: 2.5, background: "#fff"}} /></div>
    </div>
  </div>
);
const Btn: React.FC<{d?: string; label: string; red?: boolean; on?: boolean; children?: React.ReactNode}> = ({d, label, red, on, children}) => (
  <div style={{display: "flex", flexDirection: "column", alignItems: "center", gap: 8, width: 120}}>
    <div style={{width: 84, height: 84, borderRadius: "50%", background: red ? "#EB4B4B" : on ? "#fff" : "rgba(255,255,255,0.2)", display: "flex", alignItems: "center", justifyContent: "center"}}>{children || (d && <Ico d={d} c={on ? "#111" : "#fff"} />)}</div>
    <div style={{fontSize: 17, fontWeight: 500, color: "#fff", fontFamily: "Inter"}}>{label}</div>
  </div>
);
const CRACKS = ["M215 300 L175 360 L190 420 L135 500 L120 600", "M215 300 L275 350 L315 340 L385 420 L400 520", "M215 300 L225 230 L195 160 L215 90", "M215 300 L155 280 L75 300 L15 270",
  "M190 420 L245 470 L235 560 L270 650", "M275 350 L285 280 L345 240", "M135 500 L60 540 L10 620", "M315 340 L410 300"];
const CallPhone: React.FC = () => {
  const d = React.useContext(Ctx); const ev = d.ev; const {f, fps, t} = useT();
  const W = 440, H = 904;
  const inn = sp(f, fps, -0.45, 15);
  const crack = sp(f, fps, ev.crack, 9);
  const heal = sp(f, fps, ev.call - 0.35, 14);
  const cr = crack * (1 - heal);
  const shake = t > ev.crack && t < ev.crack + 0.4 ? Math.sin(f * 3.1) * 18 * (1 - (t - ev.crack) / 0.4) : 0;
  const out = sp(f, fps, ev.b - 0.25, 15);
  if (out > 0.995) return null;
  const env = d.envCall[Math.min(f, d.frames - 1)] || 0;
  const inCall = t >= ev.call - 0.1;
  const secs = inCall ? 41 + (t - ev.call) : 40;
  const ansPop = sp(f, fps, ev.call - 0.2, 12);
  const push = 1 + sp(f, fps, ev.call, 30) * 0.07 * (1 - out);
  const rgb = cr * 9;
  const live = t >= ev.call - 0.1 && t <= ev.callEnd + 0.2;
  return (
    <div style={{position: "absolute", left: 540 - W / 2, top: 520, width: W, height: H, perspective: 2200, opacity: 1 - out}}>
      <div style={{position: "absolute", left: -220, right: -220, top: -52, textAlign: "center", fontFamily: "Inter", fontSize: 23, fontWeight: 600, color: TXT2, opacity: live ? interpolate(t, [ev.call - 0.1, ev.call + 0.3], [0, 1], clamp) : 0}}>
        Real call with Dynamo AI · demo call by our team</div>
      <div style={{position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: `translateY(${(1 - inn) * 300 + out * 260}px) translateX(${shake}px) rotateY(${interpolate(inn, [0, 1], [24, -7]) + Math.sin(t / 2) * 2.5}deg) rotateX(6deg) rotateZ(${shake * 0.15 + out * -8}deg) scale(${(0.86 + inn * 0.14) * push * (1 - out * 0.25)})`}}>
        <div style={{position: "absolute", inset: 0, borderRadius: 76, background: "linear-gradient(145deg,#4a4e57,#16181c 30%,#08090b 70%,#2c2f35)", padding: 5,
          boxShadow: `0 60px 120px rgba(0,0,0,0.7), 0 0 ${60 + env * 90 + ansPop * 30}px rgba(47,214,196,${0.18 + env * 0.3})`}}>
          <div style={{position: "absolute", inset: 5, borderRadius: 71, background: "#000", padding: 12}}>
            <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 60, overflow: "hidden", background: "#04080e"}}>
              <div style={{position: "absolute", inset: -40, filter: "blur(4px)", background: "radial-gradient(70% 45% at 50% 25%, #0b7f8a 0%, #06323c 60%, #04080e 100%)"}} />
              <div style={{position: "absolute", inset: 0, background: "rgba(0,0,0,0.18)"}} />
              <StatusBar clock="2:16" batt={78} />
              <div style={{position: "absolute", top: 14, left: "50%", transform: "translateX(-50%)", width: 190, height: 36, borderRadius: 19, background: "#000", zIndex: 6, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 14px"}}>
                <div style={{width: 18, height: 18, borderRadius: "50%", background: "#2BC46B"}} /><div style={{fontSize: 16, fontWeight: 600, color: "#2BC46B", fontFamily: "Inter", fontVariantNumeric: "tabular-nums"}}>{mmss(secs)}</div>
              </div>
              <div style={{position: "absolute", top: 104, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Inter", transform: `translateX(${rgb}px)`, textShadow: rgb > 0.5 ? `${-rgb}px 0 rgba(255,0,80,0.7), ${rgb}px 0 rgba(0,255,255,0.7)` : "none"}}>
                <div style={{fontSize: 21, fontWeight: 500, color: "rgba(255,255,255,0.72)", fontVariantNumeric: "tabular-nums"}}>{mmss(secs)}</div>
                <div style={{fontSize: 56, fontWeight: 500, letterSpacing: -1}}>Neha</div>
                <div style={{fontSize: 23, fontWeight: 500, color: "rgba(255,255,255,0.75)"}}>Dynamo AI · AI agent</div>
                <div style={{display: "inline-flex", alignItems: "center", gap: 8, marginTop: 18, padding: "9px 20px", borderRadius: 99, background: GRAD, color: INK, fontSize: 21, fontWeight: 800, letterSpacing: 1.5, fontFamily: "Poppins",
                  transform: `scale(${inCall ? 0.5 + ansPop * 0.5 : 1})`, boxShadow: `0 0 ${inCall ? 40 * ansPop : 0}px rgba(47,214,196,0.8)`}}>
                  {inCall ? "STILL CALM · ON THE CALL" : "AI AGENT"}
                </div>
              </div>
              <div style={{position: "absolute", left: 0, right: 0, top: 380, display: "flex", alignItems: "center", justifyContent: "center", gap: 6, height: 130}}>
                {Array.from({length: 28}).map((_, i) => { const h = 8 + Math.pow(env, 0.7) * 110 * (0.55 + hash(i, Math.floor(f / 2)) * 0.45);
                  return <div key={i} style={{width: 9, height: h, borderRadius: 5, background: GRAD, opacity: 0.4 + (i / 27) * 0.6}} />; })}
              </div>
              <div style={{position: "absolute", left: 0, right: 0, bottom: 60, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 24, padding: "0 16px", justifyItems: "center"}}>
                <Btn d={IC.speaker} label="speaker" on /><Btn d={IC.video} label="FaceTime" /><Btn d={IC.mute} label="mute" />
                <Btn d={IC.add} label="add" /><Btn label="end" red><div style={{transform: "rotate(135deg)"}}><svg width="40" height="40" viewBox="0 0 24 24" fill="#fff"><path d={PHONE} /></svg></div></Btn><Btn d={IC.keypad} label="keypad" />
              </div>
              <svg width="100%" height="100%" viewBox="0 0 416 880" style={{position: "absolute", inset: 0, opacity: cr}}>
                {CRACKS.map((p, i) => <path key={i} d={p} fill="none" stroke="rgba(255,255,255,0.92)" strokeWidth={2.2} strokeDasharray="700" strokeDashoffset={700 * (1 - Math.min(1, crack * 1.4))} />)}
                <circle cx="215" cy="300" r={20 * crack} fill="rgba(255,255,255,0.35)" />
              </svg>
              <div style={{position: "absolute", inset: 0, background: "#fff", opacity: interpolate(t, [ev.crack, ev.crack + 0.05, ev.crack + 0.3], [0, 0.55, 0], clamp)}} />
              <div style={{position: "absolute", inset: 0, background: `radial-gradient(circle at 50% 35%, rgba(47,214,196,${0.5 * heal * (1 - sp(f, fps, ev.call + 0.4, 20))}), transparent 60%)`}} />
              <div style={{position: "absolute", inset: 0, background: "linear-gradient(110deg, rgba(255,255,255,0.08), transparent 35%)"}} />
              <div style={{position: "absolute", bottom: 9, left: "50%", transform: "translateX(-50%)", width: 140, height: 5, borderRadius: 3, background: "rgba(255,255,255,0.85)"}} />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

/* ---------- challenge cards, how it works, end card ---------- */
const IconCircle: React.FC<{d: string; size?: number}> = ({d, size = 96}) => (
  <div style={{width: size, height: size, borderRadius: "50%", background: GRAD, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, boxShadow: "0 0 40px rgba(47,214,196,0.35)"}}>
    <Ico d={d} size={size * 0.5} c={INK} w={2} />
  </div>
);
const Challenges: React.FC = () => {
  const d = React.useContext(Ctx); const ev = d.ev; const {f, fps, t} = useT();
  if (t < ev.b - 0.3 || t > ev.how + 0.5) return null;
  const out = sp(f, fps, ev.how - 0.15, 16); const intro = sp(f, fps, ev.b - 0.1, 14);
  const at = [ev.c1, ev.c2, ev.c3];
  const cur = t >= ev.c3 ? 2 : t >= ev.c2 ? 1 : t >= ev.c1 ? 0 : -1;
  return (
    <div style={{position: "absolute", left: 70, right: 70, top: 520, opacity: 1 - out, transform: `translateY(${-out * 90}px) scale(${1 - out * 0.05})`}}>
      <div style={{...GLASS, borderRadius: 28, padding: "24px 30px", marginBottom: 26, opacity: intro, transform: `translateY(${(1 - intro) * 40}px)`, display: "flex", alignItems: "center", gap: 22}}>
        <div style={{width: 80, height: 80, borderRadius: "50%", background: BASE, border: `2px solid ${ACC}`, display: "flex", alignItems: "center", justifyContent: "center"}}><Mark size={44} /></div>
        <div><div style={{fontFamily: "Inter", fontSize: 21, fontWeight: 700, color: ACC, letterSpacing: 3}}>{d.cardHead[0]}</div>
          <div style={{fontFamily: "Poppins", fontSize: 44, fontWeight: 800, color: TXT, letterSpacing: "-0.02em"}}>{d.cardHead[1]}</div></div>
      </div>
      {d.cards.map((c, i) => { const s = sp(f, fps, Math.min(at[i], ev.b + 0.45 + i * 0.22), 12); const on = cur === i; const lit = sp(f, fps, at[i] - 0.05, 12);
        return (
          <div key={i} style={{...GLASS, borderRadius: 28, padding: "24px 28px", marginTop: 20, display: "flex", alignItems: "center", gap: 26,
            border: `1px solid ${on ? "rgba(47,214,196,.7)" : HAIR}`, boxShadow: on ? "0 0 50px rgba(47,214,196,.25), 0 30px 70px rgba(0,0,0,.45)" : "0 30px 70px rgba(0,0,0,.4)",
            opacity: Math.min(1, s * 1.5) * (cur > i ? 0.72 : 0.42 + 0.58 * lit), filter: `saturate(${0.4 + 0.6 * lit})`, transform: `translateX(${(1 - s) * (i % 2 ? 320 : -320)}px) rotate(${(1 - s) * (i % 2 ? 6 : -6)}deg) scale(${0.97 + (on ? lit * 0.06 : 0.03)})`}}>
            <IconCircle d={IC[c.icon]} />
            <div style={{minWidth: 0}}>
              <div style={{fontFamily: "Inter", fontSize: 19, fontWeight: 700, letterSpacing: 3, color: TXT2}}>{c.micro}</div>
              <div style={{fontFamily: "Poppins", fontSize: 42, fontWeight: 800, color: TXT, lineHeight: 1.12, letterSpacing: "-0.02em"}}>{c.title}</div>
              <div style={{fontFamily: "Inter", fontSize: 28, fontWeight: 500, color: TXT2, marginTop: 4}}>{c.sub}</div>
            </div>
          </div>
        ); })}
    </div>
  );
};
const HowItWorks: React.FC = () => {
  const d = React.useContext(Ctx); const ev = d.ev; const {f, fps, t} = useT();
  if (t < ev.how - 0.1 || t > ev.cta + 0.5) return null;
  const out = sp(f, fps, ev.cta - 0.15, 16);
  const at = [ev.s1, ev.s2, ev.s3]; const ic = [IC.chat, PHONE, IC.play];
  return (
    <div style={{position: "absolute", left: 90, right: 90, top: 540, opacity: 1 - out, transform: `translateY(${-out * 80}px)`}}>
      {d.steps.map(([title, sub], i) => { const s = sp(f, fps, at[i], 12); const line = sp(f, fps, at[i] + 0.3, 20); const lit = t >= at[i];
        return (
          <div key={i} style={{position: "relative", display: "flex", alignItems: "center", gap: 30, height: 236, opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 50}px) scale(${0.9 + s * 0.1})`}}>
            <div style={{position: "relative", width: 150, height: 150, borderRadius: "50%", background: i === 2 && lit ? GRAD : "rgba(5,10,18,.6)", border: `2px solid ${ACC}`, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, boxShadow: `0 0 ${50 * s}px rgba(47,214,196,0.35)`}}>
              <Ico d={ic[i]} size={66} c={i === 2 && lit ? INK : TXT} w={1.8} />
              <div style={{position: "absolute", top: -6, left: -6, width: 48, height: 48, borderRadius: "50%", background: TXT, color: INK, fontFamily: "Poppins", fontSize: 26, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center"}}>{i + 1}</div>
            </div>
            {i < 2 && <div style={{position: "absolute", left: 73, top: 193, width: 4, height: 86 * line, background: GRAD, borderRadius: 2}} />}
            <div><div style={{fontFamily: "Poppins", fontSize: 52, fontWeight: 800, color: TXT, lineHeight: 1.1, letterSpacing: "-0.03em"}}>{title}</div>
              <div style={{fontFamily: "Inter", fontSize: 31, fontWeight: 500, color: TXT2, marginTop: 4}}>{sub}</div></div>
          </div>
        ); })}
    </div>
  );
};
const EndCard: React.FC = () => {
  const d = React.useContext(Ctx); const ev = d.ev; const {f, fps, t} = useT();
  if (t < ev.cta - 0.1) return null;
  const s = sp(f, fps, ev.cta, 13);
  const n = Math.max(0, Math.min(d.typed.length, Math.floor((t - ev.type - 0.2) / 0.055) + 1));
  const posted = sp(f, fps, ev.type + 0.3 + d.typed.length * 0.055 + 0.2, 13);
  return (
    <div style={{position: "absolute", left: 80, right: 80, top: 560, opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 60}px)`}}>
      <div style={{...GLASS, borderRadius: 40, padding: 34, boxShadow: "0 40px 90px rgba(0,0,0,0.6)"}}>
        <div style={{fontFamily: "Inter", fontSize: 18, fontWeight: 700, letterSpacing: 3, color: TXT2, textAlign: "center", marginBottom: 22}}>COMMENTS</div>
        <div style={{display: "flex", gap: 18, alignItems: "flex-start", height: posted > 0.02 ? 110 * posted : 0, overflow: "hidden", opacity: posted}}>
          <div style={{width: 70, height: 70, borderRadius: "50%", background: GRAD, flexShrink: 0}} />
          <div><div style={{fontFamily: "Inter", fontSize: 23, fontWeight: 500, color: TXT2}}>your_business · now</div>
            <div style={{fontFamily: "Poppins", fontSize: 32, fontWeight: 700, color: TXT, lineHeight: 1.25}}>{d.typed}</div></div>
        </div>
        <div style={{display: "flex", alignItems: "center", gap: 18, marginTop: posted > 0.02 ? 18 : 0}}>
          <div style={{width: 70, height: 70, borderRadius: "50%", background: "rgba(243,251,255,.12)", border: `1px solid ${HAIR}`, flexShrink: 0}} />
          <div style={{flex: 1, minHeight: 92, borderRadius: 46, border: `2px solid ${ACC}`, padding: "16px 28px", background: "rgba(0,0,0,0.3)", fontFamily: "Poppins", fontSize: 34, fontWeight: 700, color: TXT, lineHeight: 1.3, display: "flex", alignItems: "center"}}>
            <span>{posted > 0.5 ? "" : d.typed.slice(0, n)}<span style={{opacity: f % 16 < 9 ? 1 : 0, color: ACC}}>|</span></span>
          </div>
          <div style={{fontFamily: "Inter", fontSize: 32, fontWeight: 700, color: ACC}}>Post</div>
        </div>
      </div>
      <div style={{marginTop: 40, textAlign: "center"}}>
        <span style={{display: "inline-block", fontFamily: "Poppins", fontSize: 42, fontWeight: 800, color: INK, background: TXT, borderRadius: 99, padding: "22px 48px", letterSpacing: "-0.01em",
          transform: `scale(${1 + Math.sin(f / 4) * 0.025})`, boxShadow: "0 0 60px rgba(47,214,196,0.45), 0 18px 40px rgba(0,0,0,.45)"}}>{d.pill}</span>
      </div>
      <div style={{marginTop: 26, textAlign: "center", fontFamily: "Inter", fontSize: 28, fontWeight: 600, color: TXT2}}>the best one goes on a real call · <span style={{color: ACC}}>@dynamo.asi</span></div>
    </div>
  );
};

export const Break2: React.FC<{data: D}> = ({data}) => (
  <Ctx.Provider value={data}>
    <AbsoluteFill>
      <Stage />
      <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center"}}>
        <Logo /><span style={{fontFamily: "Inter", fontSize: 27, fontWeight: 600, color: TXT2}}>@dynamo.asi</span>
      </div>
      <Headline />
      <CallPhone />
      <Challenges />
      <HowItWorks />
      <EndCard />
      <Captions />
      <Audio src={staticFile(`${data.id}.wav`)} />
    </AbsoluteFill>
  </Ctx.Provider>
);
