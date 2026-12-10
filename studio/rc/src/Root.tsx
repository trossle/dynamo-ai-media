import { Composition } from "remotion";
import { Reel } from "./Reel";
import { Ivr } from "./Ivr";
import data from "./data.json";
import ivr from "./ivr.json";
import { Skit } from "./Skit";
import skit from "./skit.json";
import { Break } from "./Break";
import brk from "./break.json";
import { Poll } from "./Poll";
import poll from "./poll.json";
import { Give } from "./Give";
import give from "./give.json";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Reel1" component={Reel} durationInFrames={data.frames} fps={30} width={1080} height={1920} />
      <Composition id="Ivr" component={Ivr} durationInFrames={ivr.frames} fps={30} width={1080} height={1920} />
      <Composition id="Skit" component={Skit} durationInFrames={skit.frames} fps={30} width={1080} height={1920} />
      <Composition id="Break" component={Break} durationInFrames={brk.frames} fps={30} width={1080} height={1920} />
      <Composition id="Give" component={Give} durationInFrames={give.frames} fps={30} width={1080} height={1920} />
      <Composition id="Poll" component={Poll} durationInFrames={poll.frames} fps={30} width={1080} height={1920} />
    </>
  );
};
