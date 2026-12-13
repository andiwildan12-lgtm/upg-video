import React from "react";
import { Composition } from "remotion";
import { Uji } from "./Uji";
import { DURASI, VideoCrown } from "./Video";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Crown" component={VideoCrown} durationInFrames={Math.round(DURASI * 30)} fps={30} width={1080} height={1920} />
    <Composition id="Uji" component={Uji as any} durationInFrames={1} fps={30} width={1080} height={1080}
      defaultProps={{ pos: [50, 36, -10], lihat: [24.4, 4, -25], fov: 28 }} />
  </>
);
