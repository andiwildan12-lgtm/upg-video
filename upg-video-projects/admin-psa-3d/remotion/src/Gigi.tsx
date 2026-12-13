// Gigi premolar 3D (lathe) di dalam potongan gusi/tulang. Semua keadaan dikendalikan lewat props (0..1).
import React, { useMemo } from "react";
import * as THREE from "three";
import { theme } from "./theme";

const V = (x: number, y: number) => new THREE.Vector2(x, y);
export const OUT = [V(0.001, -1.62), V(0.07, -1.58), V(0.16, -1.35), V(0.25, -0.9), V(0.31, -0.4), V(0.36, -0.05), V(0.44, 0.12), V(0.53, 0.38), V(0.57, 0.62), V(0.55, 0.8), V(0.47, 0.93), V(0.32, 1.0), V(0.15, 0.97), V(0.001, 1.0)];
export const PULP = [V(0.001, -1.52), V(0.025, -1.45), V(0.05, -1.0), V(0.08, -0.4), V(0.13, 0.12), V(0.19, 0.42), V(0.2, 0.58), V(0.13, 0.7), V(0.001, 0.72)];
const PULP_BAWAH = -1.52, PULP_ATAS = 0.72;

const mix = (a: string, b: string, t: number) => new THREE.Color(a).lerp(new THREE.Color(b), Math.min(1, Math.max(0, t)));

export type GigiProps = {
  tembus: number; // 0 = gigi utuh, 1 = tembus pandang
  lubang: number; // 0..1 ukuran lubang
  radang: number; // 0..1 saraf meradang
  bersih: number; // 0..1 saraf dibersihkan (dari atas ke bawah)
  obat: number; // 0..1 saluran diberi obat
  isi: number; // 0..1 saluran diisi (dari bawah ke atas)
  sementara: number; // 0..1 tambalan sementara muncul
  akhir: number; // 0..1 tambalan akhir muncul
  putar: number; // rotasi y (radian)
};

export const Gigi: React.FC<GigiProps & { posisi?: [number, number, number]; skala?: number }> = (p) => {
  const geoOut = useMemo(() => new THREE.LatheGeometry(OUT, 96), []);
  const geoPulp = useMemo(() => new THREE.LatheGeometry(PULP, 64), []);
  const geoGlow = useMemo(() => new THREE.LatheGeometry(PULP.map((v) => V(v.x * 1.9 + 0.02, v.y)), 48), []);
  // bidang potong: saraf tersisa di bawah batas "bersih"; isi naik dari ujung akar
  const batasBersih = PULP_ATAS - p.bersih * (PULP_ATAS - PULP_BAWAH + 0.05);
  const batasIsi = PULP_BAWAH - 0.05 + p.isi * (PULP_ATAS - PULP_BAWAH + 0.1);
  const potSaraf = useMemo(() => new THREE.Plane(new THREE.Vector3(0, -1, 0), 0), []);
  const potIsi = useMemo(() => new THREE.Plane(new THREE.Vector3(0, -1, 0), 0), []);
  potSaraf.constant = batasBersih;
  potIsi.constant = batasIsi;
  const warnaSaraf = mix(theme.colors.pulpSehat, theme.colors.pulpRadang, p.radang);
  const warnaRongga = mix(theme.colors.pulpKosong, theme.colors.obat, p.obat);
  const op = 1 - 0.6 * p.tembus;
  return (
    <group position={p.posisi ?? [0, 0, 0]} scale={p.skala ?? 1} rotation={[0, p.putar, 0]}>
      {/* email/dentin */}
      <mesh geometry={geoOut} renderOrder={2}>
        <meshStandardMaterial color={theme.colors.enamel} roughness={0.28} transparent opacity={op} depthWrite={p.tembus < 0.5} />
      </mesh>
      {/* rongga saluran (terlihat setelah saraf dibersihkan) */}
      {p.tembus > 0.05 && (
        <mesh geometry={geoPulp} renderOrder={1} scale={[0.98, 0.999, 0.98]}>
          <meshStandardMaterial color={warnaRongga} roughness={0.5} />
        </mesh>
      )}
      {/* saraf (terpotong dari atas saat dibersihkan) */}
      {p.tembus > 0.05 && p.bersih < 1 && (
        <mesh geometry={geoPulp} renderOrder={1} scale={[1.01, 1, 1.01]}>
          <meshStandardMaterial color={warnaSaraf} roughness={0.5} emissive={theme.colors.pulpRadang} emissiveIntensity={0.5 * p.radang} clippingPlanes={[potSaraf]} />
        </mesh>
      )}
      {p.radang > 0.05 && p.bersih < 0.2 && (
        <mesh geometry={geoGlow}>
          <meshBasicMaterial color="#FF3B30" transparent opacity={0.22 * p.radang} depthWrite={false} />
        </mesh>
      )}
      {/* bahan pengisi (naik dari ujung akar) */}
      {p.isi > 0 && (
        <mesh geometry={geoPulp} renderOrder={1} scale={[1.02, 1, 1.02]}>
          <meshStandardMaterial color={theme.colors.isi} roughness={0.4} clippingPlanes={[potIsi]} />
        </mesh>
      )}
      {/* lubang */}
      {p.lubang > 0 && (
        <mesh position={[0.14, 0.8, 0.24]} scale={[p.lubang, 0.7 * p.lubang, p.lubang]}>
          <sphereGeometry args={[0.2, 32, 32]} />
          <meshStandardMaterial color={theme.colors.karies} roughness={0.9} />
        </mesh>
      )}
      {/* tambalan sementara / akhir */}
      {p.sementara > 0 && (
        <mesh position={[0, 0.9 + 0.08 * p.sementara, 0]} scale={[p.sementara, p.sementara, p.sementara]}>
          <cylinderGeometry args={[0.3, 0.36, 0.14, 48]} />
          <meshStandardMaterial color="#D9D4E8" roughness={0.8} />
        </mesh>
      )}
      {p.akhir > 0 && (
        <mesh position={[0, 0.9 + 0.08 * p.akhir, 0]} scale={[p.akhir, p.akhir, p.akhir]}>
          <cylinderGeometry args={[0.31, 0.37, 0.15, 48]} />
          <meshStandardMaterial color="#FFF9EE" roughness={0.25} />
        </mesh>
      )}
      {/* gusi + tulang: blok potongan rahang, tembus pandang */}
      <mesh position={[0, -0.87, 0]} renderOrder={3}>
        <boxGeometry args={[2.3, 1.75, 1.3]} />
        <meshStandardMaterial color={theme.colors.gum} roughness={0.6} transparent opacity={0.42} depthWrite={false} />
      </mesh>
      <mesh position={[0, -0.02, 0]}>
        <cylinderGeometry args={[0.62, 0.66, 0.16, 64]} />
        <meshStandardMaterial color={theme.colors.gum} roughness={0.55} />
      </mesh>
    </group>
  );
};

// alat pembersih saluran (file): masuk dari atas
export const AlatFile: React.FC<{ masuk: number; goyang: number }> = ({ masuk, goyang }) => (
  <group position={[0, 2.4 - 1.05 * masuk, 0]} rotation={[0, 0, goyang]}>
    <mesh position={[0, -0.75, 0]}>
      <cylinderGeometry args={[0.012, 0.022, 1.5, 12]} />
      <meshStandardMaterial color={theme.colors.logam} metalness={0.9} roughness={0.15} />
    </mesh>
    <mesh position={[0, 0.18, 0]}>
      <cylinderGeometry args={[0.06, 0.06, 0.36, 24]} />
      <meshStandardMaterial color={theme.colors.primary} />
    </mesh>
  </group>
);

export const Jarum: React.FC<{ masuk: number }> = ({ masuk }) => (
  <group position={[0.95 + 0.6 * (1 - masuk), -0.15 + 0.45 * (1 - masuk), 0.35]} rotation={[0, 0, 0.75]}>
    <mesh position={[0, 0.5, 0]}>
      <cylinderGeometry args={[0.11, 0.11, 1.0, 32]} />
      <meshStandardMaterial color="#E8EEF3" transparent opacity={0.85} roughness={0.2} />
    </mesh>
    <mesh position={[0, 0.35, 0]}>
      <cylinderGeometry args={[0.085, 0.085, 0.6, 32]} />
      <meshStandardMaterial color="#BFE3F5" />
    </mesh>
    <mesh position={[0, -0.25, 0]}>
      <cylinderGeometry args={[0.008, 0.008, 0.5, 12]} />
      <meshStandardMaterial color="#9AA3AB" metalness={0.9} roughness={0.2} />
    </mesh>
  </group>
);

export const RubberDam: React.FC<{ muncul: number }> = ({ muncul }) => (
  <group position={[0, 0.05 + 0.6 * (1 - muncul), 0]} scale={[0.6 + 0.4 * muncul, 1, 0.6 + 0.4 * muncul]}>
    <mesh rotation={[-Math.PI / 2, 0, 0]}>
      <ringGeometry args={[0.6, 1.7, 64]} />
      <meshStandardMaterial color={theme.colors.dam} side={THREE.DoubleSide} roughness={0.7} transparent opacity={0.95 * muncul} />
    </mesh>
    <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0.07, 0]}>
      <torusGeometry args={[0.6, 0.035, 12, 64, Math.PI * 1.4]} />
      <meshStandardMaterial color={theme.colors.logam} metalness={0.9} roughness={0.2} />
    </mesh>
  </group>
);
