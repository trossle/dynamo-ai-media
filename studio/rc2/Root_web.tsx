import { Composition } from "remotion";
import { Ivr2 } from "./Ivr2";
import { Break2 } from "./Break2";
import { Skit } from "./Skit";
import skit from "./skit.json";
import clinic from "./clinic.json";
import motors from "./motors.json";
import haggle from "./haggle.json";
import angry from "./angry.json";

/* eslint-disable @typescript-eslint/no-explicit-any */
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Sat" component={Skit} durationInFrames={skit.frames} fps={30} width={1080} height={1920} />
    <Composition id="Clinic" component={Ivr2 as any} durationInFrames={clinic.frames} fps={30} width={1080} height={1920} defaultProps={{data: clinic, pal: "signature"}} />
    <Composition id="Motors" component={Ivr2 as any} durationInFrames={motors.frames} fps={30} width={1080} height={1920} defaultProps={{data: motors, pal: "teal"}} />
    <Composition id="Haggle" component={Break2 as any} durationInFrames={haggle.frames} fps={30} width={1080} height={1920} defaultProps={{data: haggle, pal: "green"}} />
    <Composition id="Angry" component={Break2 as any} durationInFrames={angry.frames} fps={30} width={1080} height={1920} defaultProps={{data: angry, pal: "blue"}} />
  </>
);
