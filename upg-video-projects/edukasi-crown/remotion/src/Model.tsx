// Pemuat aset 3D (scripts/bangun-model.mjs) + rahang bawah dengan geraham pertama kanan sebagai gigi fokus crown.
import React, { useEffect, useState } from "react";
import * as THREE from "three";
import { continueRender, delayRender, staticFile } from "remotion";

export type Layout = {
  gigi: { nama: string; sisi: number; x: number; z: number; sudut: number }[];
  fokus: { x: number; z: number; sudut: number };
};
const NAMA = ["gigi-seri1", "gigi-seri2", "gigi-taring", "gigi-pm1", "gigi-pm2", "gigi-m1", "gigi-m2",
  "gigi-m1-rusak", "tambalan", "stump-m1", "crown-m1", "gusi", "lidah"];
export type Aset = { geo: Record<string, THREE.BufferGeometry>; layout: Layout };

// gradasi email: leher kekuningan, ujung tonjol putih; garis retak di dinding pipi gigi rusak dibuat gelap
const warnai = (n: string, g: THREE.BufferGeometry) => {
  const pos = g.getAttribute("position"), w = new Float32Array(pos.count * 3);
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
    const t = Math.min(1, Math.max(0, y / 7.5)), k = t * t * (3 - 2 * t);
    let c = [0.93 + 0.07 * k, 0.85 + 0.135 * k, 0.7 + 0.26 * k];
    if (n === "stump-m1") c = [0.92, 0.84, 0.68]; // dentin terbuka sedikit lebih kuning
    if (n === "gigi-m1-rusak" && z > 2.6 && y > 2.2) {
      const cx = 0.9 + 0.55 * Math.sin(y * 0.95), dd = Math.abs(x - cx);
      if (dd < 0.45) { const m = 1 - dd / 0.45; c = c.map((v, j) => v * (1 - 0.6 * m) + [0.42, 0.3, 0.22][j] * 0.6 * m); }
    }
    w[i * 3] = c[0]; w[i * 3 + 1] = c[1]; w[i * 3 + 2] = c[2];
  }
  g.setAttribute("color", new THREE.BufferAttribute(w, 3));
};

let janji: Promise<Aset> | null = null;
const muat = () => {
  if (!janji) {
    janji = (async () => {
      const layout = (await (await fetch(staticFile("model/layout.json"))).json()) as Layout;
      const geo: Record<string, THREE.BufferGeometry> = {};
      await Promise.all(NAMA.map(async (n) => {
        const b = await (await fetch(staticFile(`model/${n}.bin`))).arrayBuffer();
        const jumlah = new Uint32Array(b, 0, 1)[0];
        const g = new THREE.BufferGeometry();
        g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(b, 4, jumlah * 3), 3));
        g.setAttribute("normal", new THREE.BufferAttribute(new Float32Array(b, 4 + jumlah * 12, jumlah * 3), 3));
        if (n.startsWith("gigi-") || n.startsWith("stump-") || n.startsWith("crown-")) warnai(n, g);
        geo[n] = g;
      }));
      return { geo, layout };
    })();
  }
  return janji;
};
export const useAset = () => {
  const [aset, setAset] = useState<Aset | null>(null);
  const [h] = useState(() => delayRender("memuat model 3D"));
  useEffect(() => { muat().then((a) => { setAset(a); continueRender(h); }); }, [h]);
  return aset;
};

export const Email: React.FC<{ opacity?: number; sorot?: number; warna?: string; kasar?: number }> = ({ opacity = 1, sorot = 0, warna = "#FCF7EE", kasar = 0.34 }) => (
  <meshPhysicalMaterial vertexColors color={warna} roughness={kasar} clearcoat={0.85} clearcoatRoughness={0.22} sheen={0.5} sheenColor="#FFF6E6"
    emissive="#FA7209" emissiveIntensity={0.22 * sorot} transparent={opacity < 0.99} opacity={opacity} depthWrite={opacity > 0.5} />
);
const BahanGusi = () => <meshPhysicalMaterial color="#D97880" roughness={0.42} clearcoat={0.55} clearcoatRoughness={0.3} sheen={0.4} sheenColor="#F2A6AE" />;
const BahanLidah = () => <meshPhysicalMaterial color="#B8505C" roughness={0.6} clearcoat={0.3} clearcoatRoughness={0.5} />;
const Amalgam: React.FC<{ opacity: number }> = ({ opacity }) => (
  <meshPhysicalMaterial color="#8E949B" metalness={0.55} roughness={0.38} clearcoat={0.4} transparent={opacity < 0.99} opacity={opacity} depthWrite={opacity > 0.5} />
);

export type Keadaan = {
  kikis?: number; // 0 = gigi rusak, 1 = sudah dikikis (stump)
  crown?: { angkat: number; miring: number; putar?: number; opacity: number; hantu?: boolean }; // posisi crown di atas gigi fokus (mm)
  sorot?: number;
};

export const Rahang: React.FC<{ aset: Aset } & Keadaan> = ({ aset, kikis = 0, crown, sorot = 0 }) => {
  const { geo, layout } = aset;
  const F = layout.fokus;
  return (
    <group>
      <mesh geometry={geo["gusi"]}><BahanGusi /></mesh>
      <mesh geometry={geo["lidah"]}><BahanLidah /></mesh>
      {layout.gigi.map((g, i) => {
        if (g.sisi === 1 && g.nama === "m1") return null;
        return <group key={i} position={[g.x, 0, g.z]} rotation={[0, g.sudut, 0]}><mesh geometry={geo["gigi-" + g.nama]}><Email /></mesh></group>;
      })}
      <group position={[F.x, 0, F.z]} rotation={[0, F.sudut, 0]}>
        {kikis < 1 && (
          <>
            <mesh geometry={geo["gigi-m1-rusak"]} renderOrder={2}><Email opacity={1 - kikis} sorot={sorot} /></mesh>
            {!(crown && crown.angkat < 0.4 && crown.opacity > 0.9) && <mesh geometry={geo["tambalan"]} renderOrder={3}><Amalgam opacity={1 - kikis} /></mesh>}
          </>
        )}
        {kikis > 0 && <mesh geometry={geo["stump-m1"]} renderOrder={1}><Email warna="#F4E6CC" sorot={sorot} kasar={0.5} /></mesh>}
        {crown && crown.opacity > 0.01 && (
          <group position={[0, crown.angkat, 0]} rotation={[crown.miring, crown.putar ?? 0, 0]}>
            <mesh geometry={geo["crown-m1"]} renderOrder={4}>
              <meshPhysicalMaterial vertexColors color="#FCF7EE" roughness={0.3} clearcoat={0.9} clearcoatRoughness={0.18} sheen={0.5} sheenColor="#FFF6E6"
                transparent={crown.opacity < 0.99} opacity={crown.opacity} depthWrite={crown.opacity > 0.5} side={THREE.DoubleSide} />
            </mesh>
          </group>
        )}
      </group>
    </group>
  );
};

export const Lampu: React.FC = () => (
  <>
    <hemisphereLight args={["#FFF4EA", "#6A2A30", 0.8]} />
    <directionalLight position={[40, 90, 60]} intensity={1.3} />
    <directionalLight position={[-50, 40, 30]} intensity={0.45} color="#FFE3D0" />
    <pointLight position={[45, 60, 10]} intensity={0.3} distance={0} decay={0} />
  </>
);
