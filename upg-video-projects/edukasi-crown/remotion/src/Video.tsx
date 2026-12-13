// Video edukasi "Crown 1 gigi" — 1080×1920, narasi Denas, subtitle S1, tanpa musik.
// Rahang bawah 3D; geraham pertama kanan = gigi fokus (tambalan besar + retak) → dikikis → dipindai → crown dicek → direkatkan.
import React, { useMemo } from "react";
import { AbsoluteFill, Audio, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { theme } from "./theme";
import { Fonts, Grain, Latar, Logo } from "./Ui";
import { Aset, Keadaan, Lampu, Rahang, useAset } from "./Model";
import { Kamera, LATAR_MULUT } from "./Uji";
import { NARASI, ADA_AUDIO, P } from "./waktu";

const C = theme.colors;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const DURASI = P.akhir;

const KX = 40, KY = 300, KW = 1000, KH = 960;
type Kam = { pos: number[]; lihat: number[]; fov: number };
const LEBAR: Kam = { pos: [0, 84, 32], lihat: [0, -2, -18], fov: 40 };
const DEKAT: Kam = { pos: [50, 36, -10], lihat: [24.4, 4.2, -25], fov: 28 };
const ATAS: Kam = { pos: [50, 32, -10], lihat: [24.4, 6.5, -25], fov: 31 }; // ruang untuk crown melayang
const campur = (a: Kam, b: Kam, t: number): Kam => ({
  pos: a.pos.map((v, i) => v + (b.pos[i] - v) * t), lihat: a.lihat.map((v, i) => v + (b.lihat[i] - v) * t), fov: a.fov + (b.fov - a.fov) * t,
});
const e = (d: number, a: number, b: number, ease = theme.ease.inOut) => interpolate(d, [a, b], [0, 1], { ...clamp, easing: ease });

// lokal gigi fokus -> dunia (rotasi y sebesar sudut)
const keDunia = (F: { x: number; z: number; sudut: number }, l: number[]) => {
  const c = Math.cos(F.sudut), s = Math.sin(F.sudut);
  return [F.x + l[0] * c + l[2] * s, l[1], F.z - l[0] * s + l[2] * c];
};
const proyeksi = (k: Kam, p: number[], w: number, h: number) => {
  const cam = new THREE.PerspectiveCamera(k.fov, w / h, 1, 600);
  cam.position.set(k.pos[0], k.pos[1], k.pos[2]); cam.lookAt(k.lihat[0], k.lihat[1], k.lihat[2]); cam.updateMatrixWorld();
  const v = new THREE.Vector3(p[0], p[1], p[2]).project(cam);
  return { x: (v.x + 1) / 2 * w, y: (1 - v.y) / 2 * h };
};

// ujung pemindai intraoral + pita cahaya yang menyapu gigi fokus (koordinat lokal gigi fokus)
const Pemindai: React.FC<{ F: { x: number; z: number; sudut: number }; sapu: number; jauh: number; cahaya: number }> = ({ F, sapu, jauh, cahaya }) => {
  const q = useMemo(() => new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0.15, 0.75, -0.65).normalize()), []);
  const x = -5.5 + 11 * sapu;
  return (
    <group position={[F.x, 0, F.z]} rotation={[0, F.sudut, 0]}>
      <group position={[x + jauh * 0.3, 11 + jauh, -3 - jauh * 0.6]} quaternion={q}>
        <mesh position={[0, 6, 0]} scale={[4.2, 7.5, 3.2]}><sphereGeometry args={[1, 32, 24]} /><meshPhysicalMaterial color="#F3F4F5" roughness={0.35} clearcoat={0.6} /></mesh>
        <mesh position={[0, 26, 0]}><cylinderGeometry args={[4.6, 5.6, 26, 32]} /><meshPhysicalMaterial color="#F3F4F5" roughness={0.35} clearcoat={0.6} /></mesh>
      </group>
      <mesh position={[x, 4.6, 0.4]}>
        <boxGeometry args={[0.5, 5.4, 10.2]} />
        <meshBasicMaterial color="#4FB4FF" transparent opacity={0.3 * cahaya} blending={THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} />
      </mesh>
    </group>
  );
};

type Adegan = { kam: Kam; k: Keadaan; pindai?: { sapu: number; jauh: number; cahaya: number } };
const Kanvas: React.FC<{ aset: Aset; s: Adegan; w: number; h: number; clip?: string }> = ({ aset, s, w, h, clip }) => (
  <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h, overflow: "hidden", clipPath: clip }}>
    <ThreeCanvas width={w} height={h} camera={{ fov: s.kam.fov, position: s.kam.pos as [number, number, number] }} gl={{ preserveDrawingBuffer: true, antialias: true }}>
      <Kamera pos={s.kam.pos} lihat={s.kam.lihat} fov={s.kam.fov} aspek={w / h} />
      <Lampu />
      <Rahang aset={aset} {...s.k} />
      {s.pindai && s.pindai.cahaya > 0 && <Pemindai F={aset.layout.fokus} {...s.pindai} />}
    </ThreeCanvas>
  </div>
);

// ---------------- teks ----------------
const Muncul: React.FC<{ a: number; b: number; d: number; children: React.ReactNode; style?: React.CSSProperties; geser?: number }> = ({ a, b, d, children, style, geser = 18 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  if (d < a - 0.05 || d > b) return null;
  const p = spring({ frame: f - a * fps, fps, config: theme.spring.smooth });
  const k = interpolate(d, [b - 0.3, b], [0, 1], clamp);
  return <div style={{ position: "absolute", ...style, opacity: p * (1 - k), transform: `${style?.transform ?? ""} translateY(${(1 - p) * geser}px)` }}>{children}</div>;
};
const Tunjuk: React.FC<{ titik: { x: number; y: number }; kartu: { x: number; y: number }; teks: string; a: number; b: number; d: number }> = ({ titik, kartu, teks, a, b, d }) => {
  if (d < a || d > b) return null;
  const g = e(d, a, a + 0.5, theme.ease.out), k = 1 - e(d, b - 0.3, b);
  const x1 = KX + titik.x, y1 = KY + titik.y, x2 = KX + kartu.x, y2 = KY + kartu.y;
  const L = Math.hypot(x2 - x1, y2 - y1), sudut = Math.atan2(y2 - y1, x2 - x1);
  return (
    <div style={{ opacity: k }}>
      <div style={{ position: "absolute", left: x1, top: y1 - 1.5, width: L * g, height: 3, background: "#FFF7EF", transformOrigin: "0 50%", transform: `rotate(${sudut}rad)` }} />
      <div style={{ position: "absolute", left: x1 - 11, top: y1 - 11, width: 22, height: 22, borderRadius: 11, background: C.primary, border: "3px solid #FFF7EF", transform: `scale(${g})` }} />
      <div style={{ position: "absolute", left: x2, top: y2 - 6, transform: "translateX(-50%)", background: C.paper, padding: "8px 20px 12px", borderRadius: 4, font: "900 36px Nunito", color: C.ink, whiteSpace: "nowrap", opacity: e(d, a + 0.35, a + 0.7), boxShadow: "0 8px 18px rgba(0,0,0,.3)" }}>{teks}</div>
    </div>
  );
};
const warnaiKunci = (isi: string, kunci: string[]) => {
  if (!kunci.length) return isi;
  const pola = new RegExp(`(${kunci.map((x) => x.replace(/[.?,]/g, "\\$&")).join("|")})`);
  return isi.split(pola).map((t, i) => (kunci.includes(t) ? <span key={i} style={{ color: C.primaryDark }}>{t}</span> : <React.Fragment key={i}>{t}</React.Fragment>));
};
const Judul: React.FC<{ kecil: string; utama: string; a: number; b: number; d: number }> = ({ kecil, utama, a, b, d }) => (
  <Muncul a={a} b={b} d={d} style={{ left: KX + 28, top: KY + 28, transform: "rotate(-1.2deg)" }}>
    <div style={{ background: C.paper, padding: "12px 26px 16px", borderRadius: 4, boxShadow: "0 8px 18px rgba(0,0,0,.28)" }}>
      <div style={{ font: "900 34px Nunito", color: C.primaryDark, letterSpacing: 1 }}>{kecil}</div>
      <div style={{ font: "700 40px 'Courier Prime'", color: C.ink, marginTop: 2 }}>{utama}</div>
    </div>
  </Muncul>
);
const Tahap: React.FC<{ daftar: { a: number; b: number; teks: string }[]; d: number }> = ({ daftar, d }) => (
  <>
    {daftar.map((t, i) => (
      <Muncul key={i} a={t.a} b={t.b} d={d} style={{ left: KX + 28, top: KY + KH - 92 }} geser={10}>
        <div style={{ display: "flex", alignItems: "center", gap: 14, background: "rgba(36,10,14,.72)", padding: "10px 22px 12px 12px", borderRadius: 40 }}>
          <div style={{ width: 44, height: 44, borderRadius: 22, background: C.paper, color: C.ink, font: "900 28px Nunito", display: "flex", alignItems: "center", justifyContent: "center" }}>{i + 1}</div>
          <div style={{ font: "800 34px Nunito", color: "#FFF7EF" }}>{t.teks}</div>
        </div>
      </Muncul>
    ))}
  </>
);
const Subtitle: React.FC<{ d: number; polos?: boolean }> = ({ d, polos }) => {
  const s = NARASI.find((n) => d >= n.a && d < n.b);
  if (!s) return null;
  const masuk = Math.min(1, (d - s.a) / 0.18);
  return (
    <div style={{ position: "absolute", left: 80, right: 120, top: KY + KH + 46, textAlign: "center", font: "900 50px/1.28 Nunito", color: C.ink, opacity: masuk }}>
      {warnaiKunci(s.teks, polos ? [] : s.kunci ?? [])}
    </div>
  );
};
const PesanWA: React.FC<{ d: number }> = ({ d }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  if (d < P.wa - 0.05 || d > P.p2 - 0.2) return null;
  const p = spring({ frame: f - P.wa * fps, fps, config: theme.spring.snappy });
  const k = interpolate(d, [P.p2 - 0.6, P.p2 - 0.2], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", right: KX + 40, top: KY + 44, width: 660, opacity: p * (1 - k), transform: `translateY(${(1 - p) * 30}px) scale(${0.94 + 0.06 * p})`, transformOrigin: "100% 0%" }}>
      <div style={{ background: "#FFFFFF", borderRadius: "26px 4px 26px 26px", padding: "22px 30px 16px", boxShadow: "0 12px 28px rgba(0,0,0,.32)" }}>
        <div style={{ font: "800 26px Nunito", color: "#8A8A8A", marginBottom: 6 }}>Pasien</div>
        <div style={{ font: "800 44px/1.25 Nunito", color: C.ink }}>Dok, tambalan geraham saya sudah besar. Perlu <span style={{ color: C.primaryDark }}>crown</span>?</div>
        <div style={{ font: "700 22px Nunito", color: "#9A9A9A", textAlign: "right", marginTop: 6 }}>10.12 ✓✓</div>
      </div>
    </div>
  );
};

// ---------------- adegan 3D per waktu ----------------
const keadaan = (d: number): Adegan => {
  // panel 1: lengkung utuh → mendekat ke geraham yang rusak
  if (d < P.p2) return { kam: campur(LEBAR, DEKAT, e(d, 0.3, 4.2)), k: { sorot: 0.22 * e(d, 3.6, 4.4) * (1 - e(d, 6.4, 7.2)) } };
  // panel 2: crown diperkenalkan — melayang miring memperlihatkan rongga, lalu (tembus pandang) menutupi seluruh gigi
  if (d < P.p3) {
    const t = d - P.p2, L = P.p3 - P.p2;
    const muncul = e(t, 0.3, 1.2, theme.ease.out);
    const turun = e(t, 5.2, 7.0), naik = e(t, L - 2.4, L - 0.6);
    const angkat = 11 * (1 - turun) + 0.0 * turun + 12 * naik;
    const miring = -1.0 * (1 - e(t, 3.8, 5.2));
    return { kam: campur(DEKAT, ATAS, e(t, 0, 1.2) * (1 - e(t, L - 1.2, L))), k: { crown: { angkat, miring, putar: Math.sin(t * 0.8) * 0.25 * (1 - turun), opacity: muncul * (1 - naik) } } };
  }
  // panel 3: gigi dikikis sedikit di semua sisi
  if (d < P.p4) {
    const t = d - P.p3;
    return { kam: DEKAT, k: { kikis: e(t, 0.8, 3.6), sorot: 0.22 * e(t, 0.4, 1.0) * (1 - e(t, 3.6, 4.6)) } };
  }
  // panel 4: dipindai, lalu crown dibuat sesuai ukuran (muncul melayang)
  if (d < P.p5) {
    const t = d - P.p4, L = P.p5 - P.p4;
    const datang = e(t, 0, 0.6, theme.ease.out), pergi = e(t, 2.8, 3.4, theme.ease.in);
    const crown = e(t, 3.3, 4.2, theme.ease.out);
    return {
      kam: campur(DEKAT, ATAS, e(t, 2.8, L)), k: { kikis: 1, crown: { angkat: 10, miring: -1.0, putar: (t - 3.3) * 0.15, opacity: crown } },
      pindai: { sapu: e(t, 0.5, 2.8), jauh: 24 * (1 - datang) + 26 * pergi, cahaya: datang * (1 - e(t, 2.6, 2.9)) },
    };
  }
  // panel 5: crown dicek kecocokan dan gigitannya (turun, berhenti tepat di atas, dicoba)
  if (d < P.p6) {
    const t = d - P.p5;
    const tegak = e(t, 0, 1.2), turun = e(t, 0.6, 2.2);
    const coba = Math.sin(Math.max(0, t - 2.2) * 3.2) * 0.25 * (1 - e(t, 3.0, 3.4));
    return { kam: campur(ATAS, DEKAT, e(t, 0, 1.6)), k: { kikis: 1, crown: { angkat: 10 - 8.8 * turun + coba, miring: -1.0 * (1 - tegak), putar: 0.4 * (1 - tegak), opacity: 1 } } };
  }
  // panel 6: direkatkan permanen, lalu ditahan
  const t = d - P.p6;
  return { kam: DEKAT, k: { kikis: 1, crown: { angkat: 1.2 * (1 - e(t, 0.3, 1.3, theme.ease.out)), miring: 0, opacity: 1 } } };
};

// ---------------- komposisi ----------------
export const VideoCrown: React.FC = () => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const d = f / fps;
  const aset = useAset();
  const s = keadaan(d);
  // perbandingan sebelum/sesudah dengan sudut sama: garis sapu dari kiri ke kanan lalu ditahan di tengah
  const banding = d >= P.banding && d < P.sapu;
  const garis = interpolate(d, [P.banding, P.banding + 1.0], [0, 0.5], { ...clamp, easing: theme.ease.inOut });
  const sebelum: Adegan = { kam: DEKAT, k: {} };
  const penutup = e(d, P.sapu, P.sapu + 0.8);
  const F = aset?.layout.fokus;
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Fonts />
      <Latar />
      {ADA_AUDIO && NARASI.map((n, i) => (
        <Sequence key={i} from={Math.round(n.audio * fps)}><Audio src={staticFile(`narasi/${i + 1}.mp3`)} /></Sequence>
      ))}
      <div style={{ position: "absolute", left: KX, top: KY, width: KW, height: KH, borderRadius: 34, overflow: "hidden", background: LATAR_MULUT, boxShadow: "0 22px 48px rgba(60,20,10,.22)" }}>
        {aset && <Kanvas aset={aset} s={s} w={KW} h={KH} />}
        {aset && banding && (
          <>
            <Kanvas aset={aset} s={sebelum} w={KW} h={KH} clip={`inset(0 ${(1 - garis) * 100}% 0 0)`} />
            <div style={{ position: "absolute", left: garis * KW - 3, top: 0, width: 6, height: KH, background: "#FFF7EF" }} />
          </>
        )}
        <div style={{ position: "absolute", inset: 0, boxShadow: "inset 0 0 120px rgba(20,4,6,.55)", borderRadius: 34, pointerEvents: "none" }} />
      </div>
      <PesanWA d={d} />
      {aset && F && d < P.p2 && (() => {
        const kam = keadaan(d).kam;
        const tb = proyeksi(kam, keDunia(F, [-0.6, 7.6, -0.2]), KW, KH);
        const rt = proyeksi(kam, keDunia(F, [1.3, 4.0, 4.9]), KW, KH);
        return (
          <>
            <Tunjuk titik={tb} kartu={{ x: 250, y: KH - 300 }} teks="Tambalan besar" a={4.4} b={P.p2 - 0.3} d={d} />
            <Tunjuk titik={rt} kartu={{ x: 640, y: KH - 170 }} teks="Retak" a={5.4} b={P.p2 - 0.3} d={d} />
          </>
        );
      })()}
      <Judul kecil="CROWN" utama="Mahkota yang menutupi gigi" a={P.p2 + 0.3} b={P.p3 - 0.1} d={d} />
      {aset && F && d >= P.p2 + 1.4 && d < P.p2 + 4.6 && (() => {
        const kam = keadaan(d).kam;
        const tt = proyeksi(kam, keDunia(F, [0, 13.6, 3.0]), KW, KH);
        return <Tunjuk titik={tt} kartu={{ x: 690, y: 470 }} teks="Bagian dalam berongga" a={P.p2 + 1.6} b={P.p2 + 4.6} d={d} />;
      })()}
      <Tahap d={d} daftar={[
        { a: P.p3 + 0.2, b: P.p4 - 0.1, teks: "Gigi dikikis sedikit" },
        { a: P.p4 + 0.2, b: P.p4 + 3.2, teks: "Dipindai atau dicetak" },
        { a: P.p4 + 3.3, b: P.p5 - 0.1, teks: "Crown dibuat sesuai ukuran" },
        { a: P.p5 + 0.2, b: P.p6 - 0.1, teks: "Dicek kecocokan & gigitan" },
        { a: P.p6 + 0.2, b: P.banding - 0.1, teks: "Direkatkan permanen" },
      ]} />
      {banding && (
        <>
          <Muncul a={P.banding + 0.6} b={P.sapu} d={d} style={{ left: KX + 28, top: KY + KH - 100 }}>
            <div style={{ background: C.paper, padding: "10px 22px 14px", borderRadius: 6, font: "900 38px Nunito", color: C.ink, boxShadow: "0 8px 18px rgba(0,0,0,.28)" }}>Sebelum</div>
          </Muncul>
          <Muncul a={P.banding + 0.9} b={P.sapu} d={d} style={{ right: KX + 28, top: KY + KH - 100 }}>
            <div style={{ background: C.paper, padding: "10px 22px 14px", borderRadius: 6, font: "900 38px Nunito", color: C.ink, boxShadow: "0 8px 18px rgba(0,0,0,.28)" }}>Sesudah crown</div>
          </Muncul>
        </>
      )}
      <Logo />
      {penutup > 0 && (
        <AbsoluteFill style={{ background: C.primary, clipPath: `inset(${(1 - penutup) * 100}% 0 0 0)` }}>
          <Muncul a={P.sapu + 0.5} b={DURASI + 1} d={d} style={{ left: 0, right: 0, top: 640, textAlign: "center" }}>
            <img src={staticFile("aset/logo-upg-mendatar-putih.png")} style={{ width: 520 }} />
          </Muncul>
          <Muncul a={P.sapu + 0.9} b={DURASI + 1} d={d} style={{ left: 90, right: 90, top: 900, textAlign: "center" }}>
            <div style={{ font: "900 76px/1.18 Nunito", color: C.ink }}>Apakah gigi Anda perlu crown?</div>
          </Muncul>
        </AbsoluteFill>
      )}
      <Subtitle d={d} polos={penutup > 0.5} />
      <Grain />
    </AbsoluteFill>
  );
};
