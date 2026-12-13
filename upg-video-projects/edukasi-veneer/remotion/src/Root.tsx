import React from "react";
import { Composition } from "remotion";
import { Uji } from "./Uji";
import { DURASI, VideoVeneer } from "./Video";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Veneer" component={VideoVeneer} durationInFrames={Math.round(DURASI * 30)} fps={30} width={1080} height={1920} />
    <Composition id="Uji" component={Uji as any} durationInFrames={1} fps={30} width={1080} height={1080}
      defaultProps={{ pos: [0, -8, 80], lihat: [0, -5, -4], fov: 30 }} />
  </>
);
