// Pratinjau model geraham utuh (tanpa rahang), untuk membandingkan bentuk dengan referensi. Bukan bagian video.
import React, { useEffect } from "react";
import { AbsoluteFill, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import { Geraham } from "./Geraham";
import { theme } from "./theme";

const Kam: React.FC<{ tinggi: boolean }> = ({ tinggi }) => { const { camera } = useThree(); useEffect(() => { camera.position.set(0.6, tinggi ? 1.4 : 1.6, tinggi ? 12.5 : 7.2); camera.lookAt(0, tinggi ? -0.85 : -0.35, 0); }, [camera, tinggi]); return null; };
export const UjiGeraham: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
  <AbsoluteFill style={{ background: height > 1500 ? "radial-gradient(circle at 50% 36%, #8A5E44, #3A261C 70%)" : `radial-gradient(circle at 50% 40%, #FFFDF7, ${theme.colors.bgAlt})` }}>
    <ThreeCanvas width={width} height={height} camera={{ fov: 30, position: [0.6, 1.6, 7.2] }}>
      <Kam tinggi={height > 1500} />
      <hemisphereLight args={["#ffffff", "#F3D9C4", 0.9]} />
      <directionalLight position={[2.5, 4, 3.5]} intensity={1.2} />
      <directionalLight position={[-3, 1, -2]} intensity={0.6} color="#FFE2C8" />
      <Geraham tembus={0} lubang={0} radang={0} akses={0} bersih={0} obat={0} bilas={0} isi={0} sementara={0} akhir={0} putar={-0.5} tanpaRahang />
    </ThreeCanvas>
  </AbsoluteFill>
  );
};
