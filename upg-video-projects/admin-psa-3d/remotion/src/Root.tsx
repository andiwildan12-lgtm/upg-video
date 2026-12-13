import React from "react";
import { Composition } from "remotion";
import { Psa, totalDetik } from "./Psa";
import { UjiGeraham } from "./UjiGeraham";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Psa" component={Psa} durationInFrames={Math.round(totalDetik * 30)} fps={30} width={1080} height={1920} />
    <Composition id="UjiGeraham" component={UjiGeraham} durationInFrames={1} fps={30} width={1080} height={1350} />
    <Composition id="SampulGeraham" component={UjiGeraham} durationInFrames={1} fps={30} width={1080} height={1920} />
  </>
);
