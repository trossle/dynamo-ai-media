import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/fonts";
import data from "./ivr.json";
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
const TAGS: Record<string, string> = {I: "PHONE MENU", A: "AI AGENT", C: "CUSTOMER"};
const Captions: React.FC = () => {
  const {f, fps, t} = useT();
  const groups = data.groups as {w: string; t0: number; t1: number; spk: string}[][];
  let gi = -1; groups.forEach((g, i) => { if (t >= g[0].t0 - 0.05) gi = i; });
  if (gi < 0) return null; const g = groups[gi]; if (t > g[g.length - 1].t1 + 0.7) return null;
  const spk = g[0].spk; const s = sp(f, fps, g[0].t0 - 0.05, 16, 0.5);
  return (
    <div style={{position: "absolute", top: 1470, left: 0, width: 1080, textAlign: "center", fontFamily: "Poppins"}}>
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
const KEYS = [["1", ""], ["2", "ABC"], ["3", "DEF"], ["4", "GHI"], ["5", "JKL"], ["6", "MNO"], ["7", "PQRS"], ["8", "TUV"], ["9", "WXYZ"], ["*", ""], ["0", "+"], ["#", ""]];

type Side = "L" | "R";
const IPhone: React.FC<{side: Side; x: number; focus: number}> = ({side, x, focus}) => {
  const {f, fps, t} = useT();
  const W = 430, H = 884;
  const inn = sp(f, fps, side === "L" ? -0.4 : -0.25, 15);
  const L = side === "L";
  // call state
  const startT = L ? 0 : ev.rDial;
  const ansT = L ? ev.lAns : ev.rAns;
  const dialing = t >= startT && t < ansT;
  const idle = !L && t < ev.rDial;
  const ended = !L && t >= ev.rEnd;
  let secs = Math.max(0, t - ansT);
  if (L && t > ev.lBack) secs = (ev.lBack - ansT) + Math.pow((t - ev.lBack) / (ev.cta - ev.lBack), 1.6) * (462 - (ev.lBack - ansT));
  if (L && t > ev.cta) secs = 462 + (t - ev.cta);
  if (ended) secs = ev.rEnd - ev.rAns;
  const keypadOn = L && t >= ev.lAns + 0.3 && t < ev.hold + 0.3;
  const kp = sp(f, fps, ev.lAns + 0.3, 16) * (1 - sp(f, fps, ev.hold + 0.3, 16));
  const press = L ? Math.max(0, 1 - Math.abs(t - ev.press1 - 0.08) / 0.18) : 0;
  const onHold = L && t >= ev.hold;
  const ansPop = sp(f, fps, ansT, 12);
  const wa = !L ? sp(f, fps, ev.wa, 13) * (1 - sp(f, fps, ev.wa + 2.6, 16)) : 0;
  const ff = L && t > ev.lBack && t < ev.cta ? 1 : 0;
  const tilt = (L ? 8 : -8) * (1 - focus * 0.6);
  return (
    <div style={{position: "absolute", left: x - W / 2, top: 540, width: W, height: H, transformStyle: "preserve-3d",
      transform: `translateY(${(1 - inn) * 300}px) rotateY(${tilt}deg) scale(${(0.84 + focus * 0.16) * (0.85 + inn * 0.15)})`, filter: `brightness(${0.5 + focus * 0.5}) saturate(${0.6 + focus * 0.4})`}}>
      <div style={{position: "absolute", inset: 0, borderRadius: 74, background: "linear-gradient(145deg,#5b5e66,#1d1e22 30%,#0c0c0e 70%,#3a3c42)", padding: 5, boxShadow: `0 50px 110px rgba(0,0,0,0.7), 0 0 ${focus * 90}px rgba(18,216,208,${!L ? 0.35 * focus : 0})`}}>
        <div style={{position: "absolute", inset: 5, borderRadius: 69, background: "#000", padding: 12}}>
          <div style={{position: "relative", width: "100%", height: "100%", borderRadius: 58, overflow: "hidden", background: "#0b1220"}}>
            <div style={{position: "absolute", inset: -40, background: L ? "radial-gradient(60% 40% at 30% 20%, rgba(120,130,150,0.45), transparent 70%), linear-gradient(170deg,#2a2f3a,#12151c 60%,#0a0c10)" : "radial-gradient(60% 40% at 30% 20%, rgba(11,178,224,0.55), transparent 70%), radial-gradient(60% 45% at 80% 75%, rgba(22,112,224,0.6), transparent 70%), linear-gradient(170deg,#18304d,#0a1424 55%,#060b14)", filter: "blur(4px)"}} />
            <div style={{position: "absolute", inset: 0, background: "rgba(0,0,0,0.3)"}} />
            <StatusBar clock={L ? "7:52" : "7:52"} batt={L ? 64 : 64} />
            <div style={{position: "absolute", top: 14, left: "50%", transform: "translateX(-50%)", width: 120, height: 34, borderRadius: 18, background: "#000", zIndex: 6}} />
            {idle ? (
              <div style={{position: "absolute", top: 150, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Poppins"}}>
                <div style={{fontSize: 22, fontWeight: 500, opacity: 0.7}}>Wednesday, 9 December</div>
                <div style={{fontSize: 120, fontWeight: 600, letterSpacing: -4, lineHeight: 1.1}}>7:52</div>
              </div>
            ) : (
              <>
                <div style={{position: "absolute", top: 96, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Poppins"}}>
                  <div style={{fontSize: 20, fontWeight: 500, color: "rgba(255,255,255,0.72)", height: 28}}>
                    {dialing ? "calling…" : ended ? "Call ended" : onHold ? <span style={{display: "inline-flex", alignItems: "center", gap: 6}}><Ico d={IC.note} size={20} /> on hold</span> : "connected"}
                  </div>
                  <div style={{fontSize: 42, fontWeight: 500, letterSpacing: -1, marginTop: 2, whiteSpace: "nowrap"}}>{L ? "Service Centre" : "CoolCare AC"}</div>
                  <div style={{fontSize: 30, fontWeight: 500, color: ff ? TEAL : "rgba(255,255,255,0.85)", marginTop: 4, fontVariantNumeric: "tabular-nums"}}>{dialing ? "" : mmss(secs)}{ff ? "  ▶▶" : ""}</div>
                  {!L && t >= ev.rAns && (
                    <div style={{display: "inline-flex", alignItems: "center", gap: 8, marginTop: 16, padding: "8px 18px", borderRadius: 99, background: GRAD, color: INK, fontSize: 22, fontWeight: 800, letterSpacing: 1.5, transform: `scale(${0.4 + ansPop * 0.6})`, opacity: Math.min(1, ansPop * 1.4), boxShadow: `0 0 ${40 * ansPop}px rgba(18,216,208,0.8)`}}>
                      {ended ? <><Check size={22} color={INK} /> BOOKED</> : "ANSWERED · RING 1"}
                    </div>
                  )}
                </div>
                {/* keypad overlay (phone menu) */}
                {L && kp > 0.01 && (
                  <div style={{position: "absolute", left: 0, right: 0, top: 290, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 18, padding: "0 48px", justifyItems: "center", opacity: kp, transform: `translateY(${(1 - kp) * 40}px)`}}>
                    {KEYS.map(([k, sub], i) => (
                      <div key={i} style={{width: 86, height: 86, borderRadius: "50%", background: k === "1" ? `rgba(255,255,255,${0.22 + press * 0.6})` : "rgba(255,255,255,0.18)", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", color: k === "1" && press > 0.3 ? INK : "#fff", fontFamily: "Poppins", transform: `scale(${k === "1" ? 1 - press * 0.08 : 1})`}}>
                        <div style={{fontSize: 38, fontWeight: 500, lineHeight: 1}}>{k}</div><div style={{fontSize: 11, fontWeight: 600, letterSpacing: 2, height: 13}}>{sub}</div>
                      </div>
                    ))}
                  </div>
                )}
                {/* in-call grid */}
                {!keypadOn && !dialing && !ended && (
                  <div style={{position: "absolute", left: 0, right: 0, bottom: 64, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", rowGap: 26, padding: "0 20px", justifyItems: "center", opacity: L ? 1 - kp : ansPop}}>
                    <Btn d={IC.speaker} label="speaker" on={!L} /><Btn d={IC.video} label="FaceTime" /><Btn d={IC.mute} label="mute" />
                    <Btn d={IC.add} label="add" /><Btn label="end" red><div style={{transform: "rotate(135deg)"}}><Phone size={40} color="#fff" /></div></Btn><Btn d={IC.keypad} label="keypad" on={L && keypadOn} />
                  </div>
                )}
                {(dialing || keypadOn) && (
                  <div style={{position: "absolute", left: 0, right: 0, bottom: 64, display: "flex", justifyContent: "center"}}>
                    <div style={{width: 84, height: 84, borderRadius: "50%", background: "#EB4B4B", display: "flex", alignItems: "center", justifyContent: "center"}}><div style={{transform: "rotate(135deg)"}}><Phone size={40} color="#fff" /></div></div>
                  </div>
                )}
                {ended && (
                  <div style={{position: "absolute", left: 26, right: 26, bottom: 70, borderRadius: 30, background: "rgba(255,255,255,0.12)", padding: "22px 24px", fontFamily: "Poppins", color: "#fff"}}>
                    <div style={{fontSize: 18, fontWeight: 700, color: TEAL, letterSpacing: 2}}>BOOKING</div>
                    <div style={{fontSize: 28, fontWeight: 700, marginTop: 4}}>AC service</div>
                    <div style={{fontSize: 22, fontWeight: 500, opacity: 0.75}}>Tomorrow · 11:00 AM</div>
                  </div>
                )}
              </>
            )}
            {/* WhatsApp banner */}
            {!L && wa > 0.01 && (
              <div style={{position: "absolute", left: 14, right: 14, top: 12, borderRadius: 26, background: "rgba(245,245,247,0.96)", padding: "16px 18px", display: "flex", gap: 14, alignItems: "center", transform: `translateY(${(1 - wa) * -160}px)`, zIndex: 9, boxShadow: "0 12px 30px rgba(0,0,0,0.4)"}}>
                <div style={{width: 58, height: 58, borderRadius: 14, background: "#25D366", display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0}}>
                  <svg width="36" height="36" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z" /></svg>
                </div>
                <div style={{fontFamily: "Poppins", minWidth: 0}}>
                  <div style={{fontSize: 19, fontWeight: 700, color: "#111"}}>CoolCare AC <span style={{fontWeight: 500, color: "#888"}}>· now</span></div>
                  <div style={{fontSize: 18, fontWeight: 500, color: "#333", whiteSpace: "nowrap"}}>Booking confirmed: tomorrow, 11:00 AM</div>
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
  <div style={{position: "absolute", left: x - 220, width: 440, top: 470, textAlign: "center", fontFamily: "Poppins", opacity: 0.45 + focus * 0.55}}>
    <span style={{display: "inline-block", fontSize: 24, fontWeight: 800, letterSpacing: 2, padding: "7px 18px", borderRadius: 99, background: teal ? GRAD : "rgba(255,255,255,0.14)", color: teal ? INK : "#fff"}}>{label}</span>
    <span style={{fontSize: 22, fontWeight: 600, color: "rgba(255,255,255,0.6)", marginLeft: 10}}>{sub}</span>
  </div>
);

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

export const Ivr: React.FC = () => {
  const {f, fps, t} = useT();
  // focus: 0..1 per side
  const toR = sp(f, fps, ev.rDial - 0.15, 18) - sp(f, fps, ev.lBack - 0.15, 18);
  const toL = sp(f, fps, ev.lAns - 0.2, 18) * (1 - toR);
  const both = 1 - sp(f, fps, ev.lAns - 0.2, 18);
  const ctaS = sp(f, fps, ev.comment - 0.1, 16);
  const fL = Math.max(both * 0.85, toL), fR = Math.max(both * 0.85, toR);
  const cam = interpolate(toR - toL, [-1, 1], [40, -40]);
  const push = interpolate(t, [0, data.total], [1, 1.05]);
  return (
    <AbsoluteFill>
      <Background />
      <div style={{position: "absolute", top: 62, left: 60, right: 60, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Poppins"}}>
        <div style={{display: "flex", alignItems: "center", gap: 14}}><Mark size={46} /><svg width={176} height={25.4} viewBox={vb} style={{color: "#fff"}}>{paths.map((d, i) => <path key={i} d={d} fill="currentColor" />)}</svg><span style={{fontSize: 30, fontWeight: 800, color: TEAL, letterSpacing: 3}}>AI</span></div>
        <span style={{fontSize: 28, fontWeight: 600, color: "rgba(255,255,255,0.55)"}}>@dynamo.asi</span>
      </div>
      <Headline />
      <div style={{position: "absolute", inset: 0, perspective: 2400, transform: `translateX(${cam}px) scale(${push})`, opacity: 1 - ctaS * 0.75, filter: `blur(${ctaS * 6}px)`}}>
        <SideTag x={290} label="BUSINESS A" sub="phone menu" focus={fL} />
        <SideTag x={790} label="BUSINESS B" sub="Dynamo AI" teal focus={fR} />
        <IPhone side="L" x={290} focus={fL} />
        <IPhone side="R" x={790} focus={fR} />
      </div>
      <CommentCard />
      <div style={{position: "absolute", bottom: 40, left: 0, right: 0, textAlign: "center", fontFamily: "Poppins", fontSize: 24, fontWeight: 600, color: "rgba(255,255,255,0.5)"}}>Dramatization · AI voices · example calls</div>
      <Captions />
      <Audio src={staticFile("ivr.wav")} />
    </AbsoluteFill>
  );
};
