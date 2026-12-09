import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/fonts";
import data from "./poll.json";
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
const TAGS: Record<string, string> = {};
const Captions: React.FC = () => {
  const {f, fps, t} = useT();
  const groups = data.groups as {w: string; t0: number; t1: number; spk: string}[][];
  let gi = -1; groups.forEach((g, i) => { if (t >= g[0].t0 - 0.05) gi = i; });
  if (gi < 0) return null; const g = groups[gi]; if (t > g[g.length - 1].t1 + 0.7) return null;
  const spk = g[0].spk; const s = sp(f, fps, g[0].t0 - 0.05, 16, 0.5);
  return (
    <div style={{position: "absolute", top: 1560, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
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
const NightPhone: React.FC = () => {
  const {f, fps, t} = useT();
  const W = 470, H = 966;
  const inn = sp(f, fps, -0.4, 15);
  const flip = sp(f, fps, ev.flip, 12);
  const ring = sp(f, fps, ev.ring, 13);
  const toSide = sp(f, fps, ev.q - 0.1, 16);
  const out = sp(f, fps, ev.end - 0.15, 16);
  const ringing = t >= ev.ring;
  const buzz = ringing && t < ev.q + 2 ? Math.sin(f * 2.6) * 3 * (Math.floor(t / 0.7) % 2 === 0 ? 1 : 0.2) : 0;
  const mins = t < ev.flip ? "46" : "47";
  return (
    <div style={{position: "absolute", left: 540 - W / 2, top: 470, width: W, height: H, perspective: 2200, opacity: 1 - out}}>
      <div style={{position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: `translateY(${(1 - inn) * 280 + toSide * 40}px) translateX(${buzz - toSide * 300}px) rotateY(${interpolate(inn, [0, 1], [22, -5]) + toSide * 18}deg) rotateX(5deg) scale(${(0.86 + inn * 0.14) * (1 - toSide * 0.42)})`}}>
        <div style={{position: "absolute", inset: 0, borderRadius: 80, background: "linear-gradient(145deg,#5b5e66,#1d1e22 30%,#0c0c0e 70%,#3a3c42)", padding: 5, boxShadow: `0 60px 120px rgba(0,0,0,0.7), 0 0 ${ring * 80}px rgba(18,216,208,0.25)`}}>
          <div style={{position: "absolute", inset: 5, borderRadius: 75, background: "#000", padding: 13}}>
            <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 63, overflow: "hidden", background: "#050a14"}}>
              <div style={{position: "absolute", inset: -40, background: "radial-gradient(50% 35% at 70% 15%, rgba(80,110,170,0.35), transparent 70%), radial-gradient(60% 45% at 20% 85%, rgba(22,70,140,0.45), transparent 70%), linear-gradient(170deg,#0d1a30,#050a14 60%,#02050a)", filter: "blur(4px)"}} />
              <StatusBar clock={`9:${mins}`} batt={23} />
              <div style={{position: "absolute", top: 14, left: "50%", transform: "translateX(-50%)", width: 128, height: 36, borderRadius: 19, background: "#000", zIndex: 6}} />
              <div style={{position: "absolute", top: 100, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Poppins"}}>
                <div style={{fontSize: 24, fontWeight: 500, opacity: 0.75}}>Wednesday, 9 December</div>
                <div style={{fontSize: 150, fontWeight: 600, letterSpacing: -5, lineHeight: 1.05, display: "flex", justifyContent: "center"}}>
                  <span>9:</span>
                  <span style={{display: "inline-block", position: "relative", overflow: "hidden", height: 158}}>
                    <span style={{display: "block", transform: `translateY(${-flip * 158}px)`}}><span style={{display: "block", height: 158}}>46</span><span style={{display: "block", height: 158, color: TEAL}}>47</span></span>
                  </span>
                  <span style={{fontSize: 46, alignSelf: "flex-end", marginBottom: 26, marginLeft: 8, letterSpacing: 0}}>PM</span>
                </div>
              </div>
              {/* incoming call notification */}
              <div style={{position: "absolute", left: 18, right: 18, top: 420, borderRadius: 34, background: "rgba(40,48,62,0.82)", padding: "22px 22px", display: "flex", alignItems: "center", gap: 16, fontFamily: "Poppins", color: "#fff",
                opacity: Math.min(1, ring * 1.5), transform: `translateY(${(1 - ring) * -80}px) scale(${0.9 + ring * 0.1})`, boxShadow: "0 20px 50px rgba(0,0,0,0.5)"}}>
                <div style={{width: 64, height: 64, borderRadius: "50%", background: "linear-gradient(135deg,#9aa6b2,#5f6b78)", display: "flex", alignItems: "center", justifyContent: "center", fontSize: 28, fontWeight: 700}}>?</div>
                <div style={{flex: 1}}>
                  <div style={{fontSize: 18, fontWeight: 600, opacity: 0.65, whiteSpace: "nowrap"}}>Shop line</div>
                  <div style={{fontSize: 23, fontWeight: 700, whiteSpace: "nowrap"}}>Incoming call</div>
                </div>
                <div style={{width: 58, height: 58, borderRadius: "50%", background: "#EB4B4B", display: "flex", alignItems: "center", justifyContent: "center"}}><div style={{transform: "rotate(135deg)"}}><Phone size={30} color="#fff" /></div></div>
                <div style={{width: 58, height: 58, borderRadius: "50%", background: "#34C759", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${1 + 0.07 * Math.sin(f / 3)})`}}><Phone size={30} color="#fff" /></div>
              </div>
              <div style={{position: "absolute", left: 0, right: 0, bottom: 60, display: "flex", justifyContent: "space-between", padding: "0 56px"}}>
                {[0, 1].map((i) => <div key={i} style={{width: 74, height: 74, borderRadius: "50%", background: "rgba(255,255,255,0.14)"}} />)}
              </div>
              <div style={{position: "absolute", bottom: 9, left: "50%", transform: "translateX(-50%)", width: 140, height: 5, borderRadius: 3, background: "rgba(255,255,255,0.85)"}} />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
const OPTS = [["o1", "Call back in the morning", "after the shop opens"], ["o2", "Let it go", "they'll call again"], ["o3", "It gets answered right then", "e.g. an AI agent picks up"]] as const;
const Options: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.q - 0.1 || t > ev.end + 0.4) return null;
  const out = sp(f, fps, ev.end - 0.15, 16);
  let cur = -1; OPTS.forEach(([k], i) => { if (t >= ev[k]) cur = i; });
  return (
    <div style={{position: "absolute", left: 400, right: 50, top: 560, fontFamily: "Poppins", opacity: 1 - out}}>
      {OPTS.map(([k, title, sub], i) => { const s = sp(f, fps, ev[k], 12); const on = i === cur;
        return (
          <div key={i} style={{...glass, borderColor: on ? "rgba(18,216,208,0.6)" : "rgba(255,255,255,0.10)", padding: "26px 26px", marginBottom: 26, display: "flex", alignItems: "center", gap: 22, opacity: Math.min(1, s * 1.5) * (on ? 1 : 0.62), transform: `translateX(${(1 - s) * 260}px) scale(${on ? 1.03 : 0.97})`}}>
            <div style={{width: 96, height: 96, borderRadius: "50%", background: on ? GRAD : "rgba(255,255,255,0.1)", color: on ? INK : "#fff", fontSize: 54, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, boxShadow: on ? "0 0 40px rgba(18,216,208,0.5)" : "none"}}>{i + 1}</div>
            <div><div style={{fontSize: 38, fontWeight: 800, color: "#fff", lineHeight: 1.15}}>{title}</div><div style={{fontSize: 27, fontWeight: 500, color: "rgba(255,255,255,0.6)", marginTop: 4}}>{sub}</div></div>
          </div>
        ); })}
    </div>
  );
};
const EndPoll: React.FC = () => {
  const {f, fps, t} = useT();
  if (t < ev.end - 0.1) return null;
  const s = sp(f, fps, ev.end, 13);
  return (
    <div style={{position: "absolute", left: 80, right: 80, top: 560, fontFamily: "Poppins", textAlign: "center", opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 60}px)`}}>
      <div style={{...glass, padding: "40px 30px"}}>
        <div style={{fontSize: 32, fontWeight: 700, color: "rgba(255,255,255,0.6)"}}>A customer calls at 9:47 PM. You…</div>
        <div style={{display: "flex", justifyContent: "center", gap: 40, marginTop: 40}}>
          {["b1", "b2", "b3"].map((k, i) => { const b = sp(f, fps, ev[k], 10);
            return <div key={k} style={{width: 200, height: 200, borderRadius: 44, background: b > 0.5 ? GRAD : "rgba(255,255,255,0.08)", border: `3px solid ${TEAL}`, color: b > 0.5 ? INK : "#fff", fontSize: 120, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${0.8 + b * 0.2}) translateY(${Math.sin(f / 5 + i) * 6}px)`, boxShadow: `0 0 ${60 * b}px rgba(18,216,208,0.45)`}}>{i + 1}</div>; })}
        </div>
        <div style={{fontSize: 30, fontWeight: 500, color: "rgba(255,255,255,0.6)", marginTop: 36}}>1 · call back &nbsp;·&nbsp; 2 · let it go &nbsp;·&nbsp; 3 · answered now</div>
      </div>
      <div style={{marginTop: 40}}><span style={{display: "inline-block", fontSize: 44, fontWeight: 800, color: INK, background: GRAD, borderRadius: 99, padding: "22px 50px", boxShadow: "0 0 60px rgba(18,216,208,0.5)", transform: `scale(${1 + Math.sin(f / 4) * 0.03})`}}>Comment 1, 2 or 3</span></div>
    </div>
  );
};
export const Poll: React.FC = () => (
  <AbsoluteFill>
    <Background />
    <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Poppins"}}>
      <div style={{display: "flex", alignItems: "center", gap: 14}}><Mark size={46} /><svg width={176} height={25.4} viewBox={vb} style={{color: "#fff"}}>{paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg><span style={{fontSize: 30, fontWeight: 800, color: TEAL, letterSpacing: 3}}>AI</span></div>
      <span style={{fontSize: 28, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>@dynamo.asi</span>
    </div>
    <Headline />
    <NightPhone />
    <Options />
    <EndPoll />
    <Captions />
    <Audio src={staticFile("poll.wav")} />
  </AbsoluteFill>
);
