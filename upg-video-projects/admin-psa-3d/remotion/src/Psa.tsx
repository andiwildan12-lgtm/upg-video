// Komposisi: penjelasan PSA gigi geraham 3D untuk admin WA (Rancangan V2). Durasi adegan = perkiraan; disesuaikan audio nyata setelah ACC.
import React, { useEffect } from "react";
import { AbsoluteFill, Audio, Img, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { theme } from "./theme";
import { AKAR_POS, UJUNG_AKAR, ApexKlip, Geraham, GerahamProps, Handpiece, Irigasi, Jarum, Mulut, RubberDam, TARGET } from "./Geraham";
import { Fonts, Grain, Latar, LabelKertas, Logo, Penunjuk, Subtitle, Vignette } from "./Ui";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const W = 1080, H = 1920;
const C = theme.colors;

export const ADEGAN = [
  { id: "mulut", d: 5 }, { id: "anatomi", d: 6 }, { id: "radang", d: 6.5 }, { id: "bius", d: 4.5 }, { id: "akses", d: 4 },
  { id: "dam", d: 4.5 }, { id: "endomotor", d: 6 }, { id: "apex", d: 5.5 }, { id: "irigasi", d: 5 }, { id: "sementara", d: 6 },
  { id: "obturasi", d: 6 }, { id: "jadwal", d: 6 }, { id: "tutup", d: 4 },
] as const;
export const totalDetik = ADEGAN.reduce((a, s) => a + s.d, 0);
const SILANG = 8; // frame lebur antar-adegan
// narasi Denas (satu file): [awal, akhir] detik per adegan, dari stempel kata ElevenLabs
const NARASI: [number, number][] = [[0, 3.9], [3.95, 6.8], [6.82, 9.9], [10.05, 13.35], [13.5, 16.05], [16.15, 19.65], [19.75, 23.1], [23.12, 27.0], [27.1, 29.4], [29.5, 33.0], [33.02, 36.72], [36.74, 41.74], [41.78, 44.19]];
const JEDA_SUARA = (id: string) => (id === "mulut" ? 0.5 : 0.35);

const Kamera: React.FC<{ pos: [number, number, number]; lihat: [number, number, number] }> = ({ pos, lihat }) => {
  const { camera, gl } = useThree();
  useEffect(() => { gl.localClippingEnabled = true; }, [gl]);
  camera.position.set(...pos);
  camera.lookAt(...lihat);
  return null;
};
const Lampu: React.FC = () => (
  <>
    <hemisphereLight args={["#ffffff", "#F3D9C4", 0.9]} />
    <directionalLight position={[2.5, 4, 3.5]} intensity={1.1} />
    <directionalLight position={[-3, 1, -2]} intensity={0.5} color="#FFE2C8" />
  </>
);
const proyeksi = (p: [number, number, number], pos: [number, number, number], lihat: [number, number, number], putar = 0) => {
  const cam = new THREE.PerspectiveCamera(30, W / H, 0.05, 60);
  cam.position.set(...pos); cam.lookAt(...lihat); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  const v = new THREE.Vector3(...p).applyAxisAngle(new THREE.Vector3(0, 1, 0), putar).project(cam);
  return { x: ((v.x + 1) / 2) * W, y: ((1 - v.y) / 2) * H };
};

// layar apex locator (kartu 2D): batang naik sampai "APEX"
const LayarApex: React.FC<{ p: number; capai: number }> = ({ p, capai }) => (
  <div style={{ position: "absolute", left: 630, top: 1130, width: 300, opacity: p, transform: `translateY(${interpolate(p, [0, 1], [30, 0])}px) rotate(1.5deg)`, background: "#2A2A2A", borderRadius: 26, padding: "22px 24px 26px", boxShadow: "0 14px 30px rgba(0,0,0,.25)" }}>
    <div style={{ font: "900 30px Nunito", color: "#fff", marginBottom: 12 }}>Apex locator</div>
    <div style={{ display: "flex", gap: 8, alignItems: "flex-end", height: 120 }}>
      {Array.from({ length: 8 }).map((_, i) => {
        const on = capai * 8 > i;
        return <div key={i} style={{ flex: 1, height: 30 + i * 11, borderRadius: 4, background: on ? (i === 7 ? "#3CC46B" : C.primary) : "#4A4A4A" }} />;
      })}
    </div>
    <div style={{ marginTop: 12, font: "900 32px Nunito", color: capai >= 1 ? "#3CC46B" : "#BBBBBB" }}>{capai >= 1 ? "APEX" : "mengukur…"}</div>
  </div>
);

const DASAR: GerahamProps = { tembus: 1, lubang: 0, radang: 0, akses: 0, bersih: 0, obat: 0, bilas: 0, isi: 0, sementara: 0, akhir: 0, putar: 0 };
const KAM_POS: [number, number, number] = [0, 0.7, 13.4];
const LIHAT: [number, number, number] = [0, -0.35, 0];

const Adegan: React.FC<{ id: string; dur: number }> = ({ id, dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (a: number, b: number, e = theme.ease.inOut) => interpolate(f, [a * fps, b * fps], [0, 1], { ...clamp, easing: e });
  const sp = (d: number) => spring({ frame: f - d * fps, fps, config: theme.spring.smooth });
  const akhirF = dur * fps;
  const napas = Math.sin(f / 30) * 0.12;
  let g: GerahamProps = { ...DASAR, putar: -0.3 + napas };
  let pos: [number, number, number] = KAM_POS;
  let lihat = LIHAT;
  let alat: React.ReactNode = null, ui: React.ReactNode = null, adegan3d: React.ReactNode = null;
  const L = (kecil: string, utama: string) => <LabelKertas kecil={kecil} utama={utama} mulai={4} selesai={akhirF} />;
  const S = (teks: string, kunci?: string, a = 0.3) => <Subtitle teks={teks} kunci={kunci} mulai={a * fps} selesai={akhirF} alas={id === "mulut"} />;
  const kanal = (i: number): [number, number, number] => [AKAR_POS[i].x, 0, 0];
  // titik di sumbu saluran akar i, setinggi s dari leher (s negatif = ke arah ujung akar); alat ikut kemiringan akar
  const sumbu = (i: number, s: number): [number, number, number] => [AKAR_POS[i].x - s * Math.sin(AKAR_POS[i].rz), s * Math.cos(AKAR_POS[i].rz), 0];
  const ujung = (i: number) => sumbu(i, UJUNG_AKAR + 0.04);

  if (id === "mulut") {
    const m = t(0.6, 4.6);
    const awal = new THREE.Vector3(0, 12, 9.5), akhir = new THREE.Vector3(TARGET.x + 1.2, 3.8, TARGET.z + 5.2);
    const lihatAwal = new THREE.Vector3(0, 0, -1.0), lihatAkhir = new THREE.Vector3(TARGET.x, 0.2, TARGET.z);
    const cp = awal.clone().lerp(akhir, m).toArray() as [number, number, number];
    const cl = lihatAwal.clone().lerp(lihatAkhir, m).toArray() as [number, number, number];
    adegan3d = (
      <ThreeCanvas width={W} height={H} camera={{ fov: 30, position: cp }} gl={{ preserveDrawingBuffer: true }}>
        <Kamera pos={cp} lihat={cl} />
        <Lampu />
        <Mulut redup={t(3.2, 4.8)} sorot={t(1.5, 3)} />
      </ThreeCanvas>
    );
    ui = <>{L("GERAHAM", "Ini prosesnya")}{S("Gigimu disarankan perawatan saluran akar?", "perawatan saluran akar?", 0.5)}</>;
  }
  if (id === "anatomi") {
    g = { ...g, tembus: t(0.3, 1.8, theme.ease.out) };
    pos = [0, 0.7, 13.4 - 0.8 * t(0, 6)];
    const pt = proyeksi([-0.27, -0.7, 0.05], pos, lihat, g.putar);
    ui = <>{L("GIGI GERAHAM", "Punya beberapa akar")}<Penunjuk x={pt.x} y={pt.y} dx={-150} dy={70} teks="Saraf" mulai={2.2 * fps} selesai={akhirF} />{S("Di dalam akarnya ada saluran berisi saraf.", "saluran")}</>;
  }
  if (id === "radang") {
    g = { ...g, lubang: 0.3 + 0.7 * t(0, 1.5, theme.ease.out), radang: t(1.2, 2.8) };
    const pt = proyeksi([0.24, 0.86, 0.25], pos, lihat, g.putar);
    ui = <>{L("LUBANG DALAM", "Saraf meradang")}<Penunjuk x={pt.x} y={pt.y} dx={200} dy={40} teks="Lubang" mulai={0.8 * fps} selesai={akhirF} />{S("Lubang dalam bisa membuat saraf meradang dan sakit.", "meradang")}</>;
  }
  if (id === "bius") {
    g = { ...g, lubang: 1, radang: 1 };
    alat = <Jarum masuk={sp(0.5)} />;
    ui = <>{L("LANGKAH 1", "Periksa & bius")}{S("Dokter memeriksa, dan bila perlu memberi bius lokal.", "bius lokal.")}</>;
  }
  if (id === "akses") {
    const m = sp(0.2);
    const naik = t(3.2, 4, theme.ease.in);
    g = { ...g, lubang: 1, radang: 1, akses: t(0.8, 3) };
    alat = <Handpiece at={[0, 1.25 + 1.4 * (1 - m) + 1.5 * naik, 0]} putaran={f * 0.6} panjangAlat={0.32} />;
    ui = <>{L("LANGKAH 2", "Buka jalan masuk")}{S("Lalu dibuat jalan masuk ke saluran akar.", "jalan masuk")}</>;
  }
  if (id === "dam") {
    g = { ...g, tembus: 0, akses: 1 };
    pos = [0, 5.8 - 1.0 * t(0, 4.5), 12.2];
    lihat = [0, -0.2, 0];
    alat = <RubberDam muncul={sp(0.4)} />;
    ui = <>{L("PENGAMAN", "Rubber dam")}{S("Bisa dipasang karet pengaman agar ludah dan kuman tidak masuk.", "tidak masuk.")}</>;
  }
  if (id === "endomotor") {
    const sat = f < 3 * fps ? 0 : 1;
    const loc = sat === 0 ? f : f - 3 * fps;
    const masuk = interpolate(loc, [0, 0.9 * fps, 2.3 * fps, 2.9 * fps], [0, 1, 1, 0], { ...clamp, easing: theme.ease.inOut });
    g = { ...g, akses: 1, radang: 1 - t(0, 5), bersih: t(0.4, 5.6) };
    alat = <Handpiece at={sumbu(sat, 1.0 + 1.5 * (1 - masuk))} miring={AKAR_POS[sat].rz} putaran={f * 0.9} panjangAlat={2.6} endo />;
    pos = [0, 0.7, 13.4 - 1.0 * t(0, 6)];
    ui = <>{L("LANGKAH 3", "Dibersihkan endomotor")}{S("Setiap saluran dibersihkan dengan alat putar endomotor.", "endomotor.")}</>;
  }
  if (id === "apex") {
    const masuk = sp(0.2);
    const capai = t(1.2, 3.6, theme.ease.out);
    g = { ...g, akses: 1, bersih: 1 };
    alat = <><Handpiece at={sumbu(1, 1.0 + 1.5 * (1 - masuk))} miring={AKAR_POS[1].rz} putaran={0} panjangAlat={2.6} endo /><ApexKlip muncul={sp(0.6)} capai={capai >= 1 ? 1 : capai * 0.3} at={sumbu(1, 0)} ujung={ujung(1)} /></>;
    ui = <>{L("LANGKAH 4", "Ukur panjang saluran")}<LayarApex p={sp(0.8)} capai={capai} />{S("Panjang saluran diukur dengan apex locator, sampai ujung akar.", "apex locator,")}</>;
  }
  if (id === "irigasi") {
    g = { ...g, akses: 1, bersih: 1, bilas: t(0.8, 3) };
    alat = <Irigasi masuk={sp(0.2)} alir={t(0.8, 1.6) * (1 - t(4.2, 5))} at={kanal(0)} titik={(s: number) => sumbu(0, s)} miring={AKAR_POS[0].rz} f={f} />;
    ui = <>{L("LANGKAH 5", "Dibilas")}{S("Saluran dibilas dengan cairan pembersih.", "dibilas")}</>;
  }
  if (id === "sementara") {
    g = { ...g, akses: 1, bersih: 1, bilas: 1, obat: t(0.4, 2), sementara: sp(2.6) };
    ui = <>{L("BELUM KERING?", "Obat & tambalan sementara")}{S("Gigi diberi obat, lalu lanjut di kunjungan berikutnya.", "kunjungan berikutnya.")}</>;
  }
  if (id === "obturasi") {
    g = { ...g, akses: 1, bersih: 1, bilas: 1, isi: t(0.4, 3.6), akhir: sp(3.9) };
    ui = <>{L("LANGKAH 6", "Diisi & ditambal")}{S("Semua saluran diisi rapat, lalu ditutup tambalan akhir.", "tambalan akhir.")}</>;
  }
  if (id === "jadwal") {
    const kiri: GerahamProps = { ...DASAR, akses: 1, bersih: 1, obat: 1, sementara: 1, putar: napas };
    const kanan: GerahamProps = { ...DASAR, akses: 1, bersih: 1, isi: 1, akhir: 1, putar: -napas };
    const pa = sp(0.2), pb = sp(0.5);
    adegan3d = (
      <ThreeCanvas width={W} height={H} camera={{ fov: 30, position: [0, 0.7, 15.5] }} gl={{ preserveDrawingBuffer: true }}>
        <Kamera pos={[0, 0.7, 15.5]} lihat={LIHAT} />
        <Lampu />
        <Geraham {...kiri} posisi={[-1.0, -0.4 * (1 - pa), 0]} skala={0.68 * pa} />
        <Geraham {...kanan} posisi={[1.0, -0.4 * (1 - pb), 0]} skala={0.68 * pb} />
      </ThreeCanvas>
    );
    ui = (
      <>
        {L("JANGAN BERHENTI", "Sampai tambalan akhir")}
        <div style={{ position: "absolute", left: 0, right: 0, top: 1290, display: "flex", gap: 150, justifyContent: "center" }}>
          {["Sementara", "Akhir"].map((x, i) => {
            const p = sp(0.9 + i * 0.15);
            return <div key={x} style={{ background: C.paper, padding: "14px 30px 18px", font: "900 44px Nunito", color: C.ink, boxShadow: "0 8px 16px rgba(0,0,0,.12)", opacity: p, transform: `translateY(${interpolate(p, [0, 1], [30, 0])}px) rotate(${i ? 1.5 : -1.5}deg)` }}>{x}</div>;
          })}
        </div>
        {S("Jumlah kunjungan tergantung kondisi gigi. Datang sesuai jadwal sampai selesai.", "sampai selesai.")}
      </>
    );
  }
  if (id === "tutup") {
    const sapu = interpolate(f, [0, 0.5 * fps], [1920, 0], { ...clamp, easing: theme.ease.out });
    const p = sp(0.4), q = sp(0.7), r = sp(1.0);
    return (
      <AbsoluteFill>
        <AbsoluteFill style={{ background: C.primary, transform: `translateY(${sapu}px)` }} />
        <Img src={staticFile("aset/logo-upg-mendatar-putih.png")} style={{ position: "absolute", left: "50%", top: 640, width: 420, opacity: p, transform: `translateX(-50%) translateY(${interpolate(p, [0, 1], [30, 0])}px)` }} />
        <div style={{ position: "absolute", left: 100, right: 100, top: 880, textAlign: "center", font: "900 66px/1.2 Nunito", color: C.ink, opacity: q, transform: `translateY(${interpolate(q, [0, 1], [30, 0])}px)` }}>Ada yang ingin ditanyakan?</div>
        <div style={{ position: "absolute", left: "50%", top: 1120, background: "#fff", color: C.ink, font: "900 44px Nunito", padding: "22px 48px", borderRadius: 999, whiteSpace: "nowrap", opacity: r, transform: `translateX(-50%) scale(${interpolate(r, [0, 1], [0.85, 1])})` }}>Balas chat ini</div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill>
      {adegan3d ?? (
        <ThreeCanvas width={W} height={H} camera={{ fov: 30, position: pos }} gl={{ preserveDrawingBuffer: true }}>
          <Kamera pos={pos} lihat={lihat} />
          <Lampu />
          <Geraham {...g} />
          {/* alat ikut putaran gigi supaya tetap tepat di saluran */}
          <group rotation={[0, g.putar, 0]}>{alat}</group>
        </ThreeCanvas>
      )}
      {ui}
    </AbsoluteFill>
  );
};

// lebur masuk tiap adegan (kecuali pertama) supaya perpindahan halus
const Lebur: React.FC<{ aktif: boolean; children: React.ReactNode }> = ({ aktif, children }) => {
  const f = useCurrentFrame();
  const o = aktif ? interpolate(f, [0, SILANG], [0, 1], { ...clamp, easing: theme.ease.out }) : 1;
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};

export const Psa: React.FC = () => {
  const { fps } = useVideoConfig();
  let mulai = 0;
  return (
    <AbsoluteFill>
      <Fonts />
      <Latar />
      {ADEGAN.map((s, i) => {
        const from = Math.round(mulai * fps), dur = Math.round(s.d * fps);
        mulai += s.d;
        return (
          <Sequence key={s.id} from={i ? from - SILANG : from} durationInFrames={dur + (i ? SILANG : 0)} name={s.id}>
            <Lebur aktif={i > 0}><Adegan id={s.id} dur={s.d + (i ? SILANG / fps : 0)} /></Lebur>
            {s.id !== "tutup" && <Logo />}
          </Sequence>
        );
      })}
      {(() => {
        let t0 = 0;
        return ADEGAN.map((s, i) => {
          const awal = t0 + JEDA_SUARA(s.id); t0 += s.d;
          const [a, b] = NARASI[i];
          return (
            <Sequence key={"suara-" + s.id} from={Math.round(awal * fps)} durationInFrames={Math.ceil((b - a) * fps) + 1} name={"suara " + s.id}>
              <Audio src={staticFile("narasi.mp3")} startFrom={Math.round(a * fps)} endAt={Math.ceil(b * fps)} />
            </Sequence>
          );
        });
      })()}
      <Grain />
      <Vignette />
    </AbsoluteFill>
  );
};
