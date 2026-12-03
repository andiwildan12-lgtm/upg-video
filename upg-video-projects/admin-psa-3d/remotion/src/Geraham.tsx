// Gigi geraham bawah 3D (mahkota + 2 akar, kamar pulpa + 2 saluran), lengkung gigi satu mulut, dan alat PSA.
import React, { useMemo } from "react";
import * as THREE from "three";
import { theme } from "./theme";

const C = theme.colors;
const V = (x: number, y: number) => new THREE.Vector2(x, y);
const mix = (a: string, b: string, t: number) => new THREE.Color(a).lerp(new THREE.Color(b), Math.min(1, Math.max(0, t)));

// profil mahkota (r,y): leher di y=0, atas di y=0.95
const MAHKOTA = [V(0.001, -0.05), V(0.4, -0.05), V(0.46, 0.1), V(0.55, 0.35), V(0.6, 0.58), V(0.58, 0.74), V(0.5, 0.84), V(0.36, 0.86), V(0.2, 0.8), V(0.001, 0.78)];
// batang akar (leher ke percabangan akar), supaya akar menyatu alami
const BATANG = [V(0.001, 0.02), V(0.42, 0.02), V(0.38, -0.2), V(0.3, -0.38), V(0.001, -0.46)];
// 5 tonjol kunyah geraham bawah (3 pipi, 2 lidah)
const TONJOL: [number, number][] = [[-0.3, 0.22], [0, 0.26], [0.3, 0.22], [-0.17, -0.22], [0.2, -0.22]];

// rahang organik (tampak samping): tulang membulat + gusi dengan garis tepi bergelombang
const ekstrusi = (bentuk: THREE.Shape, tebal: number, bevel: number) => {
  const g = new THREE.ExtrudeGeometry(bentuk, { depth: tebal, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel * 0.8, bevelSegments: 10, curveSegments: 40 });
  g.translate(0, 0, -tebal / 2); g.computeVertexNormals(); return g;
};
const bentukTulang = () => {
  const s = new THREE.Shape();
  s.moveTo(-1.25, -0.12);
  s.bezierCurveTo(-1.42, -0.9, -1.36, -1.7, -0.9, -1.92);
  s.bezierCurveTo(-0.3, -2.06, 0.3, -2.06, 0.9, -1.92);
  s.bezierCurveTo(1.36, -1.7, 1.42, -0.9, 1.25, -0.12);
  s.bezierCurveTo(1.0, 0.0, 0.75, -0.2, 0.5, -0.22);
  s.bezierCurveTo(0.2, -0.25, -0.2, -0.25, -0.5, -0.22);
  s.bezierCurveTo(-0.75, -0.2, -1.0, 0.0, -1.25, -0.12);
  return s;
};
const bentukGusi = () => {
  const s = new THREE.Shape();
  s.moveTo(-1.3, -0.48);
  s.bezierCurveTo(-0.6, -0.58, 0.6, -0.58, 1.3, -0.48);
  s.bezierCurveTo(1.36, -0.25, 1.32, 0.0, 1.18, 0.04);
  s.bezierCurveTo(1.0, 0.07, 0.85, -0.08, 0.62, -0.13);
  s.bezierCurveTo(0.3, -0.18, -0.3, -0.18, -0.62, -0.13);
  s.bezierCurveTo(-0.85, -0.08, -1.0, 0.07, -1.18, 0.04);
  s.bezierCurveTo(-1.32, 0.0, -1.36, -0.25, -1.3, -0.48);
  return s;
};
// akar (r,y): leher y=0 ke ujung y=-1.7
const AKAR = [V(0.001, -1.7), V(0.05, -1.66), V(0.12, -1.4), V(0.2, -0.8), V(0.27, -0.25), V(0.3, 0.05), V(0.001, 0.05)];
const SALURAN = [V(0.001, -1.62), V(0.018, -1.55), V(0.035, -1.1), V(0.055, -0.5), V(0.075, 0.02), V(0.001, 0.05)];
export const UJUNG_AKAR = -1.62;
// posisi akar (mesial/distal), sedikit melebar
export const AKAR_POS: { x: number; rz: number }[] = [{ x: -0.3, rz: -0.12 }, { x: 0.3, rz: 0.12 }];

export type GerahamProps = {
  tembus: number; lubang: number; radang: number; akses: number;
  bersih: number; obat: number; bilas: number; isi: number; sementara: number; akhir: number; putar: number;
};

const Akar: React.FC<{ x: number; rz: number; children?: React.ReactNode }> = ({ x, rz, children }) => (
  <group position={[x, 0, 0]} rotation={[0, 0, rz]}>{children}</group>
);

export const Geraham: React.FC<GerahamProps & { posisi?: [number, number, number]; skala?: number; tanpaRahang?: boolean }> = (p) => {
  const gMahkota = useMemo(() => new THREE.LatheGeometry(MAHKOTA, 96), []);
  const gAkar = useMemo(() => new THREE.LatheGeometry(AKAR, 48), []);
  const gSal = useMemo(() => new THREE.LatheGeometry(SALURAN, 32), []);
  const gBatang = useMemo(() => new THREE.LatheGeometry(BATANG, 64), []);
  const gTulang = useMemo(() => ekstrusi(bentukTulang(), 0.8, 0.18), []);
  const gGusi = useMemo(() => ekstrusi(bentukGusi(), 0.85, 0.2), []);
  const batasBersih = 0.6 - p.bersih * 2.35; // atas ke bawah
  const batasIsi = UJUNG_AKAR - 0.05 + p.isi * 2.4; // bawah ke atas
  const potSaraf = useMemo(() => new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), []);
  const potIsi = useMemo(() => new THREE.Plane(new THREE.Vector3(0, -1, 0), 0), []);
  potSaraf.constant = -batasBersih; // simpan bagian y < batasBersih
  potSaraf.normal.set(0, -1, 0); potSaraf.constant = batasBersih;
  potIsi.constant = batasIsi;
  const warnaSaraf = mix(C.pulpSehat, C.pulpRadang, p.radang);
  const warnaRongga = mix(mix(C.pulpKosong, "#BFE6F7", p.bilas).getStyle(), C.obat, p.obat);
  const op = 1 - 0.62 * p.tembus;
  const email = <meshStandardMaterial color={C.enamel} roughness={0.3} transparent opacity={op} depthWrite={p.tembus < 0.5} />;
  const saluran = (bahan: React.ReactNode, s = 1) => (
    <>
      <mesh position={[0, 0.2, 0]} scale={[2.3 * s, 0.8 * s, 1.6 * s]} renderOrder={1}><sphereGeometry args={[0.2, 32, 24]} />{bahan}</mesh>
      {AKAR_POS.map((a, i) => <Akar key={i} {...a}><mesh geometry={gSal} renderOrder={1} scale={[s, 1, s]}>{bahan}</mesh></Akar>)}
    </>
  );
  return (
    <group position={p.posisi ?? [0, 0, 0]} scale={p.skala ?? 1} rotation={[0, p.putar, 0]}>
      <group scale={[1.3, 1, 1.12]}>
        <mesh geometry={gMahkota} renderOrder={2}>{email}</mesh>
        <mesh geometry={gBatang} renderOrder={2}>{email}</mesh>
        {TONJOL.map(([x, z], i) => (
          <mesh key={i} position={[x, 0.79, z]} scale={[1, 0.6, 1]} renderOrder={2}><sphereGeometry args={[0.2, 32, 20]} />{email}</mesh>
        ))}
      </group>
      {AKAR_POS.map((a, i) => <Akar key={i} {...a}><mesh geometry={gAkar} renderOrder={2}>{email}</mesh></Akar>)}
      {p.tembus > 0.05 && saluran(<meshStandardMaterial color={warnaRongga} roughness={0.5} />, 0.97)}
      {p.tembus > 0.05 && p.bersih < 1 && saluran(<meshStandardMaterial color={warnaSaraf} roughness={0.5} emissive={C.pulpRadang} emissiveIntensity={0.5 * p.radang} clippingPlanes={[potSaraf]} />, 1.02)}
      {p.isi > 0 && saluran(<meshStandardMaterial color={C.isi} roughness={0.4} clippingPlanes={[potIsi]} />, 1.04)}
      {p.lubang > 0 && p.akses < 1 && (
        <mesh position={[0.18, 0.86, 0.22]} scale={[p.lubang * (1 - p.akses), 0.6 * p.lubang * (1 - p.akses), p.lubang * (1 - p.akses)]}><sphereGeometry args={[0.22, 32, 32]} /><meshStandardMaterial color={C.karies} roughness={0.9} /></mesh>
      )}
      {p.akses > 0 && p.sementara === 0 && p.akhir === 0 && (
        <mesh position={[0, 0.83, 0]} scale={[1.15 * p.akses, 0.25 * p.akses, 0.9 * p.akses]}><sphereGeometry args={[0.3, 40, 20]} /><meshStandardMaterial color="#5A3A2A" roughness={0.9} /></mesh>
      )}
      {/* tambalan: kubah lembut yang mengikuti permukaan kunyah (bukan cakram datar) */}
      {p.sementara > 0 && <mesh position={[0, 0.78, 0]} scale={[1.2 * p.sementara, 0.34 * p.sementara, 1.0 * p.sementara]}><sphereGeometry args={[0.42, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2]} /><meshStandardMaterial color="#D9D4E8" roughness={0.8} /></mesh>}
      {p.akhir > 0 && <mesh position={[0, 0.78, 0]} scale={[1.22 * p.akhir, 0.36 * p.akhir, 1.02 * p.akhir]}><sphereGeometry args={[0.42, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2]} /><meshStandardMaterial color="#FFF3DC" roughness={0.22} /></mesh>}
      {!p.tanpaRahang && (
        <>
          {/* tulang rahang: membulat, krem kemerahan, tembus pandang */}
          <mesh geometry={gTulang} renderOrder={3}><meshStandardMaterial color="#EBC2B2" roughness={0.7} transparent opacity={0.26} depthWrite={false} /></mesh>
          {/* gusi: pita merah muda di atas tulang, tepi bergelombang naik di sela gigi */}
          <mesh geometry={gGusi} renderOrder={4}><meshStandardMaterial color={C.gum} roughness={0.5} transparent opacity={0.42} depthWrite={false} /></mesh>
          {/* tepi gusi yang memeluk leher gigi */}
          <mesh position={[0, -0.06, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[1.3, 1.12, 1]}><torusGeometry args={[0.44, 0.05, 20, 72]} /><meshStandardMaterial color={C.gum} roughness={0.5} transparent opacity={0.55} depthWrite={false} /></mesh>
        </>
      )}
    </group>
  );
};

// ---------- satu mulut: lengkung gigi bawah ----------
type GigiLengkung = { x: number; z: number; ry: number; jenis: "seri" | "taring" | "premolar" | "geraham" };
export const LENGKUNG: GigiLengkung[] = (() => {
  const jenis: GigiLengkung["jenis"][] = ["seri", "seri", "taring", "premolar", "premolar", "geraham", "geraham"];
  const out: GigiLengkung[] = [];
  for (const sisi of [-1, 1]) {
    jenis.forEach((j, i) => {
      const a = (i + 0.5) * 0.24;
      const x = sisi * 2.1 * Math.sin(a), z = 1.6 - 2.3 * (1 - Math.cos(a)) * 1.25 - i * 0.12;
      out.push({ x, z, ry: -sisi * a, jenis: j });
    });
  }
  return out;
})();
export const TARGET = LENGKUNG.find((g, i) => i === 7 + 5)!; // geraham pertama sisi kanan

export const Mulut: React.FC<{ redup: number; sorot: number }> = ({ redup, sorot }) => {
  const gGusi = useMemo(() => {
    const kurva = new THREE.CatmullRomCurve3(LENGKUNG.slice(0, 7).reverse().map((g) => new THREE.Vector3(g.x, -0.12, g.z)).concat(LENGKUNG.slice(7).map((g) => new THREE.Vector3(g.x, -0.12, g.z))));
    return new THREE.TubeGeometry(kurva, 120, 0.42, 24, false);
  }, []);
  const gMahkota = useMemo(() => new THREE.LatheGeometry(MAHKOTA, 48), []);
  return (
    <group>
      <mesh geometry={gGusi}><meshStandardMaterial color={C.gum} roughness={0.55} transparent opacity={1 - redup} /></mesh>
      {LENGKUNG.map((g, i) => {
        const s = { seri: [0.42, 0.85, 0.22], taring: [0.45, 0.95, 0.4], premolar: [0.5, 0.82, 0.52], geraham: [0.6, 0.78, 0.6] }[g.jenis] as [number, number, number];
        const target = g === TARGET;
        const bahan = <meshStandardMaterial color={target ? mix(C.enamel, "#FFE3CC", sorot).getStyle() : C.enamel} roughness={0.3} transparent opacity={target ? 1 : 1 - redup} emissive={target ? C.primary : "#000000"} emissiveIntensity={target ? 0.05 * sorot : 0} />;
        return (
          <group key={i} position={[g.x, 0, g.z]} rotation={[0, g.ry, 0]} scale={s}>
            <MahkotaJenis jenis={g.jenis} geo={gMahkota} bahan={bahan} />
          </group>
        );
      })}
    </group>
  );
};

// mahkota sesuai jenis gigi, supaya geraham di lengkung terlihat seperti geraham (bukan silinder)
const MahkotaJenis: React.FC<{ jenis: GigiLengkung["jenis"]; geo: THREE.BufferGeometry; bahan: React.ReactNode }> = ({ jenis, geo, bahan }) => {
  if (jenis === "geraham") return (
    <group scale={[1.3, 1, 1.12]}>
      <mesh geometry={geo}>{bahan}</mesh>
      {TONJOL.map(([x, z], i) => <mesh key={i} position={[x, 0.79, z]} scale={[1, 0.6, 1]}><sphereGeometry args={[0.2, 24, 16]} />{bahan}</mesh>)}
    </group>
  );
  if (jenis === "premolar") return (
    <group>
      <mesh geometry={geo}>{bahan}</mesh>
      <mesh position={[0, 0.8, 0.16]} scale={[1.1, 0.75, 0.9]}><sphereGeometry args={[0.26, 24, 16]} />{bahan}</mesh>
      <mesh position={[0, 0.78, -0.2]} scale={[1, 0.6, 0.8]}><sphereGeometry args={[0.2, 24, 16]} />{bahan}</mesh>
    </group>
  );
  if (jenis === "taring") return (
    <group>
      <mesh geometry={geo}>{bahan}</mesh>
      <mesh position={[0, 0.98, 0]} scale={[1, 1, 0.9]}><coneGeometry args={[0.42, 0.42, 32]} />{bahan}</mesh>
    </group>
  );
  return <mesh geometry={geo}>{bahan}</mesh>;
};

// ---------- alat ----------
const logam = <meshStandardMaterial color={C.logam} metalness={0.9} roughness={0.18} />;

// jarum suntik bius
export const Jarum: React.FC<{ masuk: number }> = ({ masuk }) => (
  <group position={[1.15 + 0.6 * (1 - masuk), -0.1 + 0.45 * (1 - masuk), 0.45]} rotation={[0, 0, 0.75]}>
    <mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.11, 0.11, 1.0, 32]} /><meshStandardMaterial color="#E8EEF3" transparent opacity={0.85} roughness={0.2} /></mesh>
    <mesh position={[0, 0.35, 0]}><cylinderGeometry args={[0.085, 0.085, 0.6, 32]} /><meshStandardMaterial color="#BFE3F5" /></mesh>
    <mesh position={[0, -0.25, 0]}><cylinderGeometry args={[0.008, 0.008, 0.5, 12]} />{logam}</mesh>
  </group>
);

// handpiece (dipakai untuk bur akses dan endomotor): kepala di atas titik kerja, badan miring ke kanan atas
export const Handpiece: React.FC<{ at: [number, number, number]; putaran: number; panjangAlat: number; warnaAlat?: string; endo?: boolean; miring?: number }> = ({ at, putaran, panjangAlat, endo, miring = 0 }) => {
  const gUlir = useMemo(() => {
    const c = document.createElement("canvas"); c.width = 16; c.height = 128; const x = c.getContext("2d")!;
    for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? "#8A949E" : "#E3E8EC"; x.fillRect(0, i * 8, 16, 8); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 3); return t;
  }, []);
  gUlir.offset.y = putaran;
  return (
    <group position={at} rotation={[0, 0, miring]}>
      {/* alat kerja (file berulir / bur) */}
      <mesh position={[0, -panjangAlat / 2, 0]}><cylinderGeometry args={[0.012, endo ? 0.026 : 0.04, panjangAlat, 12]} /><meshStandardMaterial map={gUlir} metalness={0.8} roughness={0.25} /></mesh>
      {/* kepala + leher + badan */}
      <mesh position={[0, 0.14, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.13, 0.13, 0.22, 32]} /><meshStandardMaterial color="#F2F4F6" metalness={0.3} roughness={0.3} /></mesh>
      <group position={[0.12, 0.14, 0]} rotation={[0, 0, -1.1]}>
        <mesh position={[0, -0.55, 0]}><cylinderGeometry args={[0.07, 0.09, 1.1, 24]} /><meshStandardMaterial color="#F2F4F6" metalness={0.3} roughness={0.3} /></mesh>
        <mesh position={[0, -1.5, 0]}><cylinderGeometry args={[0.11, 0.12, 0.9, 24]} /><meshStandardMaterial color={endo ? C.primary : "#DADFE4"} roughness={0.4} /></mesh>
      </group>
    </group>
  );
};

// apex locator: klip bibir di sisi gigi + kabel; titik bercahaya di ujung akar saat tercapai
export const ApexKlip: React.FC<{ muncul: number; capai: number; at: [number, number, number]; ujung: [number, number, number] }> = ({ muncul, capai, at, ujung }) => {
  const gKabel = useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(at[0], at[1] + 0.3, 0), new THREE.Vector3(1.2, 1.6, 0.2), new THREE.Vector3(2.4, 1.2, 0.3), new THREE.Vector3(3.2, -0.2, 0.3)]), 64, 0.02, 8, false), [at]);
  return (
    <group>
      <mesh geometry={gKabel}><meshStandardMaterial color="#2A2A2A" transparent opacity={muncul} /></mesh>
      <mesh position={[-1.25, 0.1, 0.2]} rotation={[0, 0, Math.PI / 2]} scale={muncul}><torusGeometry args={[0.16, 0.025, 12, 32, Math.PI * 1.3]} />{logam}</mesh>
      <mesh position={ujung} scale={0.6 + 0.5 * capai}><sphereGeometry args={[0.07, 24, 24]} /><meshBasicMaterial color="#3CC46B" transparent opacity={capai} /></mesh>
    </group>
  );
};

// jarum irigasi + butir cairan yang naik keluar dari saluran
export const Irigasi: React.FC<{ masuk: number; alir: number; at: [number, number, number]; titik: (s: number) => [number, number, number]; miring: number; f: number }> = ({ masuk, alir, titik, miring, f }) => (
  <group>
    <group position={titik(2.2 - 1.6 * masuk)} rotation={[0, 0, miring]}>
      <mesh position={[0, -0.55, 0]}><cylinderGeometry args={[0.012, 0.012, 1.1, 12]} />{logam}</mesh>
      <mesh position={[0, 0.45, 0]}><cylinderGeometry args={[0.13, 0.13, 0.9, 32]} /><meshStandardMaterial color="#E8EEF3" transparent opacity={0.8} roughness={0.2} /></mesh>
      <mesh position={[0, 0.32, 0]}><cylinderGeometry args={[0.1, 0.1, 0.55, 32]} /><meshStandardMaterial color="#A9DDF3" /></mesh>
    </group>
    {Array.from({ length: 18 }).map((_, i) => {
      const fase = ((f * 0.035 + i / 18) % 1);
      const a = i * 2.39;
      return (
        <mesh key={i} position={[Math.sin(a) * 0.25 * fase, 0.95 + fase * 0.9, Math.cos(a) * 0.2 * fase]} scale={alir * (1 - fase) * 0.9}>
          <sphereGeometry args={[0.05, 12, 12]} /><meshStandardMaterial color="#7CC8EC" transparent opacity={0.85} />
        </mesh>
      );
    })}
  </group>
);

export const RubberDam: React.FC<{ muncul: number }> = ({ muncul }) => (
  <group position={[0, 0.05 + 0.6 * (1 - muncul), 0]} scale={[0.6 + 0.4 * muncul, 1, 0.6 + 0.4 * muncul]}>
    <mesh rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[0.8, 2.0, 64]} /><meshStandardMaterial color={C.dam} side={THREE.DoubleSide} roughness={0.7} transparent opacity={0.95 * muncul} /></mesh>
    <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0.07, 0]}><torusGeometry args={[0.8, 0.035, 12, 64, Math.PI * 1.4]} />{logam}</mesh>
  </group>
);
