// Pemuat aset 3D (dibangun scripts/bangun-model.mjs) + komponen adegan gigi depan atas.
import React, { useEffect, useState } from "react";
import * as THREE from "three";
import { continueRender, delayRender, staticFile } from "remotion";

export type Layout = {
  gigi: { nama: string; sisi: number; x: number; z: number; sudut: number }[];
  fokus: { x: number; z: number; sudut: number; h: number };
};
export type Aset = { geo: Record<string, THREE.BufferGeometry>; layout: Layout };

const NAMA_TAMBAHAN = ["komposit-jadi", "komposit-mentah", "veneer", "gigi-fokus-utuh", "gusi"];
const namaGigi = (g: { nama: string; sisi: number }) => `gigi-${g.nama}-${g.sisi > 0 ? "ka" : "ki"}`;

// gradasi warna email gigi atas: leher sedikit kekuningan, badan gading, sepertiga gigit lebih terang dan ujungnya agak bening kebiruan
const warnai = (g: THREE.BufferGeometry, dasar: [number, number, number][]) => {
  const pos = g.getAttribute("position"), w = new Float32Array(pos.count * 3);
  for (let i = 0; i < pos.count; i++) {
    const t = Math.min(1, Math.max(0, -pos.getY(i) / 10.6));
    const a = t < 0.5 ? dasar[0] : t < 0.8 ? dasar[1] : dasar[2];
    const b = t < 0.5 ? dasar[1] : t < 0.8 ? dasar[2] : dasar[3];
    const k0 = t < 0.5 ? t / 0.5 : t < 0.8 ? (t - 0.5) / 0.3 : Math.min(1, (t - 0.8) / 0.2);
    const k = k0 * k0 * (3 - 2 * k0);
    for (let c = 0; c < 3; c++) w[i * 3 + c] = a[c] + (b[c] - a[c]) * k;
  }
  g.setAttribute("color", new THREE.BufferAttribute(w, 3));
};
const EMAIL: [number, number, number][] = [[0.96, 0.87, 0.7], [1, 0.95, 0.85], [0.99, 0.97, 0.93], [0.76, 0.81, 0.87]];

let janji: Promise<Aset> | null = null;
const muat = () => {
  if (!janji) {
    janji = (async () => {
      const layout = (await (await fetch(staticFile("model/layout.json"))).json()) as Layout;
      const nama = [...layout.gigi.map(namaGigi), ...NAMA_TAMBAHAN];
      const geo: Record<string, THREE.BufferGeometry> = {};
      await Promise.all(nama.map(async (n) => {
        const b = await (await fetch(staticFile(`model/${n}.bin`))).arrayBuffer();
        const jumlah = new Uint32Array(b, 0, 1)[0];
        const g = new THREE.BufferGeometry();
        g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(b, 4, jumlah * 3), 3));
        g.setAttribute("normal", new THREE.BufferAttribute(new Float32Array(b, 4 + jumlah * 12, jumlah * 3), 3));
        if (n.startsWith("gigi-") || n.startsWith("komposit") || n === "veneer") warnai(g, EMAIL);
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

export const Email: React.FC<{ kasar?: number; opacity?: number; warna?: string; sorot?: number }> = ({ kasar = 0.3, opacity = 1, warna = "#FFFFFF", sorot = 0 }) => (
  <meshPhysicalMaterial vertexColors color={warna} roughness={kasar} clearcoat={0.9 * (1 - kasar)} clearcoatRoughness={0.18} sheen={0.4} sheenColor="#FFF6E6"
    emissive="#FA7209" emissiveIntensity={0.18 * sorot} transparent={opacity < 1} opacity={opacity} depthWrite={opacity > 0.5} />
);
const Gusi = () => <meshPhysicalMaterial color="#DE7C86" roughness={0.4} clearcoat={0.6} clearcoatRoughness={0.28} sheen={0.5} sheenColor="#F6B0B8" />;

export type Keadaan = {
  // gigi fokus: 0 = tepi tidak rata (kondisi awal)
  komposit?: { mentah: number; jadi: number; kilap: number }; // opacity mentah, opacity jadi, 0..1 kilap poles
  veneer?: { jarak: number; opacity: number; geser?: number; putar?: number }; // jarak (mm) di depan permukaan bibir
  sorot?: number;
  sembunyiTetangga?: boolean;
};

export const Gigi: React.FC<{ aset: Aset } & Keadaan> = ({ aset, komposit, veneer, sorot = 0 }) => {
  const { geo, layout } = aset;
  const F = layout.fokus;
  // arah keluar dari permukaan bibir gigi fokus (normal lengkung)
  const nx = Math.sin(F.sudut), nz = Math.cos(F.sudut);
  return (
    <group>
      <mesh geometry={geo["gusi"]}><Gusi /></mesh>
      {layout.gigi.map((g, i) => {
        const fokus = g.sisi === -1 && g.nama === "sentral";
        return <mesh key={i} geometry={geo[namaGigi(g)]}><Email sorot={fokus ? sorot : 0} /></mesh>;
      })}
      {komposit && komposit.mentah > 0.01 && (
        <mesh geometry={geo["komposit-mentah"]} renderOrder={2}><Email warna="#F4EAD2" kasar={0.75} opacity={komposit.mentah} /></mesh>
      )}
      {komposit && komposit.jadi > 0.01 && (
        <mesh geometry={geo["komposit-jadi"]} renderOrder={3}><Email kasar={0.62 - 0.4 * komposit.kilap} opacity={komposit.jadi} /></mesh>
      )}
      {veneer && veneer.opacity > 0.01 && (
        <group position={[F.x + nx * veneer.jarak + (veneer.geser ?? 0), 0, F.z + nz * veneer.jarak]} rotation={[0, veneer.putar ?? 0, 0]}>
          <mesh geometry={geo["veneer"]} renderOrder={4} position={[-F.x, 0, -F.z]}>
            <meshPhysicalMaterial vertexColors color="#FFFFFF" roughness={0.18} clearcoat={1} clearcoatRoughness={0.08} sheen={0.3} sheenColor="#FFFFFF"
              transparent={veneer.opacity < 0.99} opacity={veneer.opacity} depthWrite={veneer.opacity > 0.5} side={THREE.DoubleSide} />
          </mesh>
        </group>
      )}
    </group>
  );
};

export const Lampu: React.FC = () => (
  <>
    <hemisphereLight args={["#FFF4EA", "#5A2228", 0.8]} />
    <directionalLight position={[20, 40, 80]} intensity={1.5} />
    <directionalLight position={[-60, 10, 40]} intensity={0.5} color="#FFE6D6" />
    <directionalLight position={[0, -30, 30]} intensity={0.35} color="#FFD9C8" />
  </>
);
