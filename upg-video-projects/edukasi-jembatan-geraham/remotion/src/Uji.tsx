// Komposisi uji: melihat model dari kamera tertentu (bukan bagian video)
import React, { useEffect } from "react";
import { AbsoluteFill } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { Jembatan, Rahang, useAset } from "./Model";

export const Kamera: React.FC<{ pos: number[]; lihat: number[]; fov?: number }> = ({ pos, lihat, fov = 30 }) => {
  const { camera, gl } = useThree();
  useEffect(() => { gl.toneMapping = THREE.NoToneMapping; }, [gl]);
  const c = camera as THREE.PerspectiveCamera;
  c.fov = fov; c.near = 1; c.far = 600; c.updateProjectionMatrix();
  c.position.set(pos[0], pos[1], pos[2]); c.lookAt(lihat[0], lihat[1], lihat[2]);
  return null;
};
export const Lampu: React.FC = () => (
  <>
    <hemisphereLight args={["#FFF4EA", "#6A2A30", 0.75]} />
    <directionalLight position={[40, 90, 60]} intensity={1.35} />
    <directionalLight position={[-50, 40, 30]} intensity={0.45} color="#FFE3D0" />
    <pointLight position={[30, 40, 10]} intensity={0.35} distance={0} decay={0} />
  </>
);
export const Uji: React.FC<{ pos: number[]; lihat: number[]; fov: number; jembatan?: { angkat: number; miring: number }; bentuk?: number }> = ({ pos, lihat, fov, jembatan, bentuk = 0 }) => {
  const aset = useAset();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #6B2A31, #2A0D11 75%)" }}>
      {aset && (
        <ThreeCanvas width={1080} height={1080} camera={{ fov, position: pos as [number, number, number] }} gl={{ preserveDrawingBuffer: true }}>
          <Kamera pos={pos} lihat={lihat} fov={fov} />
          <Lampu />
          <Rahang aset={aset} bentuk={bentuk} sorotDepan={0} sorotBelakang={0} />
          {jembatan && <Jembatan aset={aset} {...jembatan} />}
        </ThreeCanvas>
      )}
    </AbsoluteFill>
  );
};
