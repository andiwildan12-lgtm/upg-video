// Video edukasi: cara kerja gigi tiruan jembatan untuk geraham yang hilang (1080x1920, 40 dtk, tanpa suara).
// Satu model rahang + satu posisi kamera selama demonstrasi (adegan 2–5). Teks selalu di luar kartu foto intraoral.
import React, { useEffect } from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { Aset, Jembatan, Rahang, useAset } from "./Model";
import { Fonts, Grain, Logo } from "./Ui";
import { theme } from "./theme";

const C = theme.colors;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
// kartu foto intraoral
const KX = 40, KY = 330, KW = 1000, KH = 1040;

// kamera
const LEBAR = { pos: [0, 84, 32], lihat: [0, -2, -18], fov: 40 };
const DEKAT = { pos: [55, 72, -2], lihat: [23.5, 8.5, -23.5], fov: 27 };
type Kam = { pos: number[]; lihat: number[]; fov: number };
const campur = (a: Kam, b: Kam, t: number): Kam => ({
  pos: a.pos.map((v, i) => v + (b.pos[i] - v) * t), lihat: a.lihat.map((v, i) => v + (b.lihat[i] - v) * t), fov: a.fov + (b.fov - a.fov) * t,
});

const AturKamera: React.FC<{ k: Kam }> = ({ k }) => {
  const { camera, gl } = useThree();
  useEffect(() => { gl.toneMapping = THREE.NoToneMapping; }, [gl]);
  const c = camera as THREE.PerspectiveCamera;
  c.fov = k.fov; c.near = 1; c.far = 600; c.aspect = KW / KH; c.updateProjectionMatrix();
  c.position.set(k.pos[0], k.pos[1], k.pos[2]); c.lookAt(k.lihat[0], k.lihat[1], k.lihat[2]);
  return null;
};
// titik 3D -> koordinat halaman
const proyeksi = (k: Kam, p: [number, number, number]) => {
  const cam = new THREE.PerspectiveCamera(k.fov, KW / KH, 1, 600);
  cam.position.set(k.pos[0], k.pos[1], k.pos[2]); cam.lookAt(k.lihat[0], k.lihat[1], k.lihat[2]); cam.updateMatrixWorld();
  const v = new THREE.Vector3(...p).project(cam);
  return { x: KX + ((v.x + 1) / 2) * KW, y: KY + ((1 - v.y) / 2) * KH };
};

const Lampu: React.FC = () => (
  <>
    <hemisphereLight args={["#FFF4EA", "#6A2A30", 0.8]} />
    <directionalLight position={[40, 90, 60]} intensity={1.3} />
    <directionalLight position={[-50, 40, 30]} intensity={0.45} color="#FFE3D0" />
    <pointLight position={[45, 60, 10]} intensity={0.3} distance={0} decay={0} />
  </>
);

type Adegan3D = { kam: Kam; bentuk: number; sorotDepan: number; sorotBelakang: number; jembatan?: { angkat: number; miring: number; op: number } };
const Kanvas: React.FC<{ aset: Aset; s: Adegan3D; clip?: string }> = ({ aset, s, clip }) => (
  <div style={{ position: "absolute", inset: 0, clipPath: clip }}>
    <ThreeCanvas width={KW} height={KH} camera={{ fov: s.kam.fov, position: s.kam.pos as [number, number, number] }} gl={{ preserveDrawingBuffer: true, antialias: true }}>
      <AturKamera k={s.kam} />
      <Lampu />
      <Rahang aset={aset} bentuk={s.bentuk} sorotDepan={s.sorotDepan} sorotBelakang={s.sorotBelakang} />
      {s.jembatan && s.jembatan.op > 0 && <Jembatan aset={aset} angkat={s.jembatan.angkat} miring={s.jembatan.miring} opacity={s.jembatan.op} />}
    </ThreeCanvas>
  </div>
);

// teks: satu pesan, di bawah kartu, kalimat utuh diam, kata kunci oranye tua
const Teks: React.FC<{ isi: string; kunci?: string[]; a: number; b: number; ukuran?: number; atas?: number }> = ({ isi, kunci = [], a, b, ukuran = 58, atas = 1440 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const p = spring({ frame: f - a * fps, fps, config: theme.spring.smooth });
  const k = interpolate(f, [b * fps - 10, b * fps], [0, 1], { ...clamp, easing: theme.ease.in });
  if (f < a * fps - 1 || f > b * fps) return null;
  const pola = kunci.length ? new RegExp(`(${kunci.map((x) => x.replace(/[.?]/g, "\\$&")).join("|")})`) : null;
  const bagian = pola ? isi.split(pola) : [isi];
  return (
    <div style={{ position: "absolute", left: 80, right: 80, top: atas, textAlign: "center", font: `900 ${ukuran}px/1.24 Nunito`, color: C.ink, opacity: p * (1 - k), transform: `translateY(${interpolate(p, [0, 1], [22, 0]) - 14 * k}px)` }}>
      {bagian.map((t, i) => (kunci.includes(t) ? <span key={i} style={{ color: C.primaryDark }}>{t}</span> : <React.Fragment key={i}>{t}</React.Fragment>))}
    </div>
  );
};

// penunjuk: titik + garis tipis + kartu kertas kecil (kartu diletakkan di area kosong kartu foto, bukan di atas gigi)
const Tunjuk: React.FC<{ dari: { x: number; y: number }; ke: { x: number; y: number }; teks: string; a: number; b: number }> = ({ dari, ke, teks, a, b }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const g = interpolate(f, [a * fps, a * fps + 12], [0, 1], { ...clamp, easing: theme.ease.out });
  const kartu = spring({ frame: f - a * fps - 8, fps, config: theme.spring.snappy });
  const k = interpolate(f, [b * fps - 8, b * fps], [0, 1], clamp);
  if (f < a * fps || f > b * fps) return null;
  const dx = ke.x - dari.x, dy = ke.y - dari.y, L = Math.hypot(dx, dy), sudut = (Math.atan2(dy, dx) * 180) / Math.PI;
  return (
    <div style={{ opacity: 1 - k }}>
      <div style={{ position: "absolute", left: dari.x, top: dari.y - 2, width: L * g, height: 4, background: "#FFFDF7", transformOrigin: "0 50%", transform: `rotate(${sudut}deg)`, boxShadow: "0 0 6px rgba(0,0,0,.35)" }} />
      <div style={{ position: "absolute", left: ke.x - 13, top: ke.y - 13, width: 26, height: 26, borderRadius: "50%", background: C.primary, border: "4px solid #FFFDF7", transform: `scale(${g})`, boxShadow: "0 2px 6px rgba(0,0,0,.35)" }} />
      <div style={{ position: "absolute", left: dari.x, top: dari.y, transform: `translate(-50%, ${dy > 0 ? "-100%" : "0"}) translateY(${(dy > 0 ? -8 : 8) + interpolate(kartu, [0, 1], [10, 0])}px)`, opacity: kartu, background: C.paper, padding: "10px 22px 13px", borderRadius: 8, font: "900 40px Nunito", color: C.ink, whiteSpace: "nowrap", boxShadow: "0 8px 18px rgba(0,0,0,.28)" }}>{teks}</div>
    </div>
  );
};

const Tag: React.FC<{ teks: string; opacity: number; kanan?: boolean }> = ({ teks, opacity, kanan }) => (
  <div style={{ position: "absolute", top: KY + 28, left: kanan ? undefined : KX + 28, right: kanan ? 1080 - KX - KW + 28 : undefined, background: kanan ? C.primary : C.paper, color: kanan ? "#fff" : C.ink, font: "900 38px Nunito", padding: "8px 22px 11px", borderRadius: 8, opacity, boxShadow: "0 6px 14px rgba(0,0,0,.25)" }}>{teks}</div>
);

export const DURASI = 40;

export const VideoJembatan: React.FC = () => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const aset = useAset();
  const d = f / fps;
  const e = (a: number, b: number, ease = theme.ease.inOut) => interpolate(d, [a, b], [0, 1], { ...clamp, easing: ease });

  // ---- keadaan per waktu ----
  const kam = d < 6 ? campur(LEBAR, DEKAT, e(0.4, 5.2)) : DEKAT;
  const bentuk = e(10.2, 12.4);
  const sorotDepan = e(6.4, 7.0) * (1 - e(8.6, 9.2)) + e(10.0, 10.4) * (1 - e(12.4, 12.9));
  const sorotBelakang = e(8.6, 9.2) * (1 - e(10.4, 10.8)) + e(10.0, 10.4) * (1 - e(12.4, 12.9));
  let jembatan: Adegan3D["jembatan"];
  if (d >= 13) {
    const muncul = e(13.1, 14.3, theme.ease.out);
    const ANGKAT = 12;
    const miring = d < 22 ? -1.45 * e(14.6, 16.4) : -1.45 * (1 - e(22.2, 24.0));
    const turun = e(24.3, 28.6, theme.ease.inOut);
    jembatan = { angkat: ANGKAT + 6 * (1 - muncul) - ANGKAT * turun, miring, op: muncul };
  }
  const s: Adegan3D = { kam, bentuk, sorotDepan, sorotBelakang, jembatan };
  const sebelum: Adegan3D = { kam: DEKAT, bentuk: 0, sorotDepan: 0, sorotBelakang: 0 };
  const sapu = e(33.4, 34.6, theme.ease.inOut); // garis pembanding sebelum → sesudah

  // titik penting untuk penunjuk
  const L = aset?.layout;
  const titikHilang = L ? proyeksi(kam, [L.hilang.x, 0.6, L.hilang.z]) : { x: 0, y: 0 };
  const pD = L ? proyeksi(DEKAT, [L.penyangga[0].x, 7, L.penyangga[0].z]) : { x: 0, y: 0 };
  const pB = L ? proyeksi(DEKAT, [L.penyangga[1].x, 6.5, L.penyangga[1].z]) : { x: 0, y: 0 };
  // ujung-ujung jembatan saat dimiringkan (perkiraan posisi layar dari pusat rongga + angkat)
  const jb = (p: { x: number; z: number }, dy: number) => (L ? proyeksi(DEKAT, [p.x, 12 + dy, p.z]) : { x: 0, y: 0 });

  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Fonts />
      {/* kartu foto intraoral */}
      <div style={{ position: "absolute", left: KX, top: KY, width: KW, height: KH, borderRadius: 34, overflow: "hidden", boxShadow: "0 18px 40px rgba(60,20,10,.22)", background: "radial-gradient(ellipse at 50% 40%, #6E2B33, #2A0D11 78%)" }}>
        {aset && (d < 31 ? <Kanvas aset={aset} s={s} /> : (
          <>
            <Kanvas aset={aset} s={sebelum} />
            <Kanvas aset={aset} s={{ ...sebelum, bentuk: 1, jembatan: { angkat: 0, miring: 0, op: 1 } }} clip={`inset(0 0 0 ${(1 - sapu) * 100}%)`} />
          </>
        ))}
        {d >= 31 && sapu > 0 && sapu < 1 && <div style={{ position: "absolute", top: 0, bottom: 0, left: (1 - sapu) * KW - 3, width: 6, background: "#FFFDF7", boxShadow: "0 0 10px rgba(0,0,0,.4)" }} />}
        <div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse at 50% 45%, transparent 62%, rgba(20,5,8,.45) 100%)", pointerEvents: "none" }} />
      </div>
      {d >= 31 && <Tag teks="Sebelum" opacity={e(31.2, 31.7) * (1 - e(33.6, 34.0))} />}
      {d >= 31 && <Tag teks="Sesudah" kanan opacity={e(34.2, 34.7)} />}

      {/* adegan 1 */}
      <Tunjuk dari={{ x: titikHilang.x - 250, y: KY + 150 }} ke={titikHilang} teks="Geraham hilang" a={3.4} b={6.0} />
      <Teks isi="Satu gigi geraham hilang. Bagaimana jembatan gigi mengisi ruang ini?" kunci={["jembatan gigi"]} a={0.4} b={6.0} />
      {/* adegan 2 */}
      <Tunjuk dari={{ x: pD.x - 120, y: KY + 120 }} ke={pD} teks="Penyangga depan" a={6.4} b={9.0} />
      <Tunjuk dari={{ x: pB.x - 160, y: KY + 120 }} ke={pB} teks="Penyangga belakang" a={8.7} b={10.6} />
      <Teks isi="Dua gigi di sebelah ruang kosong dikikis sedikit agar lebih kecil, menjadi penyangga jembatan permanen." kunci={["dikikis sedikit", "penyangga"]} a={6.2} b={13.0} ukuran={52} />
      {/* adegan 3 */}
      <Teks isi="Ini bentuk jembatannya: tiga gigi menyatu jadi satu." kunci={["satu."]} a={13.3} b={16.4} />
      {L && <Tunjuk dari={{ x: KX + 200, y: KY + KH - 120 }} ke={jb(L.penyangga[0], -1.5)} teks="Mahkota penyangga" a={16.6} b={18.9} />}
      {L && <Tunjuk dari={{ x: KX + KW - 260, y: KY + KH - 120 }} ke={jb(L.penyangga[1], -1.5)} teks="Mahkota penyangga" a={16.9} b={18.9} />}
      {L && <Tunjuk dari={{ x: KX + KW / 2, y: KY + KH - 100 }} ke={jb(L.hilang, -3.5)} teks="Gigi pengganti" a={19.1} b={21.8} />}
      {/* adegan 4 */}
      <Teks isi="Jembatan direkatkan pada dua gigi penyangga. Bagian tengah menggantikan geraham yang hilang." kunci={["direkatkan", "menggantikan"]} a={22.3} b={31.0} ukuran={54} />
      {/* adegan 5 */}
      <Teks isi="Apakah jembatan gigi cocok untuk Anda? Dokter perlu memeriksa kondisi gigi penyangga dan gusi terlebih dahulu." kunci={["cocok untuk Anda?"]} a={31.4} b={40.4} ukuran={52} />

      <Logo />
      <Grain />
    </AbsoluteFill>
  );
};
