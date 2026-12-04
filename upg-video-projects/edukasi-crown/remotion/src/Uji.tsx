// Komposisi uji: melihat model dari kamera tertentu (bukan bagian video)
import React, { useEffect } from "react";
import { AbsoluteFill } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { Keadaan, Lampu, Rahang, useAset } from "./Model";

export const Kamera: React.FC<{ pos: number[]; lihat: number[]; fov?: number; aspek?: number }> = ({ pos, lihat, fov = 30, aspek }) => {
  const { camera, gl } = useThree();
  useEffect(() => { gl.toneMapping = THREE.NoToneMapping; }, [gl]);
  const c = camera as THREE.PerspectiveCamera;
  c.fov = fov; c.near = 1; c.far = 600; if (aspek) c.aspect = aspek; c.updateProjectionMatrix();
  c.position.set(pos[0], pos[1], pos[2]); c.lookAt(lihat[0], lihat[1], lihat[2]);
  return null;
};
export const LATAR_MULUT = "radial-gradient(circle at 50% 42%, #5E2329, #240A0E 78%)";
export const Uji: React.FC<{ pos: number[]; lihat: number[]; fov: number } & Keadaan> = ({ pos, lihat, fov, ...k }) => {
  const aset = useAset();
  return (
    <AbsoluteFill style={{ background: LATAR_MULUT }}>
      {aset && (
        <ThreeCanvas width={1080} height={1080} camera={{ fov, position: pos as [number, number, number] }} gl={{ preserveDrawingBuffer: true, antialias: true }}>
          <Kamera pos={pos} lihat={lihat} fov={fov} />
          <Lampu />
          <Rahang aset={aset} {...k} />
        </ThreeCanvas>
      )}
    </AbsoluteFill>
  );
};
