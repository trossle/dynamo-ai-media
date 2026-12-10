import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/fonts";
import data from "./skit.json";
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
const TAGS: Record<string, string> = {A: "AI AGENT"};
const Captions: React.FC = () => {
  const {f, fps, t} = useT();
  const groups = data.groups as {w: string; t0: number; t1: number; spk: string}[][];
  let gi = -1; groups.forEach((g, i) => { if (t >= g[0].t0 - 0.05) gi = i; });
  if (gi < 0) return null; const g = groups[gi]; if (t > g[g.length - 1].t1 + 0.7) return null;
  const spk = g[0].spk; const s = sp(f, fps, g[0].t0 - 0.05, 16, 0.5);
  return (
    <div style={{position: "absolute", top: 1680, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
      {spk !== "V" && <div style={{display: "inline-block", fontSize: 26, fontWeight: 700, letterSpacing: 3, padding: "6px 18px", borderRadius: 99, marginBottom: 10, color: spk === "A" ? INK : "#fff", background: spk === "A" ? GRAD : "rgba(255,255,255,0.16)"}}>{TAGS[spk]}</div>}
      <div style={{fontSize: 62, fontWeight: 800, transform: `scale(${0.92 + s * 0.08})`, textShadow: "0 4px 24px rgba(0,0,0,0.8)"}}>
        {g.map((w, i) => { const said = t >= w.t0 - 0.03; const cur = said && (i === g.length - 1 || t < g[i + 1].t0 - 0.03);
          return <span key={i} style={{display: "inline-block", margin: "0 9px", color: cur ? TEAL : said ? "#fff" : "rgba(255,255,255,0.38)", transform: `translateY(${cur ? -4 : 0}px)`}}>{w.w}</span>; })}
      </div>
    </div>
  );
};


type Msg = {spk: string; text: string; t0: number; t1: number; clock: string; show: number; words: {w: string; t0: number; t1: number}[]};
const msgs = (data as unknown as {msgs: Msg[]}).msgs;
const mk = (spk: string, text: string, clock: string): Msg => ({spk, text, clock, t0: -2, t1: -1, show: -9, words: text.split(" ").map((w) => ({w, t0: -2, t1: -1}))});
const cfg = (data as unknown as {cfg: {biz: string; contact: string; div: string; clk1: string; clk2: string; old: string[][]}}).cfg;
const OLD: Msg[] = cfg.old.map(([a, b, c]) => mk(a, b, c));
const estH = (m: Msg) => Math.ceil(m.text.length / 21) * 47 + 66;
const Bubble: React.FC<{m: Msg}> = ({m}) => {
  const {f, fps, t} = useT();
  const s = sp(f, fps, m.show, 14, 0.6);
  const out = m.spk === "T";
  return (
    <div style={{display: "flex", justifyContent: out ? "flex-end" : "flex-start", padding: "0 18px", marginTop: 10, transform: `scale(${0.7 + s * 0.3}) translateY(${(1 - s) * 30}px)`, transformOrigin: out ? "right bottom" : "left bottom", opacity: Math.min(1, s * 2)}}>
      <div style={{maxWidth: 450, background: out ? "#D9FDD3" : "#fff", borderRadius: out ? "18px 4px 18px 18px" : "4px 18px 18px 18px", padding: "10px 14px 8px", boxShadow: "0 1px 1px rgba(0,0,0,0.13)", fontFamily: "Poppins"}}>
        <div style={{fontSize: 33, fontWeight: 500, color: "#111b21", lineHeight: 1.38}}>
          {m.words.map((w, i) => { const said = t >= w.t0 - 0.02; const cur = said && (i === m.words.length - 1 ? t < w.t1 + 0.15 : t < m.words[i + 1].t0 - 0.02);
            return <span key={i} style={{color: cur ? "#0A8F8A" : said ? "#111b21" : "rgba(17,27,33,0.28)", fontWeight: cur ? 700 : 500}}>{w.w} </span>; })}
        </div>
        <div style={{display: "flex", justifyContent: "flex-end", alignItems: "center", gap: 4, fontSize: 15, color: "#667781", marginTop: 2}}>
          {m.clock}
          {out && <svg width="18" height="12" viewBox="0 0 18 12" fill="none" stroke="#53bdeb" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M1 6.5l3 3L10 2.5 M7 9.5l1 1L16 2.5" /></svg>}
        </div>
      </div>
    </div>
  );
};
const ChatPhone: React.FC = () => {
  const {f, fps, t} = useT();
  const W = 580, H = 1180;
  const inn = sp(f, fps, -0.4, 15);
  const vis = msgs.filter((m) => t >= m.show);
  const last = vis[vis.length - 1];
  const lastS = last ? sp(f, fps, last.show, 14, 0.6) : 1;
  const shift = last ? (1 - lastS) * estH(last) : 0;
  const typingFor = msgs.find((m) => t >= m.show - 0.55 && t < m.show);
  const call = sp(f, fps, ev.call - 0.05, 13) * (1 - sp(f, fps, ev.agEnd + 0.25, 15));
  const ans = sp(f, fps, ev.ans, 12);
  const csec = Math.max(0, Math.floor(t - ev.ans));
  const env = (data.envMix as number[])[Math.min(f, data.frames - 1)] || 0;
  // camera: punch toward whoever is speaking
  const cur = [...msgs].reverse().find((m) => t >= m.show);
  const punch = cur ? sp(f, fps, cur.show, 18) : 0;
  const zx = cur ? (cur.spk === "T" ? -1 : 1) * 14 * punch : 0;
  const tilt = interpolate(inn, [0, 1], [18, -4]) + Math.sin(t / 2.2) * 1.5;
  const zoom = 0.86 + inn * 0.14 + punch * 0.025 + call * 0.04;
  return (
    <div style={{position: "absolute", left: 540 - W / 2, top: 450, width: W, height: H, perspective: 2400}}>
      <div style={{position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: `translateY(${(1 - inn) * 320}px) translateX(${zx}px) rotateY(${tilt}deg) rotateX(4deg) scale(${zoom})`}}>
        <div style={{position: "absolute", inset: 0, borderRadius: 86, background: "linear-gradient(145deg,#5b5e66,#1d1e22 30%,#0c0c0e 70%,#3a3c42)", padding: 6, boxShadow: "0 60px 120px rgba(0,0,0,0.7)"}}>
          <div style={{position: "absolute", inset: 6, borderRadius: 80, background: "#000", padding: 14}}>
            <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 68, overflow: "hidden", background: "#EFEAE2"}}>
              {/* header */}
              <div style={{position: "absolute", top: 0, left: 0, right: 0, height: 150, background: "#F6F5F3", borderBottom: "1px solid rgba(0,0,0,0.08)", zIndex: 4}}>
                <div style={{position: "absolute", top: 18, left: 0, right: 0, height: 40, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 40px 0 50px", color: "#000", fontFamily: "Poppins"}}>
                  <div style={{fontSize: 23, fontWeight: 600}}>{t < ev.call ? cfg.clk1 : cfg.clk2}</div>
                  <div style={{display: "flex", alignItems: "center", gap: 7}}>
                    <div style={{display: "flex", alignItems: "flex-end", gap: 2.5, height: 15}}>{[6, 9, 12, 15].map((h, i) => <div key={i} style={{width: 4, height: h, borderRadius: 1.2, background: "#000"}} />)}</div>
                    <div style={{fontSize: 16, fontWeight: 600}}>5G</div>
                    <div style={{width: 34, height: 16, border: "2px solid rgba(0,0,0,0.4)", borderRadius: 5, padding: 1.5}}><div style={{width: "41%", height: "100%", borderRadius: 2.5, background: "#000"}} /></div>
                  </div>
                </div>
                <div style={{position: "absolute", top: 76, left: 20, right: 24, display: "flex", alignItems: "center", gap: 14, fontFamily: "Poppins"}}>
                  <svg width="18" height="30" viewBox="0 0 12 20" fill="none" stroke="#0A84FF" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M10 2L2 10l8 8" /></svg>
                  <div style={{width: 54, height: 54, borderRadius: "50%", background: "linear-gradient(135deg,#9aa6b2,#5f6b78)", color: "#fff", fontSize: 26, fontWeight: 700, display: "flex", alignItems: "center", justifyContent: "center"}}>{cfg.contact[0]}</div>
                  <div style={{flex: 1}}>
                    <div style={{fontSize: 24, fontWeight: 600, color: "#111b21", lineHeight: 1.1}}>{cfg.contact}</div>
                    <div style={{fontSize: 17, fontWeight: 500, color: "#667781"}}>{typingFor && typingFor.spk === "O" ? "typing…" : "online"}</div>
                  </div>
                  <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#0A84FF" strokeWidth="1.8"><path d="M3 7h12v10H3z M15 10.5l6-3.5v10l-6-3.5" /></svg>
                  <svg width="28" height="28" viewBox="0 0 24 24" fill="#0A84FF" style={{marginLeft: 14}}><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z" /></svg>
                </div>
              </div>
              <div style={{position: "absolute", top: 14, left: "50%", transform: "translateX(-50%)", width: 128, height: 36, borderRadius: 19, background: "#000", zIndex: 6}} />
              {/* messages */}
              <div style={{position: "absolute", left: 0, right: 0, top: 150, bottom: 104, display: "flex", flexDirection: "column", justifyContent: "flex-end", overflow: "hidden", paddingBottom: 14}}>
                <div style={{alignSelf: "center", background: "#fff", borderRadius: 10, padding: "5px 14px", fontSize: 16, fontWeight: 600, color: "#54656f", fontFamily: "Poppins", marginBottom: 8, boxShadow: "0 1px 1px rgba(0,0,0,0.1)"}}>Today</div>
                <div style={{transform: `translateY(${shift}px)`}}>{OLD.map((m, i) => <Bubble key={"o" + i} m={m} />)}<div style={{alignSelf: "center", textAlign: "center", margin: "14px 0 4px"}}><span style={{background: "#fff", borderRadius: 10, padding: "5px 14px", fontSize: 16, fontWeight: 600, color: "#54656f", fontFamily: "Poppins"}}>{cfg.div}</span></div>{vis.map((m, i) => <Bubble key={i} m={m} />)}</div>
                {typingFor && (
                  <div style={{display: "flex", justifyContent: typingFor.spk === "T" ? "flex-end" : "flex-start", padding: "10px 18px 0"}}>
                    <div style={{background: typingFor.spk === "T" ? "#D9FDD3" : "#fff", borderRadius: 18, padding: "14px 18px", display: "flex", gap: 6}}>
                      {[0, 1, 2].map((i) => <div key={i} style={{width: 10, height: 10, borderRadius: "50%", background: "#8696a0", transform: `translateY(${Math.sin(f / 3 + i) * 3}px)`}} />)}
                    </div>
                  </div>
                )}
              </div>
              {/* input bar */}
              <div style={{position: "absolute", left: 0, right: 0, bottom: 0, height: 104, background: "#F6F5F3", display: "flex", alignItems: "center", gap: 14, padding: "0 20px 22px"}}>
                <div style={{fontSize: 36, color: "#0A84FF", fontWeight: 300}}>+</div>
                <div style={{flex: 1, height: 46, borderRadius: 23, background: "#fff", border: "1px solid rgba(0,0,0,0.08)"}} />
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0A84FF" strokeWidth="1.8"><path d="M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0z M5.5 11a6.5 6.5 0 0 0 13 0 M12 17.5V21" /></svg>
              </div>
              {/* night dim + live call activity (hero) */}
              <div style={{position: "absolute", inset: 0, background: `rgba(4,10,20,${call * 0.55})`, zIndex: 7}} />
              <div style={{position: "absolute", left: 16, right: 16, top: 14, zIndex: 8, height: interpolate(call, [0, 1], [36, 300]), borderRadius: interpolate(call, [0, 1], [19, 46]), background: "#000", overflow: "hidden",
                transform: `scaleX(${interpolate(call, [0, 1], [0.24, 1])})`, boxShadow: `0 30px 70px rgba(0,0,0,0.5), 0 0 ${ans * call * 70}px rgba(18,216,208,0.45)`}}>
                <div style={{opacity: Math.max(0, call * 1.6 - 0.6), padding: "26px 30px", fontFamily: "Poppins", color: "#fff"}}>
                  <div style={{display: "flex", alignItems: "center", gap: 18}}>
                    <div style={{width: 76, height: 76, borderRadius: "50%", background: ans > 0.5 ? INK : "#34C759", border: ans > 0.5 ? `3px solid ${TEAL}` : "none", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${t < ev.ans ? 1 + Math.sin(f / 2.5) * 0.06 : 1})`}}>{ans > 0.5 ? <Mark size={44} /> : <Phone size={40} color="#fff" />}</div>
                    <div style={{flex: 1}}>
                      <div style={{fontSize: 19, fontWeight: 600, color: "rgba(255,255,255,0.6)"}}>{cfg.biz}</div>
                      <div style={{fontSize: 30, fontWeight: 700}}>{ans > 0.5 ? "Answered by Dynamo AI" : "Incoming call…"}</div>
                    </div>
                    <div style={{fontSize: 26, fontWeight: 700, color: ans > 0.5 ? TEAL : "#34C759", fontVariantNumeric: "tabular-nums"}}>{ans > 0.5 ? `0:${String(csec).padStart(2, "0")}` : cfg.clk2}</div>
                  </div>
                  <div style={{display: "flex", alignItems: "center", justifyContent: "center", gap: 6, height: 110, marginTop: 18, opacity: ans}}>
                    {Array.from({length: 34}).map((_, i) => { const h = 8 + Math.pow(env, 0.7) * 90 * (0.55 + hash(i, Math.floor(f / 2)) * 0.45);
                      return <div key={i} style={{width: 9, height: h, borderRadius: 5, background: `linear-gradient(${TEAL}, ${BLUE})`, opacity: 0.4 + (i / 33) * 0.6}} />; })}
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
const CommentCard: React.FC = () => {
  const {f, fps, t} = useT();
  const s = sp(f, fps, ev.comment - 0.05, 13);
  const typed = "TRIAL".slice(0, Math.max(0, Math.floor((t - ev.comment - 0.35) / 0.12) + 1));
  const posted = sp(f, fps, ev.comment + 1.1, 13); const dm = sp(f, fps, ev.dm, 12);
  if (t < ev.comment - 0.1) return null;
  return (
    <div style={{position: "absolute", left: 90, top: 600, width: 900, fontFamily: "Poppins", opacity: Math.min(1, s * 1.5), transform: `translateY(${(1 - s) * 60}px)`}}>
      <div style={{background: "linear-gradient(180deg, rgba(20,38,62,0.98), rgba(11,24,42,0.98))", border: "1.5px solid rgba(255,255,255,0.10)", borderRadius: 44, boxShadow: "0 40px 90px rgba(0,0,0,0.6)", padding: 34}}>
        <div style={{fontSize: 30, fontWeight: 700, color: "rgba(255,255,255,0.55)", textAlign: "center", marginBottom: 22}}>Comments</div>
        <div style={{display: "flex", gap: 20, alignItems: "center", height: 96, opacity: posted, transform: `translateY(${(1 - posted) * 30}px)`}}>
          <div style={{width: 74, height: 74, borderRadius: "50%", background: "linear-gradient(135deg,#0BB2E0,#1670E0)"}} />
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


export const Skit: React.FC = () => {
  const {f, fps} = useT();
  const ctaS = sp(f, fps, ev.comment - 0.1, 16);
  return (
    <AbsoluteFill>
      <Background />
      <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Poppins"}}>
        <div style={{display: "flex", alignItems: "center", gap: 14}}><Mark size={46} /><svg width={176} height={25.4} viewBox={vb} style={{color: "#fff"}}>{paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg><span style={{fontSize: 30, fontWeight: 800, color: TEAL, letterSpacing: 3}}>AI</span></div>
        <span style={{fontSize: 28, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>@dynamo.asi</span>
      </div>
      <Headline />
      <div style={{position: "absolute", inset: 0, opacity: 1 - ctaS * 0.75, filter: `blur(${ctaS * 6}px)`}}><ChatPhone /></div>
      <CommentCard />
      <div style={{position: "absolute", bottom: 40, left: 0, right: 0, textAlign: "center", fontFamily: "Poppins", fontSize: 24, fontWeight: 600, color: "rgba(255,255,255,0.5)"}}>Dramatization · AI voices · example call</div>
      <Captions />
      <Audio src={staticFile("skit.wav")} />
    </AbsoluteFill>
  );
};
