import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/fonts";
import data from "./give.json";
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
    <div style={{position: "absolute", top: 1640, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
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

const glass: React.CSSProperties = {background: "linear-gradient(180deg, rgba(20,38,62,0.96), rgba(11,24,42,0.96))", border: "1.5px solid rgba(255,255,255,0.10)", borderRadius: 40, boxShadow: "0 40px 90px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.08)"};
const SI = {
  store: "M3 9l1.5-5h15L21 9 M3 9v11h18V9 M3 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3 M9 20v-5h6v5",
  user: "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M4 21c0-4 3.6-6 8-6s8 2 8 6",
  at: "M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0z M16 12v1.5a2.5 2.5 0 0 0 5 0V12a9 9 0 1 0-3.5 7.1",
  send: "M22 2L11 13 M22 2l-7 20-4-9-9-4z",
  cal: "M4 6h16v15H4z M4 10h16 M8 3v5 M16 3v5",
  gear: "M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z",
};
const SIcon: React.FC<{d: string; size?: number; color?: string; sw?: number}> = ({d, size = 40, color = "#fff", sw = 1.9}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);

/* ---------- scene 1: incoming call -> answered by Dynamo AI (hero) ---------- */
const RingPhone: React.FC = () => {
  const {f, fps, t} = useT();
  const W = 470, H = 966;
  const inn = sp(f, fps, -0.45, 15);
  const ans = sp(f, fps, ev.ans, 11);
  const out = sp(f, fps, ev.prize - 0.2, 15);
  if (t > ev.prize + 0.8) return null;
  const env = (data.envVo as number[])[Math.min(f, data.frames - 1)] || 0;
  const ringing = t < ev.ans;
  const pulse = ringing ? 1 + Math.sin(f / 2.2) * 0.05 : 1;
  const csec = Math.max(0, Math.floor(t - ev.ans));
  const freeS = sp(f, fps, ev.free, 9);
  // camera push-in on the screen after the answer
  const push = ans * 0.06 + interpolate(t, [0, ev.ans], [0, 0.07], clamp) * (1 - ans);
  return (
    <div style={{position: "absolute", left: 540 - W / 2, top: 470, width: W, height: H, perspective: 2200}}>
      {ringing && [0, 1, 2].map((i) => { const p = ((t + i * 0.4) % 1.2) / 1.2;
        return <div key={i} style={{position: "absolute", left: W / 2 - 300, top: H / 2 - 300, width: 600, height: 600, borderRadius: "50%", border: `4px solid ${TEAL}`, opacity: (1 - p) * 0.45 * inn, transform: `scale(${0.7 + p * 1.0})`}} />; })}
      <div style={{position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: `translateY(${(1 - inn) * 300 - out * 260}px) rotateY(${interpolate(inn, [0, 1], [24, -6]) * (1 - ans) + Math.sin(t / 2) * 2}deg) rotateX(${5 - ans * 3}deg) scale(${(0.86 + inn * 0.14 + push) * (1 - out * 0.35)})`, opacity: 1 - out}}>
        <div style={{position: "absolute", inset: 0, borderRadius: 80, background: "linear-gradient(145deg,#5b5e66,#1d1e22 30%,#0c0c0e 70%,#3a3c42)", padding: 5, boxShadow: `0 60px 120px rgba(0,0,0,0.7), 0 0 ${ans * (70 + env * 60)}px rgba(18,216,208,${0.2 + env * 0.3})`}}>
          <div style={{position: "absolute", inset: 5, borderRadius: 75, background: "#000", padding: 13}}>
            <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 63, overflow: "hidden", background: "#0b1220"}}>
              <div style={{position: "absolute", inset: -40, background: "radial-gradient(60% 40% at 30% 20%, rgba(11,178,224,0.55), transparent 70%), radial-gradient(60% 45% at 80% 75%, rgba(22,112,224,0.6), transparent 70%), linear-gradient(170deg,#18304d,#0a1424 55%,#060b14)", filter: "blur(4px)"}} />
              <div style={{position: "absolute", inset: 0, background: `rgba(0,0,0,${0.3 - ans * 0.1})`}} />
              <StatusBar clock="1:07" batt={64} />
              <div style={{position: "absolute", top: 14, left: "50%", transform: "translateX(-50%)", width: interpolate(ans, [0, 1], [128, 190]), height: 36, borderRadius: 19, background: "#000", zIndex: 6, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 14px"}}>
                {ans > 0.5 && <><div style={{width: 20, height: 20, borderRadius: "50%", background: "#2BC46B"}} /><div style={{fontSize: 16, fontWeight: 600, color: "#2BC46B", fontFamily: "Poppins"}}>{mmss(csec)}</div></>}
              </div>
              <div style={{position: "absolute", top: 104, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Poppins"}}>
                <div style={{fontSize: 22, fontWeight: 500, color: "rgba(255,255,255,0.72)"}}>{ringing ? "incoming call" : mmss(csec)}</div>
                <div style={{fontSize: 54, fontWeight: 500, letterSpacing: -1, marginTop: 4}}>New customer</div>
                <div style={{fontSize: 24, fontWeight: 500, color: "rgba(255,255,255,0.72)"}}>mobile</div>
                <div style={{height: 70, marginTop: 18, position: "relative"}}>
                  <div style={{position: "absolute", left: 0, right: 0, opacity: 1 - ans, transform: `translateY(${-ans * 20}px)`, fontSize: 24, fontWeight: 600, color: "rgba(255,255,255,0.6)"}}>Ringing…</div>
                  <div style={{position: "absolute", left: 0, right: 0, opacity: ans, transform: `translateY(${(1 - ans) * 26}px) scale(${0.8 + ans * 0.2})`}}>
                    <span style={{display: "inline-flex", alignItems: "center", gap: 12, padding: "10px 22px 10px 12px", borderRadius: 99, background: GRAD, color: INK, fontSize: 25, fontWeight: 800}}>
                      <span style={{width: 44, height: 44, borderRadius: "50%", background: INK, display: "flex", alignItems: "center", justifyContent: "center"}}><Mark size={26} /></span>Answered by Dynamo AI
                    </span>
                  </div>
                </div>
              </div>
              {/* waveform after answer */}
              <div style={{position: "absolute", left: 0, right: 0, top: 420, display: "flex", alignItems: "center", justifyContent: "center", gap: 6, height: 120, opacity: ans}}>
                {Array.from({length: 30}).map((_, i) => { const h = 8 + Math.pow(env, 0.7) * 100 * (0.55 + hash(i, Math.floor(f / 2)) * 0.45);
                  return <div key={i} style={{width: 9, height: h, borderRadius: 5, background: `linear-gradient(${TEAL}, ${BLUE})`, opacity: 0.4 + (i / 29) * 0.6}} />; })}
              </div>
              {/* incoming controls */}
              <div style={{position: "absolute", left: 0, right: 0, bottom: 90, opacity: 1 - ans, transform: `translateY(${ans * 60}px)`}}>
                <div style={{display: "flex", justifyContent: "space-around", padding: "0 30px", marginBottom: 46}}>
                  {[["Remind Me", IC.add], ["Message", "M4 5h16v11H9l-5 4z"]].map(([l, d], i) => (
                    <div key={i} style={{display: "flex", flexDirection: "column", alignItems: "center", gap: 8}}><div style={{width: 62, height: 62, borderRadius: "50%", background: "rgba(255,255,255,0.2)", display: "flex", alignItems: "center", justifyContent: "center"}}><Ico d={d} size={28} /></div><div style={{fontSize: 17, color: "#fff", fontFamily: "Poppins"}}>{l}</div></div>))}
                </div>
                <div style={{display: "flex", justifyContent: "space-around", padding: "0 30px"}}>
                  <div style={{display: "flex", flexDirection: "column", alignItems: "center", gap: 10}}><div style={{width: 96, height: 96, borderRadius: "50%", background: "#EB4B4B", display: "flex", alignItems: "center", justifyContent: "center"}}><div style={{transform: "rotate(135deg)"}}><Phone size={44} color="#fff" /></div></div><div style={{fontSize: 18, color: "#fff", fontFamily: "Poppins"}}>Decline</div></div>
                  <div style={{display: "flex", flexDirection: "column", alignItems: "center", gap: 10}}><div style={{width: 96, height: 96, borderRadius: "50%", background: "#34C759", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${pulse})`, boxShadow: `0 0 0 ${ringing ? (f % 30) * 1.2 : 0}px rgba(52,199,89,${ringing ? 0.4 - (f % 30) / 75 : 0})`}}><Phone size={44} color="#fff" /></div><div style={{fontSize: 18, color: "#fff", fontFamily: "Poppins"}}>Accept</div></div>
                </div>
              </div>
              {/* in-call controls */}
              <div style={{position: "absolute", left: 0, right: 0, bottom: 64, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 26, padding: "0 20px", justifyItems: "center", opacity: ans, transform: `translateY(${(1 - ans) * 60}px)`}}>
                <Btn d={IC.speaker} label="speaker" on /><Btn d={IC.video} label="FaceTime" /><Btn d={IC.mute} label="mute" />
                <Btn d={IC.add} label="add" /><Btn label="end" red><div style={{transform: "rotate(135deg)"}}><Phone size={40} color="#fff" /></div></Btn><Btn d={IC.keypad} label="keypad" />
              </div>
              <div style={{position: "absolute", inset: 0, background: "#fff", opacity: interpolate(t, [ev.ans, ev.ans + 0.04, ev.ans + 0.28], [0, 0.35, 0], clamp)}} />
              <div style={{position: "absolute", bottom: 9, left: "50%", transform: "translateX(-50%)", width: 140, height: 5, borderRadius: 3, background: "rgba(255,255,255,0.85)"}} />
            </div>
          </div>
        </div>
      </div>
      {/* FREE stamp */}
      {t > ev.free - 0.05 && (
        <div style={{position: "absolute", right: -120, top: 610, transform: `rotate(${-12 + (1 - freeS) * 30}deg) scale(${0.3 + freeS * 0.7})`, opacity: Math.min(1, freeS * 2) * (1 - out), fontFamily: "Poppins"}}>
          <div style={{padding: "16px 34px", borderRadius: 26, background: GRAD, color: INK, fontSize: 74, fontWeight: 800, letterSpacing: 2, boxShadow: `0 0 ${80 * freeS}px rgba(18,216,208,0.6), 0 20px 50px rgba(0,0,0,0.5)`, border: "4px solid rgba(255,255,255,0.85)"}}>FREE</div>
        </div>
      )}
    </div>
  );
};

/* ---------- scene 2: the prize ---------- */
const Prize: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.prize - 0.3 || t > ev.enter + 0.6) return null;
  const s = sp(f, fps, ev.prize - 0.25, 12);
  const out = sp(f, fps, ev.enter - 0.15, 16);
  const k = interpolate(t, [ev.k0, ev.k1], [0, 1000], {...clamp, easing: Easing.out(Easing.cubic)});
  const kS = sp(f, fps, ev.k0, 12); const kPop = sp(f, fps, ev.k1, 9);
  const setup = sp(f, fps, ev.setup, 11); const worth = sp(f, fps, ev.worth, 16);
  return (
    <div style={{position: "absolute", left: 80, right: 80, top: 540, fontFamily: "Poppins", opacity: Math.min(1, s * 1.5) * (1 - out), transform: `translateY(${(1 - s) * 120 - out * 90}px) scale(${0.85 + s * 0.15 - out * 0.05})`}}>
      <div style={{...glass, padding: "40px 40px 44px", textAlign: "center"}}>
        <div style={{display: "inline-flex", alignItems: "center", gap: 12, fontSize: 26, fontWeight: 800, color: TEAL, letterSpacing: 4}}><Mark size={30} />DYNAMO AI GIVEAWAY</div>
        <div style={{display: "flex", justifyContent: "center", gap: 22, marginTop: 34}}>
          {[0, 1, 2, 3, 4].map((i) => { const a = sp(f, fps, ev.five + i * 0.12, 10);
            return (
              <div key={i} style={{position: "relative", width: 128, height: 128, borderRadius: 34, background: i % 2 ? "rgba(255,255,255,0.08)" : GRAD, border: i % 2 ? `3px solid ${TEAL}` : "none", display: "flex", alignItems: "center", justifyContent: "center", opacity: Math.min(1, a * 1.6), transform: `translateY(${(1 - a) * 80}px) scale(${0.5 + a * 0.5}) rotate(${(1 - a) * (i - 2) * 12}deg)`, boxShadow: `0 0 ${40 * a}px rgba(18,216,208,0.35)`}}>
                <SIcon d={SI.store} size={64} color={i % 2 ? "#fff" : INK} />
                <div style={{position: "absolute", top: -12, right: -12, width: 46, height: 46, borderRadius: "50%", background: "#fff", color: INK, fontSize: 24, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center"}}>{i + 1}</div>
              </div>); })}
        </div>
        <div style={{fontSize: 34, fontWeight: 700, color: "rgba(255,255,255,0.7)", marginTop: 26}}>5 businesses win</div>
        <div style={{marginTop: 18, opacity: kS, transform: `scale(${0.8 + kS * 0.2 + kPop * 0.06 - Math.max(0, kPop - 1) * 0.06})`}}>
          <span style={{fontSize: 170, fontWeight: 800, color: "#fff", letterSpacing: -6, lineHeight: 1, fontVariantNumeric: "tabular-nums", textShadow: `0 0 ${60 * kPop}px rgba(18,216,208,0.6)`}}>{Math.round(k).toLocaleString("en-IN")}</span>
          <div style={{fontSize: 44, fontWeight: 800, color: TEAL, marginTop: -4}}>free minutes each</div>
        </div>
        <div style={{display: "flex", justifyContent: "center", marginTop: 28, opacity: setup, transform: `translateY(${(1 - setup) * 40}px) scale(${0.8 + setup * 0.2})`}}>
          <span style={{display: "inline-flex", alignItems: "center", gap: 14, padding: "16px 30px", borderRadius: 99, background: GRAD, color: INK, fontSize: 38, fontWeight: 800}}><SIcon d={SI.gear} size={38} color={INK} sw={2.2} />+ free setup</span>
        </div>
        <div style={{fontSize: 27, fontWeight: 600, color: "rgba(255,255,255,0.55)", marginTop: 22, opacity: worth}}>Worth ₹4,000 each at ₹4/min · ₹20,000 in all</div>
      </div>
    </div>
  );
};

/* ---------- scene 3: how to enter ---------- */
const Enter: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.enter - 0.3 || t > ev.date + 0.6) return null;
  const out = sp(f, fps, ev.date - 0.15, 16);
  const s1 = sp(f, fps, ev.enter + 0.05, 13), s2 = sp(f, fps, ev.tag - 0.15, 13), s3 = sp(f, fps, ev.story - 0.1, 13);
  const fol = sp(f, fps, ev.following, 12);
  const txt = "@business_owner_1 @business_owner_2";
  const n = Math.max(0, Math.min(txt.length, Math.floor((t - ev.type) / 0.04)));
  const bonus = sp(f, fps, ev.bonus, 9); const sent = sp(f, fps, ev.story + 0.9, 12);
  const row = (s: number, i: number): React.CSSProperties => ({...glass, padding: "40px 32px", marginTop: i ? 44 : 0, opacity: Math.min(1, s * 1.5), transform: `translateX(${(1 - s) * (i % 2 ? 320 : -320)}px) rotate(${(1 - s) * (i % 2 ? 5 : -5)}deg)`});
  const num = (i: number) => <div style={{width: 56, height: 56, borderRadius: "50%", background: "#fff", color: INK, fontSize: 30, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0}}>{i}</div>;
  // the active row gets a slight camera emphasis
  const act = t < ev.tag - 0.15 ? 0 : t < ev.story - 0.1 ? 1 : 2;
  const em = (i: number) => (act === i ? 1 : 0.55);
  return (
    <div style={{position: "absolute", left: 70, right: 70, top: 590, fontFamily: "Poppins", opacity: 1 - out, transform: `translateY(${-out * 80}px)`}}>
      <div style={{...row(s1, 0), opacity: Math.min(1, s1 * 1.5) * em(0), transform: `${row(s1, 0).transform} scale(${act === 0 ? 1.02 : 0.98})`}}>
        <div style={{display: "flex", alignItems: "center", gap: 22}}>
          {num(1)}
          <div style={{width: 92, height: 92, borderRadius: "50%", padding: 4, background: "conic-gradient(#12D8D0, #0BB2E0, #1670E0, #12D8D0)"}}><div style={{width: "100%", height: "100%", borderRadius: "50%", background: INK, display: "flex", alignItems: "center", justifyContent: "center"}}><Mark size={46} /></div></div>
          <div style={{flex: 1}}><div style={{fontSize: 38, fontWeight: 800, color: "#fff"}}>dynamo.asi</div><div style={{fontSize: 26, fontWeight: 500, color: "rgba(255,255,255,0.6)"}}>Dynamo AI · calling agent</div></div>
          <div style={{width: 210, height: 72, borderRadius: 18, background: fol > 0.5 ? "rgba(255,255,255,0.16)" : "#0095F6", color: "#fff", fontSize: 30, fontWeight: 700, display: "flex", alignItems: "center", justifyContent: "center", gap: 8, transform: `scale(${1 - Math.sin(Math.min(1, fol) * Math.PI) * 0.12})`}}>
            {fol > 0.5 ? <><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M4 12.5l5 5L20 6.5" /></svg>Following</> : "Follow"}
          </div>
        </div>
      </div>
      <div style={{...row(s2, 1), opacity: Math.min(1, s2 * 1.5) * em(1), transform: `${row(s2, 1).transform} scale(${act === 1 ? 1.02 : 0.98})`}}>
        <div style={{display: "flex", alignItems: "center", gap: 22}}>
          {num(2)}
          <div style={{flex: 1}}>
            <div style={{fontSize: 36, fontWeight: 800, color: "#fff"}}>Tag 2 business owners</div>
            <div style={{marginTop: 14, minHeight: 74, borderRadius: 26, border: `2px solid ${TEAL}`, padding: "14px 22px", background: "rgba(0,0,0,0.3)", fontSize: 29, fontWeight: 700, color: CYAN, lineHeight: 1.3}}>
              {n === 0 ? <span style={{color: "rgba(255,255,255,0.4)", fontWeight: 500}}>Add a comment…</span> : txt.slice(0, n)}<span style={{opacity: f % 16 < 9 ? 1 : 0, color: TEAL}}>|</span>
            </div>
          </div>
        </div>
      </div>
      <div style={{...row(s3, 2), opacity: Math.min(1, s3 * 1.5) * em(2), transform: `${row(s3, 2).transform} scale(${act === 2 ? 1.02 : 0.98})`, position: "relative"}}>
        <div style={{display: "flex", alignItems: "center", gap: 22}}>
          {num(3)}
          <div style={{width: 92, height: 92, borderRadius: 26, background: GRAD, display: "flex", alignItems: "center", justifyContent: "center", transform: `translate(${sent * 8}px, ${-sent * 8}px) rotate(${sent * 8}deg)`}}><SIcon d={SI.send} size={48} color={INK} sw={2.2} /></div>
          <div style={{flex: 1}}><div style={{fontSize: 36, fontWeight: 800, color: "#fff"}}>Share to your story</div><div style={{fontSize: 26, fontWeight: 500, color: "rgba(255,255,255,0.6)"}}>and tag @dynamo.asi</div></div>
        </div>
        {t > ev.bonus - 0.05 && <div style={{position: "absolute", right: -16, top: -34, padding: "12px 24px", borderRadius: 99, background: GRAD, color: INK, fontSize: 32, fontWeight: 800, transform: `scale(${0.4 + bonus * 0.6}) rotate(${6 - bonus * 4}deg)`, opacity: Math.min(1, bonus * 2), boxShadow: `0 0 ${60 * bonus}px rgba(18,216,208,0.6)`, border: "3px solid #fff"}}>+1 BONUS ENTRY</div>}
      </div>
    </div>
  );
};

/* ---------- scene 4: dates + call to action ---------- */
const Dates: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.date - 0.2) return null;
  const s = sp(f, fps, ev.date, 12); const flip = sp(f, fps, ev.date + 0.15, 10);
  const c = sp(f, fps, ev.cta, 12);
  return (
    <div style={{position: "absolute", left: 90, right: 90, top: 600, fontFamily: "Poppins", opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 80}px)`}}>
      <div style={{display: "flex", gap: 30, alignItems: "stretch"}}>
        <div style={{width: 300, borderRadius: 40, overflow: "hidden", boxShadow: "0 40px 90px rgba(0,0,0,0.55)", perspective: 1200, flexShrink: 0}}>
          <div style={{background: GRAD, color: INK, fontSize: 34, fontWeight: 800, letterSpacing: 4, textAlign: "center", padding: "16px 0"}}>DEC</div>
          <div style={{background: "#fff", textAlign: "center", padding: "6px 0 18px", transform: `rotateX(${(1 - flip) * -90}deg)`, transformOrigin: "top"}}>
            <div style={{fontSize: 170, fontWeight: 800, color: INK, lineHeight: 1.05, letterSpacing: -6}}>18</div>
            <div style={{fontSize: 26, fontWeight: 700, color: "#54656f"}}>11:59 PM IST</div>
          </div>
        </div>
        <div style={{...glass, flex: 1, padding: "30px 30px", display: "flex", flexDirection: "column", justifyContent: "center", gap: 18}}>
          {[["Entries open", "12 Dec"], ["Entries close", "18 Dec"], ["Winners", "19 Dec"]].map(([a, b], i) => { const r = sp(f, fps, ev.date + 0.3 + i * 0.15, 14);
            return <div key={i} style={{opacity: r, transform: `translateX(${(1 - r) * 60}px)`}}><div style={{fontSize: 24, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>{a}</div><div style={{fontSize: 42, fontWeight: 800, color: i === 2 ? TEAL : "#fff", lineHeight: 1.1}}>{b}</div></div>; })}
        </div>
      </div>
      <div style={{...glass, marginTop: 30, padding: "24px 30px", fontSize: 27, fontWeight: 600, color: "rgba(255,255,255,0.7)", lineHeight: 1.45, textAlign: "center", opacity: sp(f, fps, ev.date + 0.8, 16)}}>
        5 winners picked at random · open to businesses in India
      </div>
      <div style={{marginTop: 70, textAlign: "center", opacity: c, transform: `translateY(${(1 - c) * 40}px)`}}>
        <span style={{display: "inline-flex", alignItems: "center", gap: 16, fontSize: 44, fontWeight: 800, color: INK, background: GRAD, borderRadius: 99, padding: "22px 46px", transform: `scale(${1 + Math.sin(f / 4) * 0.03})`, boxShadow: "0 0 60px rgba(18,216,208,0.5)"}}><SIcon d={SI.at} size={44} color={INK} sw={2.4} />Tag 2 business owners</span>
      </div>
    </div>
  );
};

export const Give: React.FC = () => (
  <AbsoluteFill>
    <Background />
    <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Poppins"}}>
      <div style={{display: "flex", alignItems: "center", gap: 14}}><Mark size={46} /><svg width={176} height={25.4} viewBox={vb} style={{color: "#fff"}}>{paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg><span style={{fontSize: 30, fontWeight: 800, color: TEAL, letterSpacing: 3}}>AI</span></div>
      <span style={{fontSize: 28, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>@dynamo.asi</span>
    </div>
    <Headline />
    <RingPhone />
    <Prize />
    <Enter />
    <Dates />
    <Captions />
    <div style={{position: "absolute", bottom: 34, left: 40, right: 40, textAlign: "center", fontFamily: "Poppins", fontSize: 21, fontWeight: 600, color: "rgba(255,255,255,0.5)", lineHeight: 1.35}}>Not sponsored, endorsed or run by Instagram or Meta · AI voiceover</div>
    <Audio src={staticFile("give.wav")} />
  </AbsoluteFill>
);
