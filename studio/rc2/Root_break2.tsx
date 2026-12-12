import { Composition } from "remotion";
import { Break2 } from "./Break2";
import haggle from "./haggle.json";
import angry from "./angry.json";
import trial from "./trial.json";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Haggle" component={Break2} durationInFrames={haggle.frames} fps={30} width={1080} height={1920} defaultProps={{data: haggle as any}} />
    <Composition id="Angry" component={Break2} durationInFrames={angry.frames} fps={30} width={1080} height={1920} defaultProps={{data: angry as any}} />
    <Composition id="Trial" component={Break2} durationInFrames={trial.frames} fps={30} width={1080} height={1920} defaultProps={{data: trial as any}} />
  </>
);
