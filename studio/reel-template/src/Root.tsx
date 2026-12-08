import { Composition } from "remotion";
import { Reel } from "./Reel";
import data from "./data.json";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Reel1"
      component={Reel}
      durationInFrames={data.frames}
      fps={30}
      width={1080}
      height={1920}
    />
  );
};
