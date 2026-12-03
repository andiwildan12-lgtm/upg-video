import React from "react";
import { Composition } from "remotion";
import { Psa, totalDetik } from "./Psa";

export const RemotionRoot: React.FC = () => (
  <Composition id="Psa" component={Psa} durationInFrames={Math.round(totalDetik * 30)} fps={30} width={1080} height={1920} />
);
