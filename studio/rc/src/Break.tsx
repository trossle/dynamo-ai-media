import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/fonts";
import data from "./break.json";
import word from "./word.json";

[500, 600, 700, 800].forEach((w) =>
  loadFont({family: "Poppins", url: staticFile(`fonts/poppins-latin-${w}-normal.woff2`), weight: String(w)}),
);
const TEAL = "#12D8D0", CYAN = "#0BB2E0", BLUE = "#1670E0", NAVY = "#071320", INK = "#0B1B2E";
const GRAD = `linear-gradient(100deg, ${TEAL}, ${CYAN} 50%, ${BLUE})`;
const ev = data.ev as Record<string, number>;
const clamp = {extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const};
const hash = (a: number, b: number, c = 0) => { const x = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return x - Math.floor(x); };
const useT = () => { const f = useCurrentFrame(); const {fps} = useVideoConfig(); return {f, fps, t: f / fps}; };
const sp = (f: number, fps: number, at: number, damping = 15, mass = 0.7) => spring({frame: f - at * fps, fps, config: {damping, mass, stiffness: 140}});
const vb = (word as {vb: string}).vb; const paths = (word as {paths: string[]}).paths;

const Mark: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size * 0.92} viewBox="218 229 678 626">
    <defs><linearGradient id="lg2" gradientUnits="userSpaceOnUse" x1="219" y1="230" x2="894" y2="853"><stop offset="0" stopColor={TEAL} /><stop offset=".45" stopColor={CYAN} /><stop offset="1" stopColor={BLUE} /></linearGradient></defs>
    <g fill="url(#lg2)">
      <rect x="272" y="230" width="89" height="623" /><rect x="272" y="230" width="311" height="89" /><rect x="272" y="764" width="311" height="89" />
      <path d="M582.5 230 A311.5 311.5 0 0 1 582.5 853 L582.5 764 A222.5 222.5 0 0 0 582.5 319 Z" />
      <rect x="219" y="408" width="54" height="87" /><rect x="219" y="588" width="54" height="87" /><rect x="451" y="408" width="390" height="87" /><rect x="451" y="588" width="390" height="87" />
    </g>
  </svg>
);
const Phone: React.FC<{size: number; color: string}> = ({size, color}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={color}><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z" /></svg>
);
const Check: React.FC<{size: number; color: string}> = ({size, color}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="3.4" strokeLinecap="round" strokeLinejoin="round"><path d="M4 12.5l5 5L20 6.5" /></svg>
);
const Ico: React.FC<{d: string; size?: number}> = ({d, size = 34}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth={1.9} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
const IC = {
  speaker: "M4 9h4l5-4v14l-5-4H4z M16 8.5a5 5 0 0 1 0 7 M18.5 6a8.5 8.5 0 0 1 0 12",
  video: "M3 7h12v10H3z M15 10.5l6-3.5v10l-6-3.5",
  mute: "M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0z M5.5 11a6.5 6.5 0 0 0 13 0 M12 17.5V21 M4 4l16 16",
  add: "M12 5v14 M5 12h14",
  keypad: "M6 5h.01 M12 5h.01 M18 5h.01 M6 11h.01 M12 11h.01 M18 11h.01 M6 17h.01 M12 17h.01 M18 17h.01 M12 21h.01",
  note: "M9 18V6l10-2v12 M9 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0z M19 16a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0z",
};
const mmss = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;

/* ---------- background, headline, captions (same system as the real-call reels) ---------- */
const Background: React.FC = () => {
  const {f, t} = useT();
  const e = (data.envMix as number[])[Math.min(f, data.frames - 1)] || 0;
  const prog = t / data.total; const tiles = [];
  for (let r = 0; r < 6; r++) for (let c = 0; c < 18; c++) {
    const step = Math.floor(f / 5); const on = hash(c, r, step) < 0.1 + prog * 0.3 + e * 0.25 && hash(c, r, 99) < 0.75; const k = hash(c, r, step + 3);
    tiles.push(<div key={`${r}-${c}`} style={{position: "absolute", left: c * 60, top: r * 60, width: 46, height: 46, borderRadius: 8, background: on ? (k > 0.6 ? TEAL : k > 0.3 ? CYAN : BLUE) : "rgba(255,255,255,0.025)", opacity: on ? 0.3 + k * 0.5 : 1}} />);
  }
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <AbsoluteFill style={{background: `radial-gradient(900px 700px at 50% ${40 + Math.sin(t / 3) * 3}%, rgba(11,178,224,0.18), transparent 70%), radial-gradient(700px 600px at 15% 95%, rgba(22,112,224,0.25), transparent 70%)`}} />
      <AbsoluteFill style={{backgroundImage: "linear-gradient(rgba(255,255,255,0.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.035) 1px, transparent 1px)", backgroundSize: "60px 60px", backgroundPosition: `0 ${-(f * 0.6) % 60}px`}} />
      <div style={{position: "absolute", left: 10, top: 1560, width: 1080, height: 360, WebkitMaskImage: "linear-gradient(transparent, #000 45%)", maskImage: "linear-gradient(transparent, #000 45%)"}}>{tiles}</div>
      <AbsoluteFill style={{background: "radial-gradient(120% 80% at 50% 45%, transparent 55%, rgba(0,0,0,0.55))"}} />
      <div style={{position: "absolute", left: 0, top: 0, height: 8, width: `${prog * 100}%`, background: GRAD}} />
    </AbsoluteFill>
  );
};
const Headline: React.FC = () => {
  const {f, fps, t} = useT();
  const beats = data.beats as {t: number; kicker: string; head: string[]; acc: string}[];
  let bi = 0; beats.forEach((b, i) => { if (t >= b.t) bi = i; });
  const b = {...beats[bi], t: bi === 0 ? -0.5 : beats[bi].t};
  const longest = Math.max(...b.head.map((l) => l.length)); const size = Math.min(92, 940 / (longest * 0.66));
  return (
    <div key={bi} style={{position: "absolute", top: 138, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
      <div style={{fontSize: 36, fontWeight: 600, color: "rgba(255,255,255,0.62)", opacity: sp(f, fps, b.t, 20), transform: `translateY(${(1 - sp(f, fps, b.t, 20)) * 20}px)`}}>{b.kicker}</div>
      {b.head.map((line, li) => { const s = sp(f, fps, b.t + 0.08 + li * 0.09, 13);
        return (<div key={li} style={{fontSize: size, fontWeight: 800, color: "#fff", letterSpacing: -2, lineHeight: 1.12, marginTop: li ? 0 : 6, opacity: Math.min(1, s * 1.4), transform: `translateY(${(1 - s) * 50}px) scale(${0.9 + s * 0.1})`}}>
          {line.split(" ").map((w, wi) => { const isAcc = w.replace(/[“”]/g, "") === b.acc; const a = sp(f, fps, b.t + 0.35 + li * 0.09, 11);
            return isAcc ? <span key={wi} style={{display: "inline-block", margin: "0 12px", padding: "0 22px", borderRadius: 18, background: GRAD, color: INK, transform: `rotate(${-2.5 * a}deg) scale(${0.85 + a * 0.15})`, boxShadow: `0 0 ${50 * a}px rgba(18,216,208,0.55)`}}>{w}</span> : <span key={wi} style={{display: "inline-block", margin: "0 10px"}}>{w}</span>; })}
        </div>); })}
    </div>
  );
};
const TAGS: Record<string, string> = {A: "NEHA · AI · REAL CALL"};
const Captions: React.FC = () => {
  const {f, fps, t} = useT();
  const groups = data.groups as {w: string; t0: number; t1: number; spk: string}[][];
  let gi = -1; groups.forEach((g, i) => { if (t >= g[0].t0 - 0.05) gi = i; });
  if (gi < 0) return null; const g = groups[gi]; if (t > g[g.length - 1].t1 + 0.7) return null;
  const spk = g[0].spk; const s = sp(f, fps, g[0].t0 - 0.05, 16, 0.5);
  return (
    <div style={{position: "absolute", top: 1500, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
      {spk !== "V" && <div style={{display: "inline-block", fontSize: 26, fontWeight: 700, letterSpacing: 3, padding: "6px 18px", borderRadius: 99, marginBottom: 10, color: spk === "A" ? INK : "#fff", background: spk === "A" ? GRAD : "rgba(255,255,255,0.16)"}}>{TAGS[spk]}</div>}
      <div style={{fontSize: 62, fontWeight: 800, transform: `scale(${0.92 + s * 0.08})`, textShadow: "0 4px 24px rgba(0,0,0,0.8)"}}>
        {g.map((w, i) => { const said = t >= w.t0 - 0.03; const cur = said && (i === g.length - 1 || t < g[i + 1].t0 - 0.03);
          return <span key={i} style={{display: "inline-block", margin: "0 9px", color: cur ? TEAL : said ? "#fff" : "rgba(255,255,255,0.38)", transform: `translateY(${cur ? -4 : 0}px)`}}>{w.w}</span>; })}
      </div>
    </div>
  );
};

/* ---------- iPhone ---------- */
const StatusBar: React.FC<{clock: string; batt: number}> = ({clock, batt}) => (
  <div style={{position: "absolute", top: 16, left: 0, right: 0, height: 40, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 30px 0 42px", color: "#fff", fontFamily: "Poppins", zIndex: 5}}>
    <div style={{fontSize: 22, fontWeight: 600}}>{clock}</div>
    <div style={{display: "flex", alignItems: "center", gap: 6}}>
      <div style={{display: "flex", alignItems: "flex-end", gap: 2.5, height: 15}}>{[6, 9, 12, 15].map((h, i) => <div key={i} style={{width: 4, height: h, borderRadius: 1.2, background: "#fff"}} />)}</div>
      <div style={{fontSize: 16, fontWeight: 600}}>5G</div>
      <div style={{position: "relative", width: 34, height: 16, border: "2px solid rgba(255,255,255,0.55)", borderRadius: 5, padding: 1.5}}><div style={{width: `${batt}%`, height: "100%", borderRadius: 2.5, background: "#fff"}} /></div>
    </div>
  </div>
);
const Btn: React.FC<{d?: string; label: string; red?: boolean; on?: boolean; size?: number; children?: React.ReactNode}> = ({d, label, red, on, size = 84, children}) => (
  <div style={{display: "flex", flexDirection: "column", alignItems: "center", gap: 8, width: 120}}>
    <div style={{width: size, height: size, borderRadius: "50%", background: red ? "#EB4B4B" : on ? "#fff" : "rgba(255,255,255,0.22)", display: "flex", alignItems: "center", justifyContent: "center"}}>{children || (d && <Ico d={d} />)}</div>
    <div style={{fontSize: 17, fontWeight: 500, color: "#fff", fontFamily: "Poppins"}}>{label}</div>
  </div>
);
const CRACKS = ["M230 300 L190 360 L205 420 L150 500", "M230 300 L290 350 L330 340 L400 420", "M230 300 L240 230 L210 160 L230 90", "M230 300 L170 280 L90 300 L30 270", "M205 420 L260 470 L250 560", "M290 350 L300 280 L360 240"];
const CallPhone: React.FC = () => {
  const {f, fps, t} = useT();
  const W = 470, H = 966;
  const inn = sp(f, fps, -0.4, 15);
  const crack = sp(f, fps, ev.crack, 9);
  const heal = sp(f, fps, ev.call - 0.3, 14);
  const cr = crack * (1 - heal);
  const shake = t > ev.crack && t < ev.crack + 0.35 ? Math.sin(f * 3.1) * 16 * (1 - (t - ev.crack) / 0.35) : 0;
  const out = sp(f, fps, ev.turn - 0.15, 15);
  const env = (data.envCall as number[])[Math.min(f, data.frames - 1)] || 0;
  const secs = Math.floor(14 + t);
  const rgb = cr * 8;
  return (
    <div style={{position: "absolute", left: 540 - W / 2, top: 480, width: W, height: H, perspective: 2200, opacity: 1 - out}}>
      <div style={{position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: `translateY(${(1 - inn) * 280 + out * 200}px) translateX(${shake}px) rotateY(${interpolate(inn, [0, 1], [22, -6]) + Math.sin(t / 2) * 2}deg) rotateX(5deg) rotateZ(${shake * 0.15}deg) scale(${(0.86 + inn * 0.14) * (1 - out * 0.2)})`}}>
        <div style={{position: "absolute", inset: 0, borderRadius: 80, background: "linear-gradient(145deg,#5b5e66,#1d1e22 30%,#0c0c0e 70%,#3a3c42)", padding: 5, boxShadow: `0 60px 120px rgba(0,0,0,0.7), 0 0 ${60 + env * 80}px rgba(18,216,208,${0.15 + env * 0.3})`}}>
          <div style={{position: "absolute", inset: 5, borderRadius: 75, background: "#000", padding: 13}}>
            <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 63, overflow: "hidden", background: "#0b1220"}}>
              <div style={{position: "absolute", inset: -40, background: "radial-gradient(60% 40% at 30% 20%, rgba(11,178,224,0.55), transparent 70%), radial-gradient(60% 45% at 80% 75%, rgba(22,112,224,0.6), transparent 70%), linear-gradient(170deg,#18304d,#0a1424 55%,#060b14)", filter: "blur(4px)"}} />
              <div style={{position: "absolute", inset: 0, background: "rgba(0,0,0,0.3)"}} />
              <StatusBar clock="2:16" batt={81} />
              <div style={{position: "absolute", top: 14, left: "50%", transform: "translateX(-50%)", width: 190, height: 36, borderRadius: 19, background: "#000", zIndex: 6, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 14px"}}>
                <div style={{width: 20, height: 20, borderRadius: "50%", background: "#2BC46B"}} /><div style={{fontSize: 16, fontWeight: 600, color: "#2BC46B", fontFamily: "Poppins"}}>{mmss(secs)}</div>
              </div>
              <div style={{position: "absolute", top: 110, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Poppins", transform: `translateX(${rgb}px)`, textShadow: rgb > 0.5 ? `${-rgb}px 0 rgba(255,0,80,0.7), ${rgb}px 0 rgba(0,255,255,0.7)` : "none"}}>
                <div style={{fontSize: 22, fontWeight: 500, color: "rgba(255,255,255,0.72)"}}>{mmss(secs)}</div>
                <div style={{fontSize: 58, fontWeight: 500, letterSpacing: -1}}>Neha</div>
                <div style={{fontSize: 24, fontWeight: 500, color: "rgba(255,255,255,0.72)"}}>Dynamo AI</div>
                <div style={{display: "inline-block", marginTop: 18, padding: "9px 20px", borderRadius: 99, background: GRAD, color: INK, fontSize: 24, fontWeight: 800, letterSpacing: 2}}>AI AGENT</div>
              </div>
              <div style={{position: "absolute", left: 0, right: 0, top: 400, display: "flex", alignItems: "center", justifyContent: "center", gap: 6, height: 120}}>
                {Array.from({length: 30}).map((_, i) => { const h = 8 + Math.pow(env, 0.7) * 100 * (0.55 + hash(i, Math.floor(f / 2)) * 0.45);
                  return <div key={i} style={{width: 9, height: h, borderRadius: 5, background: `linear-gradient(${TEAL}, ${BLUE})`, opacity: 0.4 + (i / 29) * 0.6}} />; })}
              </div>
              <div style={{position: "absolute", left: 0, right: 0, bottom: 64, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 26, padding: "0 20px", justifyItems: "center"}}>
                <Btn d={IC.speaker} label="speaker" on /><Btn d={IC.video} label="FaceTime" /><Btn d={IC.mute} label="mute" />
                <Btn d={IC.add} label="add" /><Btn label="end" red><div style={{transform: "rotate(135deg)"}}><Phone size={40} color="#fff" /></div></Btn><Btn d={IC.keypad} label="keypad" />
              </div>
              {/* crack overlay */}
              <svg width="100%" height="100%" viewBox="0 0 440 940" style={{position: "absolute", inset: 0, opacity: cr}}>
                {CRACKS.map((d, i) => <path key={i} d={d} fill="none" stroke="rgba(255,255,255,0.9)" strokeWidth={2.2} strokeDasharray="600" strokeDashoffset={600 * (1 - Math.min(1, crack * 1.4))} />)}
                <circle cx="230" cy="300" r={18 * crack} fill="rgba(255,255,255,0.35)" />
              </svg>
              <div style={{position: "absolute", inset: 0, background: "#fff", opacity: interpolate(t, [ev.crack, ev.crack + 0.05, ev.crack + 0.3], [0, 0.5, 0], clamp)}} />
              <div style={{position: "absolute", bottom: 9, left: "50%", transform: "translateX(-50%)", width: 140, height: 5, borderRadius: 3, background: "rgba(255,255,255,0.85)"}} />
            </div>
          </div>
        </div>
      </div>
      <div style={{position: "absolute", left: 0, right: 0, top: -46, textAlign: "center", fontFamily: "Poppins", fontSize: 24, fontWeight: 600, color: "rgba(255,255,255,0.6)", opacity: interpolate(t, [ev.call - 0.2, ev.call + 0.2], [0, 1], clamp)}}>Real call with Dynamo AI · demo call by our team</div>
    </div>
  );
};
const LineIcon: React.FC<{d: string}> = ({d}) => (<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke={INK} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>);
const CH_ICONS = {
  tag: "M3 12V4h8l10 10-8 8z M7.5 8.5h.01",
  flame: "M12 22c4 0 7-3 7-7 0-4-3-6-4-9-1 2-2 3-4 3 0-2-1-4-2-5 0 4-4 6-4 11 0 4 3 7 7 7z",
  lang: "M4 5h9 M8.5 3v2 M6 5c0 4 3 7 6 8 M11 5c0 4-3 7-6 8 M13 21l4-9 4 9 M14.5 18h5",
  chat: "M4 5h16v11H9l-5 4z",
  phone: "M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z",
  play: "M7 4l13 8-13 8z",
};
const glass: React.CSSProperties = {background: "linear-gradient(180deg, rgba(20,38,62,0.96), rgba(11,24,42,0.96))", border: "1.5px solid rgba(255,255,255,0.10)", borderRadius: 40, boxShadow: "0 40px 90px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.08)"};
const Challenges: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.turn - 0.2 || t > ev.how + 0.4) return null;
  const out = sp(f, fps, ev.how - 0.15, 16);
  const items = [[ev.c1, CH_ICONS.tag, "Haggle hard on price", "“Itna mehenga? Aadhe mein do!”"], [ev.c2, CH_ICONS.flame, "Be an angry customer", "“Wrong order aaya hai, abhi solve karo!”"], [ev.c3, CH_ICONS.lang, "Switch language mid-call", "Start in Hindi, finish in Tamil"]] as const;
  const intro = sp(f, fps, ev.turn, 14);
  return (
    <div style={{position: "absolute", left: 80, right: 80, top: 520, fontFamily: "Poppins", opacity: 1 - out, transform: `translateY(${-out * 80}px)`}}>
      <div style={{...glass, padding: "28px 34px", marginBottom: 28, opacity: intro, transform: `translateY(${(1 - intro) * 40}px)`, display: "flex", alignItems: "center", gap: 22}}>
        <div style={{width: 78, height: 78, borderRadius: "50%", background: INK, border: `3px solid ${TEAL}`, display: "flex", alignItems: "center", justifyContent: "center"}}><Mark size={42} /></div>
        <div><div style={{fontSize: 24, fontWeight: 700, color: TEAL, letterSpacing: 2}}>YOUR CHALLENGE</div><div style={{fontSize: 38, fontWeight: 800, color: "#fff"}}>Play the toughest customer</div></div>
      </div>
      {items.map(([at, ic, title, sub], i) => { const s = sp(f, fps, at, 12);
        return (
          <div key={i} style={{...glass, padding: "26px 30px", marginTop: 22, display: "flex", alignItems: "center", gap: 26, opacity: Math.min(1, s * 1.5), transform: `translateX(${(1 - s) * (i % 2 ? 300 : -300)}px) rotate(${(1 - s) * (i % 2 ? 6 : -6)}deg)`}}>
            <div style={{width: 104, height: 104, borderRadius: 28, background: GRAD, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, boxShadow: "0 0 40px rgba(18,216,208,0.35)"}}><LineIcon d={ic} /></div>
            <div><div style={{fontSize: 42, fontWeight: 800, color: "#fff", lineHeight: 1.15}}>{title}</div><div style={{fontSize: 30, fontWeight: 500, color: "rgba(255,255,255,0.65)", marginTop: 4}}>{sub}</div></div>
          </div>
        ); })}
    </div>
  );
};
const HowItWorks: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.how - 0.1 || t > ev.end + 0.4) return null;
  const out = sp(f, fps, ev.end - 0.15, 16);
  const steps = [[ev.s1, CH_ICONS.chat, "You comment", "your toughest call"], [ev.s2, CH_ICONS.phone, "We call our AI", "on a real phone call"], [ev.s3, CH_ICONS.play, "Result posted here", "and we tag you"]] as const;
  return (
    <div style={{position: "absolute", left: 90, right: 90, top: 530, fontFamily: "Poppins", opacity: 1 - out}}>
      {steps.map(([at, ic, title, sub], i) => { const s = sp(f, fps, at, 12); const line = sp(f, fps, at + 0.3, 20);
        return (
          <div key={i} style={{position: "relative", display: "flex", alignItems: "center", gap: 30, height: 230, opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 50}px) scale(${0.9 + s * 0.1})`}}>
            <div style={{position: "relative", width: 150, height: 150, borderRadius: "50%", background: i === 2 ? GRAD : "rgba(255,255,255,0.08)", border: `3px solid ${TEAL}`, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, boxShadow: `0 0 ${50 * s}px rgba(18,216,208,0.4)`}}>
              <svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke={i === 2 ? INK : "#fff"} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d={ic} /></svg>
              <div style={{position: "absolute", top: -6, left: -6, width: 48, height: 48, borderRadius: "50%", background: "#fff", color: INK, fontSize: 26, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center"}}>{i + 1}</div>
            </div>
            {i < 2 && <div style={{position: "absolute", left: 73, top: 190, width: 4, height: 80 * line, background: GRAD, borderRadius: 2}} />}
            <div><div style={{fontSize: 52, fontWeight: 800, color: "#fff", lineHeight: 1.1}}>{title}</div><div style={{fontSize: 32, fontWeight: 500, color: "rgba(255,255,255,0.6)"}}>{sub}</div></div>
          </div>
        ); })}
    </div>
  );
};
const EndCard: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.end - 0.1) return null;
  const s = sp(f, fps, ev.end, 13);
  const txt = "Act like a customer whose AC died in May";
  const n = Math.max(0, Math.min(txt.length, Math.floor((t - ev.type - 0.2) / 0.075) + 1));
  return (
    <div style={{position: "absolute", left: 80, right: 80, top: 560, fontFamily: "Poppins", opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 60}px)`}}>
      <div style={{...glass, padding: 34}}>
        <div style={{fontSize: 30, fontWeight: 700, color: "rgba(255,255,255,0.55)", textAlign: "center", marginBottom: 26}}>Comments</div>
        <div style={{display: "flex", gap: 18, alignItems: "center"}}>
          <div style={{width: 74, height: 74, borderRadius: "50%", background: "linear-gradient(135deg,#0BB2E0,#1670E0)", flexShrink: 0}} />
          <div style={{flex: 1, minHeight: 100, borderRadius: 34, border: `2px solid ${TEAL}`, padding: "18px 26px", background: "rgba(0,0,0,0.3)", fontSize: 38, fontWeight: 700, color: "#fff", lineHeight: 1.3}}>
            {txt.slice(0, n)}<span style={{opacity: f % 16 < 9 ? 1 : 0, color: TEAL}}>|</span>
          </div>
        </div>
        <div style={{display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: 22}}>
          <div style={{fontSize: 26, fontWeight: 500, color: "rgba(255,255,255,0.5)"}}>your challenge goes here</div>
          <div style={{fontSize: 36, fontWeight: 800, color: CYAN}}>Post</div>
        </div>
      </div>
      <div style={{marginTop: 34, textAlign: "center"}}>
        <span style={{display: "inline-block", fontSize: 40, fontWeight: 800, color: INK, background: GRAD, borderRadius: 99, padding: "20px 44px", transform: `scale(${1 + Math.sin(f / 4) * 0.03})`, boxShadow: "0 0 60px rgba(18,216,208,0.5)"}}>Comment your toughest call</span>
      </div>
    </div>
  );
};
export const Break: React.FC = () => (
  <AbsoluteFill>
    <Background />
    <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Poppins"}}>
      <div style={{display: "flex", alignItems: "center", gap: 14}}><Mark size={46} /><svg width={176} height={25.4} viewBox={vb} style={{color: "#fff"}}>{paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg><span style={{fontSize: 30, fontWeight: 800, color: TEAL, letterSpacing: 3}}>AI</span></div>
      <span style={{fontSize: 28, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>@dynamo.asi</span>
    </div>
    <Headline />
    <CallPhone />
    <Challenges />
    <HowItWorks />
    <EndCard />
    <Captions />
    <Audio src={staticFile("break.wav")} />
  </AbsoluteFill>
);
