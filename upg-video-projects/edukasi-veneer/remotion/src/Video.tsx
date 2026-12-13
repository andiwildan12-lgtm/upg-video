// Video edukasi "Veneer Direct dan Indirect, Apa Bedanya?" — 1080×1920, narasi Denas, subtitle S1, tanpa musik.
// Satu model gigi depan atas (gigi seri tengah kiri layar = fokus) dan satu sudut kamera untuk kedua teknik.
import React from "react";
import { AbsoluteFill, Audio, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { theme } from "./theme";
import { Fonts, Grain, Latar, Logo } from "./Ui";
import { Aset, Gigi, Keadaan, Lampu, useAset } from "./Model";
import { Kamera, LATAR_MULUT } from "./Uji";
import { CakramPoles, Instrumen, Pemindai } from "./Alat";
import { NARASI, ADA_AUDIO, P } from "./waktu";

const C = theme.colors;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const DURASI = P.akhir;

// kartu 3D
const KX = 40, KY = 300, KW = 1000, KH = 960;
type Kam = { pos: number[]; lihat: number[]; fov: number };
const DEPAN_LEBAR: Kam = { pos: [0, -6.5, 66], lihat: [0, -5.2, -4], fov: 30 };
const DEPAN_DEKAT: Kam = { pos: [-2.6, -6.5, 46], lihat: [-2.6, -5.6, -2], fov: 30 };
// sudut agak menyamping: sama persis untuk direct dan indirect
const SAMPING: Kam = { pos: [-34, -8.5, 31], lihat: [-3.6, -5.8, 0], fov: 25 };
const campur = (a: Kam, b: Kam, t: number): Kam => ({
  pos: a.pos.map((v, i) => v + (b.pos[i] - v) * t), lihat: a.lihat.map((v, i) => v + (b.lihat[i] - v) * t), fov: a.fov + (b.fov - a.fov) * t,
});

const e = (d: number, a: number, b: number, ease = theme.ease.inOut) => interpolate(d, [a, b], [0, 1], { ...clamp, easing: ease });

type Adegan = { kam: Kam; k: Keadaan; alat?: (d: number) => React.ReactNode; d: number };
const Kanvas: React.FC<{ aset: Aset; s: Adegan; w: number; h: number; x?: number }> = ({ aset, s, w, h, x = 0 }) => (
  <div style={{ position: "absolute", left: x, top: 0, width: w, height: h, overflow: "hidden" }}>
    <ThreeCanvas width={w} height={h} camera={{ fov: s.kam.fov, position: s.kam.pos as [number, number, number] }} gl={{ preserveDrawingBuffer: true, antialias: true }}>
      <Kamera pos={s.kam.pos} lihat={s.kam.lihat} fov={s.kam.fov} aspek={w / h} />
      <Lampu />
      <Gigi aset={aset} {...s.k} />
      {s.alat && s.alat(s.d)}
    </ThreeCanvas>
  </div>
);

// proyeksi titik 3D ke piksel kartu (untuk garis penunjuk)
const proyeksi = (k: Kam, p: number[], w: number, h: number) => {
  const cam = new THREE.PerspectiveCamera(k.fov, w / h, 1, 600);
  cam.position.set(k.pos[0], k.pos[1], k.pos[2]); cam.lookAt(k.lihat[0], k.lihat[1], k.lihat[2]); cam.updateMatrixWorld();
  const v = new THREE.Vector3(p[0], p[1], p[2]).project(cam);
  return { x: (v.x + 1) / 2 * w, y: (1 - v.y) / 2 * h };
};
// penunjuk tipis: titik oranye di gigi, garis putih, kartu kertas kecil
const Tunjuk: React.FC<{ titik: { x: number; y: number }; kartu: { x: number; y: number }; teks: string; a: number; b: number; d: number }> = ({ titik, kartu, teks, a, b, d }) => {
  if (d < a || d > b) return null;
  const g = e(d, a, a + 0.5, theme.ease.out), k = 1 - e(d, b - 0.3, b);
  const x1 = KX + titik.x, y1 = KY + titik.y, x2 = KX + kartu.x, y2 = KY + kartu.y;
  const L = Math.hypot(x2 - x1, y2 - y1), sudut = Math.atan2(y2 - y1, x2 - x1);
  return (
    <div style={{ opacity: k }}>
      <div style={{ position: "absolute", left: x1, top: y1 - 1.5, width: L * g, height: 3, background: "#FFF7EF", transformOrigin: "0 50%", transform: `rotate(${sudut}rad)` }} />
      <div style={{ position: "absolute", left: x1 - 11, top: y1 - 11, width: 22, height: 22, borderRadius: 11, background: C.primary, border: "3px solid #FFF7EF", transform: `scale(${g})` }} />
      <div style={{ position: "absolute", left: x2 - 10, top: y2 - 6, transform: "translateX(-50%)", background: C.paper, padding: "8px 20px 12px", borderRadius: 4, font: "900 36px Nunito", color: C.ink, whiteSpace: "nowrap", opacity: e(d, a + 0.35, a + 0.7), boxShadow: "0 8px 18px rgba(0,0,0,.3)" }}>{teks}</div>
    </div>
  );
};

// ---------------- teks ----------------
const Muncul: React.FC<{ a: number; b: number; d: number; children: React.ReactNode; style?: React.CSSProperties; geser?: number }> = ({ a, b, d, children, style, geser = 18 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  if (d < a - 0.05 || d > b) return null;
  const p = spring({ frame: f - a * fps, fps, config: theme.spring.smooth });
  const k = interpolate(d, [b - 0.3, b], [0, 1], clamp);
  return <div style={{ position: "absolute", ...style, opacity: p * (1 - k), transform: `${style?.transform ?? ""} translateY(${(1 - p) * geser}px)` }}>{children}</div>;
};
const warnaiKunci = (isi: string, kunci: string[]) => {
  if (!kunci.length) return isi;
  const pola = new RegExp(`(${kunci.map((x) => x.replace(/[.?·]/g, "\\$&")).join("|")})`);
  return isi.split(pola).map((t, i) => (kunci.includes(t) ? <span key={i} style={{ color: C.primaryDark }}>{t}</span> : <React.Fragment key={i}>{t}</React.Fragment>));
};
// judul panel: label kertas di pojok kiri atas kartu (teks layar)
const Judul: React.FC<{ kecil: string; utama: string; a: number; b: number; d: number }> = ({ kecil, utama, a, b, d }) => (
  <Muncul a={a} b={b} d={d} style={{ left: KX + 28, top: KY + 28, transform: "rotate(-1.2deg)" }}>
    <div style={{ background: C.paper, padding: "12px 26px 16px", borderRadius: 4, boxShadow: "0 8px 18px rgba(0,0,0,.28)" }}>
      <div style={{ font: "900 34px Nunito", color: C.primaryDark, letterSpacing: 1 }}>{kecil}</div>
      <div style={{ font: "700 40px 'Courier Prime'", color: C.ink, marginTop: 2 }}>{utama}</div>
    </div>
  </Muncul>
);
// tahap kecil di bawah kartu kiri: 1 · 2 · 3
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
// subtitle S1 (latar krem): satu kalimat utuh, diam, kata kunci oranye tua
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
// pesan WhatsApp pasien (panel 1)
const PesanWA: React.FC<{ d: number }> = ({ d }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  if (d < P.wa - 0.05 || d > P.p2 - 0.2) return null;
  const p = spring({ frame: f - P.wa * fps, fps, config: theme.spring.snappy });
  const k = interpolate(d, [P.p2 - 0.6, P.p2 - 0.2], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", right: KX + 40, top: KY + 44, width: 640, opacity: p * (1 - k), transform: `translateY(${(1 - p) * 30}px) scale(${0.94 + 0.06 * p})`, transformOrigin: "100% 0%" }}>
      <div style={{ background: "#FFFFFF", borderRadius: "26px 4px 26px 26px", padding: "22px 30px 16px", boxShadow: "0 12px 28px rgba(0,0,0,.32)" }}>
        <div style={{ font: "800 26px Nunito", color: "#8A8A8A", marginBottom: 6 }}>Pasien</div>
        <div style={{ font: "800 44px/1.25 Nunito", color: C.ink }}>Dok, veneer <span style={{ color: C.primaryDark }}>direct</span> dan <span style={{ color: C.primaryDark }}>indirect</span> itu bedanya apa?</div>
        <div style={{ font: "700 22px Nunito", color: "#9A9A9A", textAlign: "right", marginTop: 6 }}>09.41 ✓✓</div>
      </div>
    </div>
  );
};

// ---------------- adegan 3D per waktu ----------------
const keadaan = (d: number): Adegan => {
  // panel 1: depan, dorong pelan ke gigi fokus
  if (d < P.p2) {
    const t = e(d, 0.2, P.p2 - 0.3, theme.ease.out);
    return { d, kam: campur(DEPAN_LEBAR, DEPAN_DEKAT, t), k: {} };
  }
  // panel 2: DIRECT — tambah komposit, bentuk, poles (kamera menyamping)
  if (d < P.p3) {
    const t = d - P.p2, L = P.p3 - P.p2;
    const kam = campur(DEPAN_DEKAT, SAMPING, e(t, 0, 1.2));
    const tTambah = [1.4, 3.6], tBentuk = [L * 0.45, L * 0.68], tPoles = [L * 0.72, L - 0.5];
    const mentah = e(t, tTambah[0] + 0.4, tTambah[1]) * (1 - e(t, tBentuk[0] + 0.3, tBentuk[1]));
    const jadi = e(t, tBentuk[0] + 0.3, tBentuk[1]);
    const kilap = e(t, tPoles[0] + 0.3, tPoles[1] - 0.4);
    const alat = () => {
      if (t > tTambah[0] - 0.5 && t < tBentuk[1] + 0.3) {
        // instrumen datang, menempel di sudut yang patah, lalu menyapu tepi saat membentuk
        const datang = e(t, tTambah[0] - 0.5, tTambah[0] + 0.5, theme.ease.out), pergi = e(t, tBentuk[1] - 0.2, tBentuk[1] + 0.3, theme.ease.in);
        const sapu = Math.sin(e(t, tBentuk[0], tBentuk[1], theme.ease.inOut) * Math.PI * 2) * 2.2;
        const jauh = 14 * (1 - datang) + 16 * pergi;
        return <Instrumen ujung={[-1.4 + sapu * 0.6 + jauh * 0.5, -9.6 - jauh * 0.4, 4.6 + jauh * 0.8]} arah={[0.55, -0.55, 0.65]} putar={0.4} />;
      }
      if (t > tPoles[0] - 0.4 && t < tPoles[1] + 0.3) {
        const datang = e(t, tPoles[0] - 0.4, tPoles[0] + 0.4, theme.ease.out), pergi = e(t, tPoles[1] - 0.3, tPoles[1] + 0.3, theme.ease.in);
        const jauh = 18 * (1 - datang) + 18 * pergi;
        return <CakramPoles pusat={[-3.6 + jauh * 0.4, -6.5 - jauh * 0.3, 8.6 + jauh]} arah={[0.35, -0.25, 1]} sudut={t * 18} />;
      }
      return null;
    };
    return { d, kam, k: { komposit: { mentah, jadi, kilap } }, alat };
  }
  // panel 3: INDIRECT — kembali ke kondisi awal, pindai, veneer dari lab, coba, rekat (kamera sama)
  if (d < P.p4) {
    const t = d - P.p3, L = P.p4 - P.p3;
    const tPindai = [1.3, 4.0], tLab = [4.4, 6.8], tDekat = [7.2, 9.4], tRekat = [L - 3.0, L - 1.6];
    // komposit dari panel 2 memudar: kembali ke gigi awal
    const sisa = 1 - e(t, 0, 0.8);
    const muncul = e(t, tLab[0], tLab[0] + 0.9, theme.ease.out);
    const dekat = e(t, tDekat[0], tDekat[1]), rekat = e(t, tRekat[0], tRekat[1], theme.ease.out);
    const jarak = 8 - 4.6 * dekat - 3.4 * rekat, geser = 4.2 * (1 - dekat), putar = -0.75 * (1 - dekat) + Math.sin(t * 0.9) * 0.08 * (1 - dekat);
    const alat = () => {
      if (t > tPindai[0] - 0.4 && t < tPindai[1] + 0.4) {
        const datang = e(t, tPindai[0] - 0.4, tPindai[0] + 0.4, theme.ease.out), pergi = e(t, tPindai[1] - 0.2, tPindai[1] + 0.4, theme.ease.in);
        const s = e(t, tPindai[0] + 0.3, tPindai[1] - 0.2);
        const jauh = 20 * (1 - datang) + 20 * pergi;
        return <Pemindai ujung={[-9 + s * 7 + jauh * 0.6, -7.5 - jauh * 0.1, 9 + jauh * 0.4]} arah={[0.45, -0.2, 0.87]} cahaya={datang * (1 - pergi)} sapu={s} />;
      }
      return null;
    };
    return { d, kam: SAMPING, k: { komposit: { mentah: 0, jadi: sisa, kilap: 1 }, veneer: { jarak, opacity: muncul, geser, putar } }, alat };
  }
  // panel 5: kembali ke depan, gigi tampak alami
  return { d, kam: DEPAN_DEKAT, k: { komposit: { mentah: 0, jadi: 1, kilap: 1 } } };
};

// ---------------- komposisi ----------------
export const VideoVeneer: React.FC = () => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const d = f / fps;
  const aset = useAset();
  const s = keadaan(d);
  const split = d >= P.p4 && d < P.p5;
  const t4 = d - P.p4;
  // panel 4: kiri = instrumen sedang membentuk komposit, kanan = veneer sesaat sebelum menempel
  const kiri: Adegan = { d, kam: SAMPING, k: { komposit: { mentah: 0.55, jadi: 0.6, kilap: 0 } }, alat: () => <Instrumen ujung={[-1.4 + Math.sin(t4 * 2.2) * 0.8, -9.6, 4.6]} arah={[0.55, -0.55, 0.65]} putar={0.4} /> };
  const kanan: Adegan = { d, kam: SAMPING, k: { veneer: { jarak: 4.6 + Math.sin(t4 * 1.6) * 0.3, opacity: 1 } } };
  const lebar = interpolate(d, [P.p4, P.p4 + 0.7], [0, 1], { ...clamp, easing: theme.ease.inOut });
  const penutup = e(d, P.sapu, P.sapu + 0.8);
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Fonts />
      <Latar />
      {ADA_AUDIO && NARASI.map((n, i) => (
        <Sequence key={i} from={Math.round(n.audio * fps)}><Audio src={staticFile(`narasi/${i + 1}.mp3`)} /></Sequence>
      ))}
      <div style={{ position: "absolute", left: KX, top: KY, width: KW, height: KH, borderRadius: 34, overflow: "hidden", background: LATAR_MULUT, boxShadow: "0 22px 48px rgba(60,20,10,.22)" }}>
        {aset && !split && <Kanvas aset={aset} s={s} w={KW} h={KH} />}
        {aset && split && (
          <>
            <Kanvas aset={aset} s={kiri} w={KW / 2 - 4} h={KH} />
            <Kanvas aset={aset} s={kanan} w={KW / 2 - 4} h={KH} x={KW / 2 + 4} />
            <div style={{ position: "absolute", left: KW / 2 - 4, top: 0, width: 8, height: KH, background: C.bg, transform: `scaleY(${lebar})` }} />
          </>
        )}
        <div style={{ position: "absolute", inset: 0, boxShadow: "inset 0 0 120px rgba(20,4,6,.55)", borderRadius: 34, pointerEvents: "none" }} />
      </div>
      {/* teks layar */}
      <PesanWA d={d} />
      {aset && d < P.p2 && (() => {
        const F = aset.layout.fokus;
        const tt = proyeksi(s.kam, [F.x + 3.0, -10.2, F.z + 2.2], KW, KH);
        return <Tunjuk titik={tt} kartu={{ x: tt.x - 60, y: KH - 150 }} teks="Tepi gigi tidak rata" a={P.wa + 2.6} b={P.p2 - 0.3} d={d} />;
      })()}
      <Judul kecil="DIRECT" utama="Dibentuk langsung pada gigi" a={P.p2 + 0.3} b={P.p3 - 0.1} d={d} />
      <Tahap d={d} daftar={[
        { a: P.p2 + 1.3, b: P.p2 + (P.p3 - P.p2) * 0.45, teks: "Komposit ditambahkan" },
        { a: P.p2 + (P.p3 - P.p2) * 0.45, b: P.p2 + (P.p3 - P.p2) * 0.71, teks: "Tepinya dibentuk" },
        { a: P.p2 + (P.p3 - P.p2) * 0.71, b: P.p3 - 0.15, teks: "Dipoles" },
      ]} />
      <Judul kecil="INDIRECT" utama="Dibuat dahulu, lalu direkatkan" a={P.p3 + 0.3} b={P.p4 - 0.1} d={d} />
      <Tahap d={d} daftar={[
        { a: P.p3 + 0.2, b: P.p3 + 1.25, teks: "Kondisi awal yang sama" },
        { a: P.p3 + 1.3, b: P.p3 + 4.3, teks: "Gigi dipindai" },
        { a: P.p3 + 4.4, b: P.p3 + 7.1, teks: "Veneer dibuat di laboratorium" },
        { a: P.p3 + 7.2, b: P.p4 - 3.0, teks: "Dicek kecocokannya" },
        { a: P.p4 - 3.0, b: P.p4 - 0.15, teks: "Direkatkan" },
      ]} />
      {split && (
        <>
          <Muncul a={P.p4 + 0.5} b={P.p5 - 0.1} d={d} style={{ left: KX + 24, top: KY + KH - 100, width: KW / 2 - 48, textAlign: "center" }}>
            <div style={{ display: "inline-block", background: C.paper, padding: "10px 22px 14px", borderRadius: 6, font: "900 38px Nunito", color: C.ink, boxShadow: "0 8px 18px rgba(0,0,0,.28)" }}>Dibentuk di mulut</div>
          </Muncul>
          <Muncul a={P.p4 + 0.8} b={P.p5 - 0.1} d={d} style={{ left: KX + KW / 2 + 24, top: KY + KH - 100, width: KW / 2 - 48, textAlign: "center" }}>
            <div style={{ display: "inline-block", background: C.paper, padding: "10px 22px 14px", borderRadius: 6, font: "900 38px Nunito", color: C.ink, boxShadow: "0 8px 18px rgba(0,0,0,.28)" }}>Dibuat di luar mulut</div>
          </Muncul>
          <Muncul a={P.p4 + 0.4} b={P.p5 - 0.1} d={d} style={{ left: KX + 28, top: KY + 28 }}><div style={{ font: "900 34px Nunito", color: "#FFF7EF", letterSpacing: 1 }}>DIRECT</div></Muncul>
          <Muncul a={P.p4 + 0.7} b={P.p5 - 0.1} d={d} style={{ left: KX + KW / 2 + 28, top: KY + 28 }}><div style={{ font: "900 34px Nunito", color: "#FFF7EF", letterSpacing: 1 }}>INDIRECT</div></Muncul>
        </>
      )}
      <Logo />
      {/* penutup: oranye menyapu, logo putih, pertanyaan penutup */}
      {penutup > 0 && (
        <AbsoluteFill style={{ background: C.primary, clipPath: `inset(${(1 - penutup) * 100}% 0 0 0)` }}>
          <Muncul a={P.sapu + 0.5} b={DURASI + 1} d={d} style={{ left: 0, right: 0, top: 640, textAlign: "center" }}>
            <img src={staticFile("aset/logo-upg-mendatar-putih.png")} style={{ width: 520 }} />
          </Muncul>
          <Muncul a={P.sapu + 0.9} b={DURASI + 1} d={d} style={{ left: 90, right: 90, top: 900, textAlign: "center" }}>
            <div style={{ font: "900 76px/1.18 Nunito", color: C.ink }}>Mana yang sesuai untuk gigi Anda?</div>
          </Muncul>
        </AbsoluteFill>
      )}
      <Subtitle d={d} polos={penutup > 0.5} />
      <Grain />
    </AbsoluteFill>
  );
};
