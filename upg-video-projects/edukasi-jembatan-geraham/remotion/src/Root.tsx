import React from "react";
import { Composition } from "remotion";
import { Uji } from "./Uji";
import { DURASI, VideoJembatan } from "./Video";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Jembatan" component={VideoJembatan} durationInFrames={DURASI * 30} fps={30} width={1080} height={1920} />
    <Composition id="Uji" component={Uji as any} durationInFrames={1} fps={30} width={1080} height={1080}
      defaultProps={{ pos: [44, 40, -8], lihat: [24, 1, -24], fov: 30 }} />
  </>
);
