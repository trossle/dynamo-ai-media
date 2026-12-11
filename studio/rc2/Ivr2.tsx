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

type D = {
  id: string; total: number; frames: number; beats: {t: number; kicker: string; head: string[]; acc: string}[];
  ev: Record<string, number>; groups: {w: string; t0: number; t1: number; spk: string}[][]; spoken: {k: string; t: number}[];
  pressKey: string; envMix: number[];
  ui: {left: string; right: string; bookTitle: string; bookWhen: string; waText: string; leftEnd: number; date: string; clock: string; tagL: string; tagR: string; holdLabel: string};
};
const Ctx = React.createContext<D>(null as unknown as D);
const clamp = {extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const};
const useT = () => { const f = useCurrentFrame(); const {fps} = useVideoConfig(); return {f, fps, t: f / fps}; };
const sp = (f: number, fps: number, at: number, damping = 15, mass = 0.7) => spring({frame: f - at * fps, fps, config: {damping, mass, stiffness: 140}});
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
const Logo: React.FC<{s?: number}> = ({s = 1}) => (
  <div style={{display: "flex", alignItems: "center", gap: 14 * s}}>
    <Mark size={46 * s} />
    <svg width={176 * s} height={25.4 * s} viewBox={vb} style={{color: TXT}}>{paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg>
    <span style={{fontFamily: "Poppins", fontSize: 30 * s, fontWeight: 800, color: ACC, letterSpacing: 3}}>AI</span>
  </div>
);
const Phone: React.FC<{size: number; color: string}> = ({size, color}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={color}><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z" /></svg>
);
const Ico: React.FC<{d: string; size?: number; c?: string}> = ({d, size = 34, c = "#fff"}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth={1.9} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
const IC = {
  speaker: "M4 9h4l5-4v14l-5-4H4z M16 8.5a5 5 0 0 1 0 7 M18.5 6a8.5 8.5 0 0 1 0 12",
  video: "M3 7h12v10H3z M15 10.5l6-3.5v10l-6-3.5",
  mute: "M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0z M5.5 11a6.5 6.5 0 0 0 13 0 M12 17.5V21 M4 4l16 16",
  add: "M12 5v14 M5 12h14",
  keypad: "M6 5h.01 M12 5h.01 M18 5h.01 M6 11h.01 M12 11h.01 M18 11h.01 M6 17h.01 M12 17h.01 M18 17h.01 M12 21h.01",
  note: "M9 18V6l10-2v12 M9 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0z M19 16a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0z",
  menu: "M4 6h16 M4 12h16 M4 18h10",
  spark: "M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z",
  check: "M4 12.5l5 5L20 6.5",
};

/* ---------- background: teal glow, sun, orbits, tray, grain ---------- */
const Stage: React.FC = () => {
  const d = React.useContext(Ctx); const {f, fps, t} = useT(); const ev = d.ev;
  const e = d.envMix[Math.min(f, d.frames - 1)] || 0;
  const flare = sp(f, fps, ev.rAns, 9) * (1 - sp(f, fps, ev.rAns + 0.9, 20));
  const sunX = interpolate(sp(f, fps, ev.rDial - 0.15, 18) - sp(f, fps, ev.lBack - 0.15, 18), [0, 1], [540, 700]);
  const prog = t / d.total;
  return (
    <AbsoluteFill style={{background: BASE}}>
      <AbsoluteFill style={{background: BG, transform: `scale(${1.04 + Math.sin(t / 2.4) * 0.02})`}} />
      {/* sun */}
      <div style={{position: "absolute", left: sunX - 330, top: 640, width: 660, height: 660, borderRadius: "50%",
        background: "radial-gradient(circle at 45% 40%, #6fe6f5 0%, #1fb7d8 38%, #138fb0 70%, rgba(19,143,176,0) 72%)",
        boxShadow: `0 0 ${140 + flare * 160 + e * 40}px ${40 + flare * 60}px rgba(31,183,216,${0.45 + flare * 0.3})`, opacity: 0.55 + flare * 0.25}} />
      {/* orbits */}
      <svg width={1080} height={1920} style={{position: "absolute", inset: 0}}>
        {[[540, 980, 520, 170, -8], [540, 1000, 610, 230, 6], [540, 1020, 470, 120, 14]].map(([cx, cy, rx, ry, rot], i) => (
          <ellipse key={i} cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="rgba(255,255,255,.22)" strokeWidth={2} strokeDasharray="6 14"
            strokeDashoffset={-f * (1 + i * 0.5)} transform={`rotate(${rot + Math.sin(t / 3 + i) * 2} ${cx} ${cy})`} />
        ))}
      </svg>
      {/* tray */}
      <div style={{position: "absolute", left: 60, top: 1352, width: 960, height: 170, borderRadius: "50%",
        background: "radial-gradient(ellipse at 50% 40%, #20262f 0%, #0b0e13 60%, #030406 100%)", boxShadow: "0 0 0 2px rgba(47,214,196,.35), 0 30px 80px rgba(0,0,0,.7), inset 0 6px 20px rgba(255,255,255,.06)"}} />
      <AbsoluteFill style={{background: "radial-gradient(120% 80% at 50% 45%, transparent 60%, rgba(0,0,0,0.5))"}} />
      {/* film grain */}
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
  return (
    <div key={bi} style={{position: "absolute", top: 140, left: 0, width: 1080, textAlign: "center"}}>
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

const TAGS: Record<string, string> = {I: "PHONE MENU", A: "AI AGENT", C: "CUSTOMER"};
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

/* ---------- iPhone ---------- */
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
const KEYS = [["1", ""], ["2", "ABC"], ["3", "DEF"], ["4", "GHI"], ["5", "JKL"], ["6", "MNO"], ["7", "PQRS"], ["8", "TUV"], ["9", "WXYZ"], ["*", ""], ["0", "+"], ["#", ""]];

const IPhone: React.FC<{side: "L" | "R"; x: number; focus: number}> = ({side, x, focus}) => {
  const d = React.useContext(Ctx); const ev = d.ev; const ui = d.ui; const {f, fps, t} = useT();
  const W = 430, H = 884; const L = side === "L";
  const inn = sp(f, fps, L ? -0.4 : -0.25, 15);
  const startT = L ? 0 : ev.rDial, ansT = L ? ev.lAns : ev.rAns;
  const dialing = t >= startT && t < ansT, idle = !L && t < ev.rDial, ended = !L && t >= ev.rEnd;
  let secs = Math.max(0, t - ansT);
  if (L && t > ev.lBack) secs = (ev.lBack - ansT) + Math.pow(Math.min(1, (t - ev.lBack) / (ev.cta - ev.lBack)), 1.6) * (ui.leftEnd - (ev.lBack - ansT));
  if (L && t > ev.cta) secs = ui.leftEnd + (t - ev.cta);
  if (ended) secs = ev.rEnd - ev.rAns;
  const keypadOn = L && t >= ev.lAns + 0.3 && t < ev.hold + 0.3;
  const kp = sp(f, fps, ev.lAns + 0.3, 16) * (1 - sp(f, fps, ev.hold + 0.3, 16));
  const press = L ? Math.max(0, 1 - Math.abs(t - ev.press - 0.08) / 0.18) : 0;
  const glow = (k: string) => d.spoken.reduce((m, s) => (s.k === k ? Math.max(m, Math.max(0, 1 - Math.abs(t - s.t - 0.15) / 0.45)) : m), 0);
  const onHold = L && t >= ev.hold;
  const ansPop = sp(f, fps, ansT, 12);
  const wa = !L ? sp(f, fps, ev.wa, 13) * (1 - sp(f, fps, ev.wa + 2.6, 16)) : 0;
  const ff = L && t > ev.lBack && t < ev.cta;
  const tilt = (L ? 9 : -9) * (1 - focus * 0.6);
  const ring = !L ? Math.max(0, Math.min(1, (t - ev.rAns) / 0.9)) : 0;
  return (
    <div style={{position: "absolute", left: x - W / 2, top: 520, width: W, height: H,
      transform: `translateY(${(1 - inn) * 300}px) rotateY(${tilt}deg) rotateX(4deg) scale(${(0.84 + focus * 0.16) * (0.85 + inn * 0.15)})`, filter: `brightness(${0.5 + focus * 0.5}) saturate(${0.6 + focus * 0.4})`}}>
      {!L && ring > 0 && ring < 1 && <div style={{position: "absolute", left: W / 2 - 300, top: H / 2 - 300, width: 600, height: 600, borderRadius: "50%", border: `6px solid ${ACC}`, transform: `scale(${0.4 + ring * 1.1})`, opacity: 1 - ring}} />}
      <div style={{position: "absolute", inset: 0, borderRadius: 74, background: "linear-gradient(145deg,#4a4e57,#16181c 30%,#08090b 70%,#2c2f35)", padding: 5,
        boxShadow: `0 50px 110px rgba(0,0,0,0.7), 0 0 ${focus * 90}px rgba(47,214,196,${!L ? 0.4 * focus : 0})`}}>
        <div style={{position: "absolute", inset: 5, borderRadius: 69, background: "#000", padding: 12}}>
          <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 58, overflow: "hidden", background: "#0b1220"}}>
            <div style={{position: "absolute", inset: -40, filter: "blur(4px)", background: L
              ? "radial-gradient(60% 40% at 30% 20%, rgba(120,130,150,0.45), transparent 70%), linear-gradient(170deg,#2a2f3a,#12151c 60%,#0a0c10)"
              : "radial-gradient(70% 45% at 50% 25%, #0b7f8a 0%, #06323c 60%, #04080e 100%)"}} />
            <div style={{position: "absolute", inset: 0, background: "rgba(0,0,0,0.22)"}} />
            <StatusBar clock={ui.clock} batt={64} />
            <div style={{position: "absolute", top: 14, left: "50%", transform: "translateX(-50%)", width: 120, height: 34, borderRadius: 18, background: "#000", zIndex: 6}} />
            {idle ? (
              <div style={{position: "absolute", top: 150, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Inter"}}>
                <div style={{fontSize: 22, fontWeight: 500, opacity: 0.75}}>{ui.date}</div>
                <div style={{fontSize: 118, fontWeight: 600, letterSpacing: -4, lineHeight: 1.1}}>{ui.clock}</div>
              </div>
            ) : (
              <>
                <div style={{position: "absolute", top: 96, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Inter"}}>
                  <div style={{fontSize: 20, fontWeight: 500, color: "rgba(255,255,255,0.72)", height: 28}}>
                    {dialing ? "calling…" : ended ? "Call ended" : onHold ? <span style={{display: "inline-flex", alignItems: "center", gap: 6}}><Ico d={IC.note} size={20} /> {ui.holdLabel}</span> : "connected"}
                  </div>
                  <div style={{fontSize: 40, fontWeight: 500, letterSpacing: -1, marginTop: 2, whiteSpace: "nowrap"}}>{L ? ui.left : ui.right}</div>
                  <div style={{fontSize: 30, fontWeight: 500, color: ff ? ACC : "rgba(255,255,255,0.85)", marginTop: 4, fontVariantNumeric: "tabular-nums"}}>{dialing ? "" : mmss(secs)}{ff ? "  ▶▶" : ""}</div>
                  {!L && t >= ev.rAns && (
                    <div style={{display: "inline-flex", alignItems: "center", gap: 8, marginTop: 16, padding: "8px 18px", borderRadius: 99, background: GRAD, color: INK, fontSize: 21, fontWeight: 800, letterSpacing: 1.5, fontFamily: "Poppins",
                      transform: `scale(${0.4 + ansPop * 0.6})`, opacity: Math.min(1, ansPop * 1.4), boxShadow: `0 0 ${40 * ansPop}px rgba(47,214,196,0.8)`}}>
                      {ended ? <><Ico d={IC.check} size={22} c={INK} /> BOOKED</> : "ANSWERED BY DYNAMO AI"}
                    </div>
                  )}
                </div>
                {L && kp > 0.01 && (
                  <div style={{position: "absolute", left: 0, right: 0, top: 290, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 18, padding: "0 48px", justifyItems: "center", opacity: kp, transform: `translateY(${(1 - kp) * 40}px)`}}>
                    {KEYS.map(([k, sub], i) => { const p = k === d.pressKey ? press : 0; const gl = glow(k);
                      return (
                        <div key={i} style={{width: 86, height: 86, borderRadius: "50%", background: `rgba(255,255,255,${0.18 + gl * 0.22 + p * 0.6})`, boxShadow: gl > 0.05 ? `0 0 ${24 * gl}px rgba(255,255,255,.5)` : "none",
                          display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", color: p > 0.3 ? "#111" : "#fff", fontFamily: "Inter", transform: `scale(${1 - p * 0.08 + gl * 0.05})`}}>
                          <div style={{fontSize: 38, fontWeight: 400, lineHeight: 1}}>{k}</div><div style={{fontSize: 11, fontWeight: 600, letterSpacing: 2, height: 13}}>{sub}</div>
                        </div>); })}
                  </div>
                )}
                {!keypadOn && !dialing && !ended && (
                  <div style={{position: "absolute", left: 0, right: 0, bottom: 64, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 26, padding: "0 20px", justifyItems: "center", opacity: L ? 1 - kp : ansPop}}>
                    <Btn d={IC.speaker} label="speaker" on={!L} /><Btn d={IC.video} label="FaceTime" /><Btn d={IC.mute} label="mute" />
                    <Btn d={IC.add} label="add" /><Btn label="end" red><div style={{transform: "rotate(135deg)"}}><Phone size={40} color="#fff" /></div></Btn><Btn d={IC.keypad} label="keypad" />
                  </div>
                )}
                {(dialing || keypadOn) && (
                  <div style={{position: "absolute", left: 0, right: 0, bottom: 64, display: "flex", justifyContent: "center"}}>
                    <div style={{width: 84, height: 84, borderRadius: "50%", background: "#EB4B4B", display: "flex", alignItems: "center", justifyContent: "center"}}><div style={{transform: "rotate(135deg)"}}><Phone size={40} color="#fff" /></div></div>
                  </div>
                )}
                {ended && (
                  <div style={{position: "absolute", left: 26, right: 26, bottom: 70, ...GLASS, borderRadius: 28, padding: "22px 24px", fontFamily: "Inter", color: TXT}}>
                    <div style={{display: "flex", alignItems: "center", gap: 10}}>
                      <div style={{width: 34, height: 34, borderRadius: "50%", background: GRAD, display: "flex", alignItems: "center", justifyContent: "center"}}><Ico d={IC.check} size={20} c={INK} /></div>
                      <div style={{fontSize: 16, fontWeight: 700, color: ACC, letterSpacing: 2}}>BOOKING</div>
                    </div>
                    <div style={{fontFamily: "Poppins", fontSize: 28, fontWeight: 700, marginTop: 8}}>{ui.bookTitle}</div>
                    <div style={{fontSize: 22, fontWeight: 500, color: TXT2}}>{ui.bookWhen}</div>
                  </div>
                )}
              </>
            )}
            {!L && wa > 0.01 && (
              <div style={{position: "absolute", left: 14, right: 14, top: 12, borderRadius: 26, background: "rgba(245,245,247,0.96)", padding: "16px 18px", display: "flex", gap: 14, alignItems: "center", transform: `translateY(${(1 - wa) * -160}px)`, zIndex: 9, boxShadow: "0 12px 30px rgba(0,0,0,0.4)"}}>
                <div style={{width: 58, height: 58, borderRadius: 14, background: "#25D366", display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0}}>
                  <svg width="36" height="36" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z" /></svg>
                </div>
                <div style={{fontFamily: "Inter", minWidth: 0}}>
                  <div style={{fontSize: 19, fontWeight: 700, color: "#111"}}>{ui.right} <span style={{fontWeight: 500, color: "#888"}}>· now</span></div>
                  <div style={{fontSize: 17, fontWeight: 500, color: "#333", whiteSpace: "nowrap"}}>{ui.waText}</div>
                </div>
              </div>
            )}
            <div style={{position: "absolute", inset: 0, background: `linear-gradient(${115 + tilt}deg, rgba(255,255,255,0.08), transparent 35%)`}} />
            <div style={{position: "absolute", bottom: 9, left: "50%", transform: "translateX(-50%)", width: 140, height: 5, borderRadius: 3, background: "rgba(255,255,255,0.85)"}} />
          </div>
        </div>
      </div>
    </div>
  );
};

const SideTag: React.FC<{x: number; label: string; sub: string; teal?: boolean; focus: number}> = ({x, label, sub, teal, focus}) => (
  <div style={{position: "absolute", left: x - 190, width: 380, top: 432, display: "flex", justifyContent: "center", opacity: 0.45 + focus * 0.55, transform: `scale(${0.92 + focus * 0.08})`}}>
    <div style={{...GLASS, borderRadius: 18, padding: "10px 18px 10px 12px", display: "flex", alignItems: "center", gap: 12}}>
      <div style={{width: 44, height: 44, borderRadius: "50%", background: teal ? GRAD : "rgba(255,255,255,.14)", display: "flex", alignItems: "center", justifyContent: "center"}}><Ico d={teal ? IC.spark : IC.menu} size={24} c={teal ? INK : TXT} /></div>
      <div style={{textAlign: "left"}}>
        <div style={{fontFamily: "Inter", fontSize: 15, fontWeight: 700, letterSpacing: 2.5, color: TXT2}}>{label}</div>
        <div style={{fontFamily: "Poppins", fontSize: 25, fontWeight: 700, color: TXT, marginTop: -2}}>{sub}</div>
      </div>
    </div>
  </div>
);

const CommentCard: React.FC = () => {
  const d = React.useContext(Ctx); const ev = d.ev; const {f, fps, t} = useT();
  const s = sp(f, fps, ev.comment - 0.05, 13);
  const typed = "TRIAL".slice(0, Math.max(0, Math.floor((t - ev.comment - 0.35) / 0.12) + 1));
  const posted = sp(f, fps, ev.comment + 1.1, 13); const dm = sp(f, fps, ev.dm, 12);
  if (t < ev.comment - 0.1) return null;
  return (
    <div style={{position: "absolute", left: 90, top: 560, width: 900, opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 60}px)`}}>
      <div style={{...GLASS, borderRadius: 40, boxShadow: "0 40px 90px rgba(0,0,0,0.6)", padding: 34}}>
        <div style={{fontFamily: "Inter", fontSize: 18, fontWeight: 700, letterSpacing: 3, color: TXT2, textAlign: "center", marginBottom: 22}}>COMMENTS</div>
        <div style={{display: "flex", gap: 20, alignItems: "center", height: 96, opacity: posted, transform: `translateY(${(1 - posted) * 30}px)`}}>
          <div style={{width: 74, height: 74, borderRadius: "50%", background: GRAD}} />
          <div><div style={{fontFamily: "Inter", fontSize: 25, fontWeight: 500, color: TXT2}}>your_business · now</div><div style={{fontFamily: "Poppins", fontSize: 42, fontWeight: 800, color: TXT}}>TRIAL</div></div>
        </div>
        <div style={{display: "flex", alignItems: "center", marginTop: 20, height: 100, borderRadius: 99, border: `2px solid ${ACC}`, padding: "0 36px", background: "rgba(0,0,0,0.3)"}}>
          <div style={{flex: 1, fontFamily: "Poppins", fontSize: 44, fontWeight: 800, color: TXT, letterSpacing: 2}}>{posted > 0.5 ? "" : typed}<span style={{opacity: f % 16 < 9 ? 1 : 0, color: ACC}}>|</span></div>
          <div style={{fontFamily: "Inter", fontSize: 34, fontWeight: 700, color: ACC}}>Post</div>
        </div>
      </div>
      <div style={{marginTop: 30, display: "flex", gap: 20, alignItems: "flex-end", opacity: Math.min(1, dm * 1.5), transform: `translateY(${(1 - dm) * 50}px) scale(${0.9 + dm * 0.1})`, transformOrigin: "left bottom"}}>
        <div style={{width: 84, height: 84, borderRadius: "50%", background: BASE, border: `2px solid ${ACC}`, display: "flex", alignItems: "center", justifyContent: "center"}}><Mark size={48} /></div>
        <div style={{...GLASS, borderRadius: "34px 34px 34px 8px", padding: "26px 32px", maxWidth: 720}}>
          <div style={{fontFamily: "Inter", fontSize: 32, fontWeight: 600, color: TXT, lineHeight: 1.3}}>Here's your free 10-minute trial of Dynamo AI</div>
          <div style={{marginTop: 18, background: TXT, color: INK, fontFamily: "Poppins", fontSize: 34, fontWeight: 800, borderRadius: 99, padding: "16px 0", textAlign: "center"}}>Start free trial</div>
        </div>
      </div>
    </div>
  );
};

export const Ivr2: React.FC<{data: D}> = ({data}) => {
  const {f, fps, t} = useT(); const ev = data.ev;
  const toR = sp(f, fps, ev.rDial - 0.15, 18) - sp(f, fps, ev.lBack - 0.15, 18);
  const toL = sp(f, fps, ev.lAns - 0.2, 18) * (1 - toR);
  const both = 1 - sp(f, fps, ev.lAns - 0.2, 18);
  const ctaS = sp(f, fps, ev.comment - 0.1, 16);
  const fL = Math.max(both * 0.85, toL), fR = Math.max(both * 0.85, toR);
  const cam = interpolate(toR - toL, [-1, 1], [40, -40]);
  const push = interpolate(t, [0, data.total], [1, 1.05], clamp) + sp(f, fps, ev.rAns, 14) * 0.025 * (1 - sp(f, fps, ev.rAns + 1.2, 20));
  return (
    <Ctx.Provider value={data}>
      <AbsoluteFill>
        <Stage />
        <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center"}}>
          <Logo /><span style={{fontFamily: "Inter", fontSize: 27, fontWeight: 600, color: TXT2}}>@dynamo.asi</span>
        </div>
        <Headline />
        <div style={{position: "absolute", inset: 0, perspective: 2400, transform: `translateX(${cam}px) scale(${push})`, opacity: 1 - ctaS * 0.8, filter: `blur(${ctaS * 6}px)`}}>
          <SideTag x={290} label={data.ui.tagL} sub="phone menu" focus={fL} />
          <SideTag x={790} label={data.ui.tagR} sub="Dynamo AI" teal focus={fR} />
          <IPhone side="L" x={290} focus={fL} />
          <IPhone side="R" x={790} focus={fR} />
        </div>
        <CommentCard />
        <div style={{position: "absolute", bottom: 40, left: 0, right: 0, textAlign: "center", fontFamily: "Inter", fontSize: 23, fontWeight: 600, color: "rgba(243,251,255,.55)"}}>Dramatization · AI voices · example calls</div>
        <Captions />
        <Audio src={staticFile(`${data.id}.wav`)} />
      </AbsoluteFill>
    </Ctx.Provider>
  );
};
