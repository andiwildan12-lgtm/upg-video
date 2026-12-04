// Alat sederhana untuk adegan: instrumen pembentuk komposit, cakram poles, ujung pemindai (scanner) dengan garis cahaya.
// Semua dalam mm, diarahkan dengan titik ujung + arah gagang.
import React, { useMemo } from "react";
import * as THREE from "three";

const Logam = () => <meshPhysicalMaterial color="#C9CFD5" metalness={0.25} roughness={0.3} clearcoat={0.6} />;

// group yang sumbu +Y-nya menghadap arah gagang (dari ujung ke tangan)
const Arah: React.FC<{ ujung: number[]; arah: number[]; putar?: number; children: React.ReactNode }> = ({ ujung, arah, putar = 0, children }) => {
  const q = useMemo(() => {
    const v = new THREE.Vector3(arah[0], arah[1], arah[2]).normalize();
    const q1 = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), v);
    return q1.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), putar));
  }, [arah[0], arah[1], arah[2], putar]);
  return <group position={ujung as [number, number, number]} quaternion={q}>{children}</group>;
};

// instrumen pembentuk (plastic filling instrument): bilah pipih kecil, leher tipis bengkok, gagang bergerigi
export const Instrumen: React.FC<{ ujung: number[]; arah: number[]; putar?: number; opacity?: number }> = ({ ujung, arah, putar, opacity = 1 }) => (
  <Arah ujung={ujung} arah={arah} putar={putar}>
    <group visible={opacity > 0.02}>
      <mesh position={[0, 1.6, 0]} scale={[1.6, 3.2, 0.35]}><sphereGeometry args={[1, 24, 16]} /><Logam /></mesh>
      <mesh position={[0, 7, 0]}><cylinderGeometry args={[0.45, 0.55, 8, 16]} /><Logam /></mesh>
      <mesh position={[0, 14, 0]}><cylinderGeometry args={[0.55, 1.5, 6, 20]} /><Logam /></mesh>
      <mesh position={[0, 40, 0]}><cylinderGeometry args={[1.7, 1.7, 46, 24]} /><meshPhysicalMaterial color="#B7BEC5" metalness={0.25} roughness={0.5} /></mesh>
    </group>
  </Arah>
);

// cakram poles tipis pada mandrel, berputar
export const CakramPoles: React.FC<{ pusat: number[]; arah: number[]; sudut: number }> = ({ pusat, arah, sudut }) => (
  <Arah ujung={pusat} arah={arah}>
    <group rotation={[0, sudut, 0]}>
      <mesh rotation={[0, 0, 0]}><cylinderGeometry args={[4.6, 4.6, 0.35, 48]} /><meshPhysicalMaterial color="#E9DCC4" roughness={0.75} /></mesh>
      <mesh position={[0, 0.2, 0]}><cylinderGeometry args={[1.1, 1.1, 0.4, 24]} /><Logam /></mesh>
      {/* tanda di cakram supaya putarannya terlihat */}
      <mesh position={[2.6, 0.19, 0]}><boxGeometry args={[2.4, 0.05, 0.5]} /><meshBasicMaterial color="#B9A684" /></mesh>
    </group>
    <mesh position={[0, 12, 0]}><cylinderGeometry args={[0.6, 0.6, 24, 16]} /><Logam /></mesh>
    <mesh position={[0, 34, 0]}><cylinderGeometry args={[3.2, 3.6, 22, 32]} /><meshPhysicalMaterial color="#DADDE1" metalness={0.2} roughness={0.35} /></mesh>
  </Arah>
);

// ujung pemindai intraoral: kepala putih membulat + jendela gelap; garis cahaya biru menyapu permukaan gigi
export const Pemindai: React.FC<{ ujung: number[]; arah: number[]; cahaya: number; sapu: number }> = ({ ujung, arah, cahaya, sapu }) => (
  <group>
    <Arah ujung={ujung} arah={arah}>
      <mesh position={[0, 9, 0]} scale={[7, 13, 5]}><sphereGeometry args={[1, 32, 24]} /><meshPhysicalMaterial color="#F3F4F5" roughness={0.35} clearcoat={0.6} /></mesh>
      <mesh position={[0, 30, 0]}><cylinderGeometry args={[5.5, 6.5, 30, 32]} /><meshPhysicalMaterial color="#F3F4F5" roughness={0.35} clearcoat={0.6} /></mesh>
      <mesh position={[0, 4, -4.6]} scale={[4.2, 5, 0.6]}><sphereGeometry args={[1, 24, 16]} /><meshPhysicalMaterial color="#1E2A33" roughness={0.15} clearcoat={1} /></mesh>
    </Arah>
    {/* garis cahaya: bidang tipis bercahaya di depan gigi, bergerak dari kiri ke kanan */}
    <mesh position={[-8.5 + sapu * 9, -5.5, 2.9]} rotation={[0, -0.3, 0]}>
      <planeGeometry args={[0.7, 14]} />
      <meshBasicMaterial color="#6EC6FF" transparent opacity={0.75 * cahaya} blending={THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} />
    </mesh>
  </group>
);
