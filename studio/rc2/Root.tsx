import { Composition } from "remotion";
import { Ivr2 } from "./Ivr2";
import clinic from "./clinic.json";
import motors from "./motors.json";
import trial from "./trial.json";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {[["IvrClinic", clinic], ["IvrMotors", motors], ["IvrTrial", trial]].map(([id, d]) => (
        // eslint-disable-next-line @typescript-eslint/no-explicit-any
        <Composition key={id as string} id={id as string} component={Ivr2 as any} durationInFrames={(d as any).frames} fps={30} width={1080} height={1920} defaultProps={{data: d}} />
      ))}
    </>
  );
};
