import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/fonts";
import data from "./data.json";
import word from "./word.json";

[500, 600, 700, 800].forEach((w) =>
  loadFont({family: "Poppins", url: staticFile(`fonts/poppins-latin-${w}-normal.woff2`), weight: String(w)}),
);

const TEAL = "#12D8D0", CYAN = "#0BB2E0", BLUE = "#1670E0", NAVY = "#071320", INK = "#0B1B2E";
const GRAD = `linear-gradient(100deg, ${TEAL}, ${CYAN} 50%, ${BLUE})`;
const ev = data.ev as Record<string, number>;
const clamp = {extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const};
const hash = (a: number, b: number, c = 0) => {
  const x = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453;
  return x - Math.floor(x);
};
const useT = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  return {f, fps, t: f / fps};
};
const sp = (f: number, fps: number, at: number, damping = 15, mass = 0.7) =>
  spring({frame: f - at * fps, fps, config: {damping, mass, stiffness: 140}});

const Mark: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size * 0.92} viewBox="218 229 678 626">
    <defs>
      <linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="219" y1="230" x2="894" y2="853">
        <stop offset="0" stopColor={TEAL} /><stop offset=".45" stopColor={CYAN} /><stop offset="1" stopColor={BLUE} />
      </linearGradient>
    </defs>
    <g fill="url(#lg)">
      <rect x="272" y="230" width="89" height="623" /><rect x="272" y="230" width="311" height="89" /><rect x="272" y="764" width="311" height="89" />
      <path d="M582.5 230 A311.5 311.5 0 0 1 582.5 853 L582.5 764 A222.5 222.5 0 0 0 582.5 319 Z" />
      <rect x="219" y="408" width="54" height="87" /><rect x="219" y="588" width="54" height="87" />
      <rect x="451" y="408" width="390" height="87" /><rect x="451" y="588" width="390" height="87" />
    </g>
  </svg>
);
const Phone: React.FC<{size: number; color: string}> = ({size, color}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={color}>
    <path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z" />
  </svg>
);
const Check: React.FC<{size: number; color: string}> = ({size, color}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="3.4" strokeLinecap="round" strokeLinejoin="round"><path d="M4 12.5l5 5L20 6.5" /></svg>
);

/* ---------- background ---------- */
const Background: React.FC = () => {
  const {f, t} = useT();
  const e = (data.envMix as number[])[Math.min(f, data.frames - 1)] || 0;
  const prog = t / data.total;
  const cols = 18, rows = 7, s = 46, gap = 14;
  const tiles = [];
  for (let r = 0; r < rows; r++)
    for (let c = 0; c < cols; c++) {
      const step = Math.floor(f / 5);
      const on = hash(c, r, step) < 0.1 + prog * 0.32 + e * 0.25 - r * 0.0 && hash(c, r, 99) < 0.75;
      const k = hash(c, r, step + 3);
      tiles.push(
        <div key={`${r}-${c}`} style={{position: "absolute", left: c * (s + gap), top: r * (s + gap), width: s, height: s, borderRadius: 8,
          background: on ? (k > 0.6 ? TEAL : k > 0.3 ? CYAN : BLUE) : "rgba(255,255,255,0.025)", opacity: on ? 0.35 + k * 0.55 : 1}} />,
      );
    }
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <AbsoluteFill style={{background: `radial-gradient(900px 700px at 50% ${38 + Math.sin(t / 3) * 3}%, rgba(11,178,224,0.20), transparent 70%), radial-gradient(700px 600px at 15% 95%, rgba(22,112,224,0.28), transparent 70%)`}} />
      <AbsoluteFill style={{backgroundImage: "linear-gradient(rgba(255,255,255,0.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.035) 1px, transparent 1px)", backgroundSize: "60px 60px", backgroundPosition: `0 ${-(f * 0.6) % 60}px`}} />
      <div style={{position: "absolute", left: 10, top: 1470, width: 1080, height: 420, WebkitMaskImage: "linear-gradient(transparent, #000 45%)", maskImage: "linear-gradient(transparent, #000 45%)"}}>{tiles}</div>
      <AbsoluteFill style={{background: "radial-gradient(120% 80% at 50% 45%, transparent 55%, rgba(0,0,0,0.55))"}} />
      <div style={{position: "absolute", left: 0, top: 0, height: 8, width: `${prog * 100}%`, background: GRAD}} />
    </AbsoluteFill>
  );
};

/* ---------- headline ---------- */
const Headline: React.FC = () => {
  const {f, fps, t} = useT();
  const beats = data.beats as {t: number; kicker: string; head: string[]; acc: string}[];
  let bi = 0;
  beats.forEach((b, i) => { if (t >= b.t) bi = i; });
  const b = {...beats[bi], t: bi === 0 ? -0.5 : beats[bi].t};
  const longest = Math.max(...b.head.map((l) => l.length));
  const size = Math.min(104, 940 / (longest * 0.66));
  return (
    <div key={bi} style={{position: "absolute", top: 142, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
      <div style={{fontSize: 38, fontWeight: 600, color: "rgba(255,255,255,0.62)", opacity: sp(f, fps, b.t, 20), transform: `translateY(${(1 - sp(f, fps, b.t, 20)) * 20}px)`}}>{b.kicker}</div>
      {b.head.map((line, li) => {
        const s = sp(f, fps, b.t + 0.08 + li * 0.09, 13);
        return (
          <div key={li} style={{fontSize: size, fontWeight: 800, color: "#fff", letterSpacing: -2, lineHeight: 1.12, marginTop: li ? 0 : 6, opacity: Math.min(1, s * 1.4), transform: `translateY(${(1 - s) * 50}px) scale(${0.9 + s * 0.1})`}}>
            {line.split(" ").map((w, wi) => {
              const isAcc = w.replace(/[“”]/g, "") === b.acc;
              const a = sp(f, fps, b.t + 0.35 + li * 0.09, 11);
              return isAcc ? (
                <span key={wi} style={{display: "inline-block", margin: "0 12px", padding: "0 22px", borderRadius: 18, background: GRAD, color: INK, transform: `rotate(${-2.5 * a}deg) scale(${0.85 + a * 0.15})`, boxShadow: `0 0 ${50 * a}px rgba(18,216,208,0.55)`}}>{w}</span>
              ) : (<span key={wi} style={{display: "inline-block", margin: "0 10px"}}>{w}</span>);
            })}
          </div>
        );
      })}
    </div>
  );
};

/* ---------- captions ---------- */
const Captions: React.FC = () => {
  const {f, fps, t} = useT();
  const groups = data.groups as {w: string; t0: number; t1: number; spk: string}[][];
  let gi = -1;
  groups.forEach((g, i) => { if (t >= g[0].t0 - 0.05) gi = i; });
  if (gi < 0) return null;
  const g = groups[gi];
  if (t > g[g.length - 1].t1 + 0.7) return null;
  const spk = g[0].spk;
  const s = sp(f, fps, g[0].t0 - 0.05, 16, 0.5);
  return (
    <div style={{position: "absolute", top: 1418, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
      {spk !== "V" && (
        <div style={{display: "inline-block", fontSize: 26, fontWeight: 700, letterSpacing: 3, padding: "6px 18px", borderRadius: 99, marginBottom: 10,
          color: spk === "A" ? INK : "#fff", background: spk === "A" ? GRAD : "rgba(255,255,255,0.16)"}}>{spk === "A" ? cfg.agentTag : cfg.humanTag}</div>
      )}
      <div style={{fontSize: 62, fontWeight: 800, transform: `scale(${0.92 + s * 0.08})`, textShadow: "0 4px 24px rgba(0,0,0,0.8)"}}>
        {g.map((w, i) => {
          const said = t >= w.t0 - 0.03;
          const cur = said && (i === g.length - 1 || t < g[i + 1].t0 - 0.03);
          return <span key={i} style={{display: "inline-block", margin: "0 9px", color: cur ? TEAL : said ? "#fff" : "rgba(255,255,255,0.38)", transform: `translateY(${cur ? -4 : 0}px)`}}>{w.w}</span>;
        })}
      </div>
    </div>
  );
};

/* ---------- stages ---------- */
const card: React.CSSProperties = {background: "linear-gradient(180deg, rgba(20,38,62,0.96), rgba(11,24,42,0.96))", border: "1.5px solid rgba(255,255,255,0.10)", borderRadius: 44, boxShadow: "0 40px 90px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.08)"};


const cfg = (data as unknown as {cfg: Record<string, string | number>}).cfg;
const Ico: React.FC<{d: string; size?: number; stroke?: boolean}> = ({d, size = 44, stroke}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={stroke ? "none" : "#fff"} stroke={stroke ? "#fff" : "none"} strokeWidth={stroke ? 1.9 : 0} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
const IC = {
  speaker: "M4 9h4l5-4v14l-5-4H4z M16 8.5a5 5 0 0 1 0 7 M18.5 6a8.5 8.5 0 0 1 0 12",
  video: "M3 7h12v10H3z M15 10.5l6-3.5v10l-6-3.5",
  mute: "M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0z M5.5 11a6.5 6.5 0 0 0 13 0 M12 17.5V21 M4 4l16 16",
  add: "M12 5v14 M5 12h14",
  keypad: "M6 5h.01 M12 5h.01 M18 5h.01 M6 11h.01 M12 11h.01 M18 11h.01 M6 17h.01 M12 17h.01 M18 17h.01 M12 21h.01",
  alarm: "M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16z M12 9v4l2.5 2",
  msg: "M4 5h16v11H9l-5 4z",
};
const StatusBar: React.FC<{dark?: boolean}> = () => (
  <div style={{position: "absolute", top: 20, left: 0, right: 0, height: 44, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 40px 0 52px", color: "#fff", fontFamily: "Poppins", zIndex: 5}}>
    <div style={{fontSize: 25, fontWeight: 600, letterSpacing: -0.5}}>{cfg.clock}</div>
    <div style={{display: "flex", alignItems: "center", gap: 8}}>
      <div style={{display: "flex", alignItems: "flex-end", gap: 3, height: 18}}>{[7, 10, 13, 17].map((h, i) => <div key={i} style={{width: 5, height: h, borderRadius: 1.5, background: "#fff"}} />)}</div>
      <div style={{fontSize: 19, fontWeight: 600}}>5G</div>
      <div style={{position: "relative", width: 40, height: 19, border: "2px solid rgba(255,255,255,0.55)", borderRadius: 6, padding: 2}}>
        <div style={{width: `${cfg.battery}%`, height: "100%", borderRadius: 3, background: "#fff"}} />
        <div style={{position: "absolute", right: -6, top: 5, width: 3, height: 6, borderRadius: 2, background: "rgba(255,255,255,0.55)"}} />
      </div>
    </div>
  </div>
);
const RoundBtn: React.FC<{bg: string; size: number; label: string; icon: React.ReactNode; s?: number}> = ({bg, size, label, icon, s = 1}) => (
  <div style={{display: "flex", flexDirection: "column", alignItems: "center", gap: 10, width: Math.max(size + 30, 130), whiteSpace: "nowrap"}}>
    <div style={{width: size, height: size, borderRadius: "50%", background: bg, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${s})`, boxShadow: "0 6px 20px rgba(0,0,0,0.25)"}}>{icon}</div>
    <div style={{fontSize: 19, fontWeight: 500, color: "#fff", fontFamily: "Poppins"}}>{label}</div>
  </div>
);

const PhoneStage: React.FC = () => {
  const {f, fps, t} = useT();
  const inn = sp(f, fps, -0.4, 15);
  const ans = sp(f, fps, ev.answer, 14);
  const rev = sp(f, fps, ev.reveal, 10);
  const out = sp(f, fps, ev.callStart - 0.3, 16);
  const ringing = t < ev.answer;
  const buzz = ringing ? Math.sin(f * 2.6) * 3.2 * (Math.floor(t / 0.7) % 2 === 0 ? 1 : 0.15) : 0;
  const rotY = interpolate(inn, [0, 1], [26, -7]) + interpolate(t, [0, ev.callStart], [0, 10]);
  const rotX = interpolate(inn, [0, 1], [14, 5]);
  const push = interpolate(t, [0, ev.callStart], [0.94, 1.06], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const W = 458, H = 944;
  const sec = Math.max(0, Math.floor(t - ev.answer));
  const pressS = 1 - 0.14 * Math.sin(Math.min(1, Math.max(0, (t - ev.answer + 0.12) / 0.3)) * Math.PI);
  const pulse = 1 + 0.06 * Math.sin(f / 3.2);
  return (
    <div style={{position: "absolute", left: 0, top: 0, width: 1080, height: 1920, perspective: 2200, opacity: 1 - out, pointerEvents: "none"}}>
      {/* glow behind device */}
      <div style={{position: "absolute", left: 540 - 420, top: 470, width: 840, height: 900, borderRadius: "50%", background: `radial-gradient(closest-side, rgba(18,216,208,${0.22 + ans * 0.18}), transparent)`, filter: "blur(10px)"}} />
      <div style={{position: "absolute", left: 540 - W / 2, top: 452, width: W, height: H, transformStyle: "preserve-3d",
        transform: `translateY(${(1 - inn) * 260 - out * 120}px) translateX(${buzz}px) rotateY(${rotY}deg) rotateX(${rotX}deg) rotateZ(${buzz * 0.25}deg) scale(${push * (0.82 + inn * 0.18) * (1 - out * 0.25)})`}}>
        {/* side buttons */}
        <div style={{position: "absolute", left: -7, top: 190, width: 8, height: 46, borderRadius: 4, background: "#2c2c30"}} />
        <div style={{position: "absolute", left: -7, top: 262, width: 8, height: 84, borderRadius: 4, background: "#2c2c30"}} />
        <div style={{position: "absolute", left: -7, top: 362, width: 8, height: 84, borderRadius: 4, background: "#2c2c30"}} />
        <div style={{position: "absolute", right: -7, top: 300, width: 8, height: 130, borderRadius: 4, background: "#2c2c30"}} />
        <div style={{position: "absolute", inset: 0, borderRadius: 80, background: "linear-gradient(145deg,#5b5e66,#1d1e22 30%,#0c0c0e 70%,#3a3c42)", padding: 5, boxShadow: "0 60px 120px rgba(0,0,0,0.7), 0 0 0 1px rgba(255,255,255,0.08)"}}>
          <div style={{position: "absolute", inset: 5, borderRadius: 75, background: "#000", padding: 13}}>
            <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 63, overflow: "hidden", background: "#0b1220"}}>
              {/* wallpaper */}
              <div style={{position: "absolute", inset: -40, background: "radial-gradient(60% 40% at 30% 20%, rgba(11,178,224,0.55), transparent 70%), radial-gradient(60% 45% at 80% 75%, rgba(22,112,224,0.6), transparent 70%), linear-gradient(170deg,#18304d,#0a1424 55%,#060b14)", filter: "blur(4px)", transform: `translateX(${-rotY * 1.2}px)`}} />
              <div style={{position: "absolute", inset: 0, background: `rgba(0,0,0,${0.18 + ans * 0.25})`}} />
              <StatusBar />
              {/* dynamic island */}
              <div style={{position: "absolute", top: 16, left: "50%", transform: "translateX(-50%)", width: ans > 0.5 ? 196 : 132, height: 38, borderRadius: 20, background: "#000", zIndex: 6, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 14px"}}>
                {ans > 0.5 && <><div style={{width: 22, height: 22, borderRadius: "50%", background: "#2BC46B", display: "flex", alignItems: "center", justifyContent: "center"}}><Phone size={14} color="#fff" /></div><div style={{fontSize: 17, fontWeight: 600, color: "#2BC46B", fontFamily: "Poppins"}}>0:{String(sec).padStart(2, "0")}</div></>}
              </div>
              {/* caller block */}
              <div style={{position: "absolute", top: 118 - ans * 8, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Poppins"}}>
                <div style={{fontSize: 22, fontWeight: 500, color: "rgba(255,255,255,0.7)", height: 30}}>{ringing ? `${cfg.ringNote}` : `0:${String(sec).padStart(2, "0")}`}</div>
                <div style={{fontSize: 60, fontWeight: 500, letterSpacing: -1, marginTop: 4}}>{cfg.phoneCaller}</div>
                <div style={{fontSize: 24, fontWeight: 500, color: "rgba(255,255,255,0.72)", marginTop: 2}}>{cfg.phoneSub}</div>
                <div style={{display: "inline-flex", alignItems: "center", gap: 10, marginTop: 22, padding: "10px 22px", borderRadius: 99, background: GRAD, color: INK, fontSize: 26, fontWeight: 800, letterSpacing: 2,
                  opacity: Math.min(1, rev * 1.4), transform: `scale(${0.4 + rev * 0.6}) translateY(${(1 - rev) * 20}px)`, boxShadow: `0 0 ${50 * rev}px rgba(18,216,208,0.9)`}}>AI AGENT</div>
              </div>
              {/* incoming controls */}
              <div style={{position: "absolute", left: 0, right: 0, bottom: 70, opacity: 1 - ans, transform: `translateY(${ans * 60}px)`}}>
                <div style={{display: "flex", justifyContent: "space-between", padding: "0 34px", marginBottom: 46}}>
                  <RoundBtn bg="rgba(255,255,255,0.2)" size={62} label="Remind Me" icon={<Ico d={IC.alarm} size={30} stroke />} />
                  <RoundBtn bg="rgba(255,255,255,0.2)" size={62} label="Message" icon={<Ico d={IC.msg} size={30} stroke />} />
                </div>
                <div style={{display: "flex", justifyContent: "space-between", padding: "0 28px"}}>
                  <RoundBtn bg="#EB4B4B" size={104} label="Decline" icon={<div style={{transform: "rotate(135deg)"}}><Phone size={50} color="#fff" /></div>} />
                  <RoundBtn bg="#34C759" size={104} label="Accept" s={ringing ? pulse : pressS} icon={<Phone size={50} color="#fff" />} />
                </div>
              </div>
              {/* in-call controls */}
              <div style={{position: "absolute", left: 0, right: 0, bottom: 64, opacity: ans, transform: `translateY(${(1 - ans) * 80}px)`}}>
                <div style={{display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 34, padding: "0 30px", justifyItems: "center"}}>
                  <RoundBtn bg="rgba(255,255,255,0.22)" size={98} label="speaker" icon={<Ico d={IC.speaker} stroke />} />
                  <RoundBtn bg="rgba(255,255,255,0.22)" size={98} label="FaceTime" icon={<Ico d={IC.video} stroke />} />
                  <RoundBtn bg="rgba(255,255,255,0.22)" size={98} label="mute" icon={<Ico d={IC.mute} stroke />} />
                  <RoundBtn bg="rgba(255,255,255,0.22)" size={98} label="add" icon={<Ico d={IC.add} stroke />} />
                  <RoundBtn bg="#EB4B4B" size={98} label="end" icon={<div style={{transform: "rotate(135deg)"}}><Phone size={46} color="#fff" /></div>} />
                  <RoundBtn bg="rgba(255,255,255,0.22)" size={98} label="keypad" icon={<Ico d={IC.keypad} stroke />} />
                </div>
              </div>
              {/* answer flash */}
              <div style={{position: "absolute", inset: 0, background: "#34C759", opacity: interpolate(t, [ev.answer - 0.02, ev.answer + 0.05, ev.answer + 0.4], [0, 0.35, 0], clamp)}} />
              {/* glass reflection */}
              <div style={{position: "absolute", inset: 0, background: `linear-gradient(${115 + rotY}deg, rgba(255,255,255,0.10), transparent 35%, transparent 70%, rgba(255,255,255,0.05))`}} />
              <div style={{position: "absolute", bottom: 10, left: "50%", transform: "translateX(-50%)", width: 150, height: 6, borderRadius: 3, background: "rgba(255,255,255,0.85)"}} />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

const Row: React.FC<{label: string; value: string; at: number; last?: boolean}> = ({label, value, at, last}) => {
  const {f, fps, t} = useT();
  const s = sp(f, fps, at, 12);
  const on = t >= at;
  const chars = Math.max(0, Math.floor((t - at) * 28));
  return (
    <div style={{display: "flex", alignItems: "center", padding: "0 34px", height: 92, borderBottom: last ? "none" : "1.5px solid rgba(255,255,255,0.07)", background: on ? `rgba(18,216,208,${0.16 * (1 - Math.min(1, (t - at) / 1.2))})` : "transparent"}}>
      <div style={{width: 250, fontSize: 30, fontWeight: 600, color: "rgba(255,255,255,0.5)"}}>{label}</div>
      <div style={{flex: 1, fontSize: 38, fontWeight: 700, color: on ? "#fff" : "rgba(255,255,255,0.18)"}}>{on ? value.slice(0, chars) : "— — —"}</div>
      <div style={{width: 54, height: 54, borderRadius: "50%", background: on ? GRAD : "rgba(255,255,255,0.07)", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${on ? 0.6 + s * 0.4 : 1})`}}>{on && <Check size={32} color={INK} />}</div>
    </div>
  );
};

const CallStage: React.FC = () => {
  const {f, fps, t} = useT();
  const inn = sp(f, fps, ev.callStart - 0.05, 14);
  const out = interpolate(t, [ev.cta - 0.25, ev.cta], [1, 0], clamp);
  const env = data.envCall as number[];
  const sec = Math.max(0, Math.floor(t - ev.callStart));
  const groups = data.groups as {t0: number; t1: number; spk: string}[][];
  let spk = "A";
  groups.forEach((g) => { if (t >= g[0].t0 - 0.05 && g[0].spk !== "V") spk = g[0].spk; });
  const wa = sp(f, fps, ev.wa + 0.15, 13);
  const push = interpolate(t, [ev.callStart, ev.cta], [1, 1.04], clamp);
  return (
    <div style={{position: "absolute", left: 70, top: 528, width: 940, opacity: out * Math.min(1, inn * 1.5), transform: `translateY(${(1 - inn) * 80}px) scale(${push * (0.95 + out * 0.05)})`, fontFamily: "Poppins"}}>
      <div style={{...card, padding: "30px 34px 26px"}}>
        <div style={{display: "flex", alignItems: "center", gap: 24}}>
          <div style={{width: 104, height: 104, borderRadius: "50%", background: GRAD, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 54, fontWeight: 800, color: INK, boxShadow: `0 0 ${20 + (spk === "A" ? env[f] * 60 : 0)}px rgba(18,216,208,0.7)`}}>{cfg.agentInitial}</div>
          <div style={{flex: 1}}>
            <div style={{fontSize: 46, fontWeight: 800, color: "#fff", lineHeight: 1.1}}>{cfg.agentName} <span style={{fontSize: 26, fontWeight: 700, color: INK, background: GRAD, borderRadius: 10, padding: "3px 12px", verticalAlign: "middle", marginLeft: 8}}>AI AGENT</span></div>
            <div style={{fontSize: 28, fontWeight: 500, color: "rgba(255,255,255,0.55)"}}>{cfg.line}</div>
          </div>
          <div style={{textAlign: "right"}}>
            <div style={{fontSize: 46, fontWeight: 700, color: "#fff", fontVariantNumeric: "tabular-nums"}}>00:{String(sec).padStart(2, "0")}</div>
            <div style={{fontSize: 24, fontWeight: 700, color: "#ff5a5f", letterSpacing: 2}}><span style={{opacity: f % 30 < 18 ? 1 : 0.25}}>●</span> LIVE</div>
          </div>
        </div>
        <div style={{display: "flex", alignItems: "center", justifyContent: "center", gap: 7, height: 120, marginTop: 14}}>
          {Array.from({length: 44}).map((_, i) => {
            const v = env[Math.max(0, f - (43 - i) * 2)] || 0;
            const h = 10 + Math.pow(v, 0.7) * 104 * (0.65 + hash(i, Math.floor(f / 2)) * 0.35);
            return <div key={i} style={{width: 12, height: h, borderRadius: 6, background: spk === "A" ? `linear-gradient(${TEAL}, ${BLUE})` : "rgba(255,255,255,0.75)", opacity: 0.35 + (i / 43) * 0.65}} />;
          })}
        </div>
        <div style={{textAlign: "center", fontSize: 24, fontWeight: 600, color: "rgba(255,255,255,0.45)", marginTop: 6, letterSpacing: 1}}>{cfg.callLabel}</div>
      </div>
      <div style={{...card, marginTop: 26, overflow: "hidden"}}>
        <div style={{display: "flex", justifyContent: "space-between", alignItems: "center", padding: "22px 34px", borderBottom: "1.5px solid rgba(255,255,255,0.1)"}}>
          <div style={{fontSize: 30, fontWeight: 800, color: TEAL, letterSpacing: 3}}>{cfg.leadTitle}</div>
          <div style={{fontSize: 26, fontWeight: 600, color: "rgba(255,255,255,0.45)"}}>{cfg.leadSub}</div>
        </div>
        {(data as unknown as {rows: {label: string; value: string; at: number}[]}).rows.map((r, i, arr) => <Row key={i} label={r.label} value={r.value} at={r.at} last={i === arr.length - 1} />)}
      </div>
      <div style={{position: "absolute", left: 30, right: 30, top: -150, height: 150, borderRadius: 34, background: "#fff", boxShadow: "0 30px 80px rgba(0,0,0,0.6)", display: "flex", alignItems: "center", gap: 24, padding: "0 30px", opacity: Math.min(1, wa * 2), transform: `translateY(${(1 - wa) * -260 + 318}px) scale(${0.9 + wa * 0.1})`}}>
        <div style={{width: 92, height: 92, borderRadius: 24, background: INK, display: "flex", alignItems: "center", justifyContent: "center"}}><Mark size={56} /></div>
        <div style={{flex: 1}}>
          <div style={{fontSize: 30, fontWeight: 700, color: "#111"}}>{cfg.waApp} <span style={{fontWeight: 500, color: "#888", fontSize: 26}}>· {cfg.waTitle} · now</span></div>
          <div style={{fontSize: 30, fontWeight: 500, color: "#333"}}>{cfg.waText}</div>
        </div>
      </div>
    </div>
  );
};

const LogoStage: React.FC = () => {
  const {f, fps, t} = useT();
  const s = sp(f, fps, ev.logo - 0.1, 11);
  const out = interpolate(t, [ev.comment - 0.3, ev.comment - 0.05], [1, 0], clamp);
  const chips = ["₹4 per minute", "Answers 24×7", "Picks up on ring 1", "Hindi, English and regional languages"];
  const vb = (word as {vb: string}).vb;
  return (
    <div style={{position: "absolute", left: 0, top: 560, width: 1080, textAlign: "center", fontFamily: "Poppins", opacity: out}}>
      <div style={{display: "inline-flex", alignItems: "center", gap: 34, transform: `scale(${0.6 + s * 0.4})`, opacity: Math.min(1, s * 1.5), filter: `drop-shadow(0 0 ${60 * s}px rgba(18,216,208,0.55))`}}>
        <Mark size={210} />
        <div style={{textAlign: "left"}}>
          <svg width={430} height={62} viewBox={vb} style={{color: "#fff", display: "block"}}>{(word as {paths: string[]}).paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg>
          <div style={{fontSize: 74, fontWeight: 800, color: TEAL, letterSpacing: 10, lineHeight: 1.1, marginTop: 10}}>AI</div>
        </div>
      </div>
      <div style={{fontSize: 40, fontWeight: 600, color: "rgba(255,255,255,0.7)", marginTop: 36, opacity: sp(f, fps, ev.logo + 0.4, 20)}}>The AI calling agent for Indian businesses</div>
      <div style={{display: "flex", flexWrap: "wrap", justifyContent: "center", gap: 20, padding: "0 70px", marginTop: 50}}>
        {chips.map((c, i) => {
          const k = sp(f, fps, ev.chips + i * 0.35, 12);
          return <div key={i} style={{fontSize: 38, fontWeight: 700, color: i === 0 ? INK : "#fff", background: i === 0 ? GRAD : "rgba(255,255,255,0.08)", border: "1.5px solid rgba(255,255,255,0.14)", borderRadius: 99, padding: "16px 34px", opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 40}px) scale(${0.85 + k * 0.15})`}}>{c}</div>;
        })}
      </div>
    </div>
  );
};

const CommentStage: React.FC = () => {
  const {f, fps, t} = useT();
  const s = sp(f, fps, ev.comment - 0.05, 13);
  const out = interpolate(t, [ev.follow - 0.25, ev.follow], [1, 0], clamp);
  const typed = "TRIAL".slice(0, Math.max(0, Math.floor((t - ev.comment - 0.35) / 0.12) + 1));
  const posted = sp(f, fps, ev.comment + 1.1, 13);
  const dm = sp(f, fps, ev.dm, 12);
  return (
    <div style={{position: "absolute", left: 90, top: 560, width: 900, fontFamily: "Poppins", opacity: out * Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 60}px)`}}>
      <div style={{...card, padding: 34}}>
        <div style={{fontSize: 30, fontWeight: 700, color: "rgba(255,255,255,0.55)", textAlign: "center", marginBottom: 22}}>Comments</div>
        <div style={{display: "flex", gap: 20, alignItems: "center", height: 96, opacity: posted, transform: `translateY(${(1 - posted) * 30}px)`}}>
          <div style={{width: 74, height: 74, borderRadius: "50%", background: "linear-gradient(135deg,#8b5cf6,#ec4899)"}} />
          <div><div style={{fontSize: 26, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>your_business · now</div><div style={{fontSize: 40, fontWeight: 800, color: "#fff"}}>TRIAL</div></div>
        </div>
        <div style={{display: "flex", alignItems: "center", marginTop: 20, height: 100, borderRadius: 99, border: `2px solid ${TEAL}`, padding: "0 36px", background: "rgba(0,0,0,0.3)"}}>
          <div style={{flex: 1, fontSize: 44, fontWeight: 800, color: "#fff", letterSpacing: 2}}>{posted > 0.5 ? "" : typed}<span style={{opacity: f % 16 < 9 ? 1 : 0, color: TEAL}}>|</span></div>
          <div style={{fontSize: 36, fontWeight: 700, color: CYAN}}>Post</div>
        </div>
      </div>
      <div style={{marginTop: 30, display: "flex", gap: 20, alignItems: "flex-end", opacity: Math.min(1, dm * 1.5), transform: `translateY(${(1 - dm) * 50}px) scale(${0.9 + dm * 0.1})`, transformOrigin: "left bottom"}}>
        <div style={{width: 84, height: 84, borderRadius: "50%", background: INK, border: `2px solid ${TEAL}`, display: "flex", alignItems: "center", justifyContent: "center"}}><Mark size={48} /></div>
        <div style={{background: "#fff", borderRadius: "34px 34px 34px 8px", padding: "26px 32px", maxWidth: 720}}>
          <div style={{fontSize: 34, fontWeight: 600, color: "#111", lineHeight: 1.3}}>Here's your free 10-minute trial of Dynamo AI</div>
          <div style={{marginTop: 18, background: GRAD, color: INK, fontSize: 36, fontWeight: 800, borderRadius: 18, padding: "16px 0", textAlign: "center"}}>Start free trial</div>
        </div>
      </div>
    </div>
  );
};

const FollowStage: React.FC = () => {
  const {f, fps, t} = useT();
  const s = sp(f, fps, ev.follow, 12);
  const fol = sp(f, fps, ev.follow + 0.8, 11);
  const done = t >= ev.follow + 0.8;
  return (
    <div style={{position: "absolute", left: 130, top: 600, width: 820, ...card, padding: "50px 44px", fontFamily: "Poppins", textAlign: "center", opacity: Math.min(1, s * 1.5), transform: `scale(${0.85 + s * 0.15})`}}>
      <div style={{width: 200, height: 200, borderRadius: "50%", margin: "0 auto", background: INK, border: `5px solid ${TEAL}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 0 70px rgba(18,216,208,0.5)"}}><Mark size={112} /></div>
      <div style={{fontSize: 60, fontWeight: 800, color: "#fff", marginTop: 26}}>@dynamo.asi</div>
      <div style={{fontSize: 32, fontWeight: 500, color: "rgba(255,255,255,0.6)"}}>Real AI calls, every day</div>
      <div style={{marginTop: 34, height: 110, borderRadius: 26, fontSize: 46, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center", gap: 16, background: done ? "rgba(255,255,255,0.1)" : GRAD, color: done ? "#fff" : INK, transform: `scale(${done ? 0.94 + fol * 0.06 : 1 + Math.sin(f / 4) * 0.02})`}}>
        {done ? <>Following <Check size={44} color="#fff" /></> : "Follow"}
      </div>
    </div>
  );
};

export const Reel: React.FC = () => {
  const {t} = useT();
  return (
    <AbsoluteFill>
      <Background />
      <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Poppins"}}>
        <div style={{display: "flex", alignItems: "center", gap: 14}}><Mark size={46} /><svg width={176} height={25.4} viewBox={(word as {vb: string}).vb} style={{color: "#fff"}}>{(word as {paths: string[]}).paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg><span style={{fontSize: 30, fontWeight: 800, color: TEAL, letterSpacing: 3}}>AI</span></div>
        <span style={{fontSize: 28, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>@dynamo.asi</span>
      </div>
      <Headline />
      {t < ev.callStart + 0.6 && <PhoneStage />}
      {t >= ev.callStart - 0.05 && t < ev.cta && <CallStage />}
      {t >= ev.cta - 0.1 && t < ev.comment - 0.05 && <LogoStage />}
      {t >= ev.comment - 0.05 && t < ev.follow && <CommentStage />}
      {t >= ev.follow && <FollowStage />}
      <Captions />
      <Audio src={staticFile("mix.wav")} />
    </AbsoluteFill>
  );
};
