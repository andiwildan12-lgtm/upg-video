// Pemuat aset 3D (dibangun oleh scripts/bangun-model.mjs) + komponen rahang bawah.
import React, { useEffect, useMemo, useState } from "react";
import * as THREE from "three";
import { continueRender, delayRender, staticFile } from "remotion";

type Layout = {
  gigi: { nama: string; sisi: number; x: number; z: number; sudut: number }[];
  hilang: { x: number; z: number; sudut: number };
  penyangga: { nama: string; x: number; z: number; sudut: number }[];
  ridge: number;
};
const NAMA = ["gigi-seri1", "gigi-seri2", "gigi-taring", "gigi-pm1", "gigi-pm2", "gigi-m1", "gigi-m2", "stump-pm2", "stump-m2", "jembatan", "gusi", "lidah"];
export type Aset = { geo: Record<string, THREE.BufferGeometry>; layout: Layout };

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
        // gradasi warna email: leher sedikit kekuningan (dentin terlihat), ujung tonjol lebih putih bening
        if (n.startsWith("gigi-") || n.startsWith("stump-") || n === "jembatan") {
          const pos = g.getAttribute("position"), warna = new Float32Array(pos.count * 3);
          for (let i = 0; i < pos.count; i++) {
            const t = Math.min(1, Math.max(0, pos.getY(i) / 7.5)), k = t * t * (3 - 2 * t);
            warna[i * 3] = 0.93 + 0.07 * k; warna[i * 3 + 1] = 0.85 + 0.135 * k; warna[i * 3 + 2] = 0.7 + 0.26 * k;
          }
          g.setAttribute("color", new THREE.BufferAttribute(warna, 3));
        }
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

// bahan: email gigi putih gading dengan kilap lembut, gusi basah, lidah
export const Email: React.FC<{ opacity?: number; sorot?: number; warna?: string }> = ({ opacity = 1, sorot = 0, warna = "#FCF7EE" }) => (
  <meshPhysicalMaterial vertexColors color={warna} roughness={0.34} clearcoat={0.85} clearcoatRoughness={0.22} sheen={0.5} sheenColor="#FFF6E6"
    emissive="#FA7209" emissiveIntensity={0.22 * sorot} transparent={opacity < 1} opacity={opacity} depthWrite={opacity > 0.5} />
);
const BahanGusi = () => <meshPhysicalMaterial color="#D97880" roughness={0.42} clearcoat={0.55} clearcoatRoughness={0.3} sheen={0.4} sheenColor="#F2A6AE" />;
const BahanPipi = () => <meshPhysicalMaterial color="#C9646E" roughness={0.45} clearcoat={0.5} clearcoatRoughness={0.3} />;
const BahanLidah = () => <meshPhysicalMaterial color="#B8505C" roughness={0.6} clearcoat={0.3} clearcoatRoughness={0.5} />;

export type KeadaanRahang = {
  bentuk: number; // 0 = penyangga masih gigi asli, 1 = sudah dibentuk (stump)
  sorotDepan: number; sorotBelakang: number; // sorot oranye lembut pada penyangga
  tanpaGigiAsliPenyangga?: boolean;
};

export const Rahang: React.FC<{ aset: Aset } & KeadaanRahang> = ({ aset, bentuk, sorotDepan, sorotBelakang }) => {
  const { geo, layout } = aset;
  const [pDepan, pBelakang] = layout.penyangga;
  return (
    <group>
      <mesh geometry={geo["gusi"]}><BahanGusi /></mesh>
      <mesh geometry={geo["lidah"]}><BahanLidah /></mesh>
      {layout.gigi.map((g, i) => {
        if (g.sisi === 1 && g.nama === "m1") return null; // geraham pertama kanan hilang
        const penyangga = g.sisi === 1 && (g.nama === "pm2" || g.nama === "m2");
        const sorot = g.sisi === 1 && g.nama === "pm2" ? sorotDepan : g.sisi === 1 && g.nama === "m2" ? sorotBelakang : 0;
        return (
          <group key={i} position={[g.x, 0, g.z]} rotation={[0, g.sudut, 0]}>
            {(!penyangga || bentuk < 1) && <mesh geometry={geo["gigi-" + g.nama]} renderOrder={penyangga ? 2 : 0}><Email opacity={penyangga ? 1 - bentuk : 1} sorot={sorot} /></mesh>}
            {penyangga && bentuk > 0 && <mesh geometry={geo["stump-" + g.nama]} renderOrder={1}><Email sorot={sorot} warna="#EADBBF" /></mesh>}
          </group>
        );
      })}
      {/* referensi titik untuk kamera/penunjuk */}
      <group userData={{ depan: pDepan, belakang: pBelakang }} />
    </group>
  );
};

export const Jembatan: React.FC<{ aset: Aset; angkat: number; miring: number; opacity?: number }> = ({ aset, angkat, miring, opacity = 1 }) => {
  const { geo, layout } = aset;
  const pusat = useMemo(() => new THREE.Vector3(layout.hilang.x, 3.5, layout.hilang.z), [layout]);
  // miring: putar di sumbu tangen lengkung (lokal x gigi hilang) supaya sisi bawah terlihat ke kamera
  const sumbu = useMemo(() => new THREE.Vector3(Math.cos(layout.hilang.sudut), 0, -Math.sin(layout.hilang.sudut)), [layout]);
  const q = new THREE.Quaternion().setFromAxisAngle(sumbu, miring);
  return (
    <group position={[pusat.x, pusat.y + angkat, pusat.z]} quaternion={q}>
      <mesh geometry={geo["jembatan"]} position={[-pusat.x, -pusat.y, -pusat.z]}><Email opacity={opacity} /></mesh>
    </group>
  );
};
