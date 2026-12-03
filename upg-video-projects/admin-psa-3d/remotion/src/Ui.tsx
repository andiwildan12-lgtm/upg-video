// Lapisan tampilan: latar krem bernapas, label kertas, subtitle S1 (latar terang), logo, penunjuk, grain + vignette tipis.
import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { theme } from "./theme";

const C = theme.colors;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Fonts: React.FC = () => (
  <style>{`
@font-face{font-family:Nunito;font-weight:800;src:url(${staticFile("aset/nunito-latin-800-normal.woff2")})}
@font-face{font-family:Nunito;font-weight:900;src:url(${staticFile("aset/nunito-latin-900-normal.woff2")})}
@font-face{font-family:"Courier Prime";font-weight:700;src:url(${staticFile("aset/courier-prime-latin-700-normal.woff2")})}`}</style>
);

// latar: krem + 2 bias oranye sangat lembut yang bergerak pelan (bukan latar polos)
export const Latar: React.FC = () => {
  const f = useCurrentFrame();
  const d1 = Math.sin(f / 70) * 40, d2 = Math.cos(f / 90) * 30;
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <div style={{ position: "absolute", width: 1300, height: 1300, borderRadius: "50%", top: 280, left: -110 + d1, filter: "blur(60px)", background: `radial-gradient(circle, ${C.bgAlt}, transparent 62%)` }} />
      <div style={{ position: "absolute", width: 900, height: 900, borderRadius: "50%", bottom: -260, right: -300 - d2, filter: "blur(80px)", background: `radial-gradient(circle, rgba(250,114,9,.10), transparent 65%)` }} />
    </AbsoluteFill>
  );
};

export const Grain: React.FC = () => {
  const f = useCurrentFrame();
  const noise = `url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='220' height='220' filter='url(%23n)' opacity='0.5'/%3E%3C/svg%3E")`;
  return <AbsoluteFill style={{ pointerEvents: "none", backgroundImage: noise, backgroundSize: "220px", backgroundPosition: `${(f * 7) % 220}px ${(f * 13) % 220}px`, opacity: 0.04, mixBlendMode: "multiply" }} />;
};

export const Vignette: React.FC = () => (
  <AbsoluteFill style={{ pointerEvents: "none", background: "radial-gradient(ellipse at center, transparent 60%, rgba(90,50,20,0.10) 100%)" }} />
);

export const Logo: React.FC<{ putih?: boolean }> = ({ putih }) => (
  <Img src={staticFile(putih ? "aset/logo-upg-mendatar-putih.png" : "aset/logo-upg-mendatar.png")} style={{ position: "absolute", left: 60, top: 160, width: 270 }} />
);

// masuk (pegas: opacity + naik + skala), keluar lebih cepat (10 frame)
const useMasukKeluar = (mulai: number, selesai: number) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = spring({ frame: f - mulai, fps, config: theme.spring.smooth });
  const k = interpolate(f, [selesai - 10, selesai], [0, 1], { ...clamp, easing: theme.ease.in });
  return { p, k };
};

export const LabelKertas: React.FC<{ kecil: string; utama: string; mulai: number; selesai: number }> = ({ kecil, utama, mulai, selesai }) => {
  const { p, k } = useMasukKeluar(mulai, selesai);
  const f = useCurrentFrame();
  const napas = Math.sin(f / 22) * 0.6;
  return (
    <div style={{ position: "absolute", top: 330, left: "50%", opacity: p * (1 - k), transform: `translateX(-50%) translateY(${interpolate(p, [0, 1], [40, 0]) - 30 * k}px) rotate(${-2 + napas * 0.4}deg) scale(${interpolate(p, [0, 1], [0.92, 1])})`, filter: "drop-shadow(0 8px 10px rgba(0,0,0,.16))" }}>
      <div style={{ background: C.paper, padding: "18px 44px 22px", clipPath: "polygon(0% 6%,8% 1%,17% 5%,27% 0%,38% 4%,49% 1%,60% 5%,71% 0%,82% 4%,92% 1%,100% 5%,99% 50%,100% 95%,90% 100%,79% 96%,68% 100%,57% 95%,46% 99%,35% 95%,24% 100%,13% 96%,3% 100%,0% 94%,1% 50%)" }}>
        <div style={{ font: "900 36px Nunito", color: C.primaryDark, letterSpacing: 1 }}>{kecil}</div>
        <div style={{ font: '700 62px "Courier Prime"', color: C.ink, whiteSpace: "nowrap" }}>
          <span style={{ background: `linear-gradient(transparent 38%, ${C.stabilo} 38%, ${C.stabilo} 92%, transparent 92%)`, padding: "0 6px" }}>{utama}</span>
        </div>
      </div>
      <div style={{ position: "absolute", right: -16, top: -14, width: 140, height: 40, background: C.tape, transform: "rotate(-8deg)" }} />
    </div>
  );
};

// subtitle S1 untuk latar terang: satu kalimat utuh, diam; kata kunci oranye tua
export const Subtitle: React.FC<{ teks: string; kunci?: string; mulai: number; selesai: number; alas?: boolean }> = ({ teks, kunci, mulai, selesai, alas }) => {
  const { p, k } = useMasukKeluar(mulai, selesai);
  const isi = kunci && teks.includes(kunci) ? (
    <>
      {teks.split(kunci)[0]}
      <span style={{ color: C.primaryDark }}>{kunci}</span>
      {teks.split(kunci)[1]}
    </>
  ) : teks;
  return (
    <div style={{ position: "absolute", left: 90, right: 150, top: 1470, textAlign: "center", opacity: p * (1 - k), transform: `translateY(${interpolate(p, [0, 1], [24, 0])}px)` }}>
      {/* alas kertas hanya bila subtitle menumpuk di atas gambar ramai (adegan mulut) */}
      <span style={{ font: "900 58px/1.25 Nunito", color: C.ink, ...(alas ? { background: C.paper, padding: "6px 18px", borderRadius: 8, boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone", boxShadow: "0 6px 14px rgba(0,0,0,.10)" } : {}) }}>{isi}</span>
    </div>
  );
};

export const Penunjuk: React.FC<{ x: number; y: number; dx: number; dy: number; teks: string; mulai: number; selesai: number }> = ({ x, y, dx, dy, teks, mulai, selesai }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const garis = interpolate(f, [mulai, mulai + 14], [0, 1], { ...clamp, easing: theme.ease.out });
  const kartu = spring({ frame: f - mulai - 10, fps, config: theme.spring.snappy });
  const k = interpolate(f, [selesai - 10, selesai], [0, 1], clamp);
  const L = Math.hypot(dx, dy), a = (Math.atan2(dy, dx) * 180) / Math.PI;
  return (
    <div style={{ opacity: 1 - k }}>
      <div style={{ position: "absolute", left: x, top: y, width: L * garis, height: 4, background: C.ink, transformOrigin: "0 50%", transform: `rotate(${a}deg)` }} />
      <div style={{ position: "absolute", left: x - 15, top: y - 15, width: 22, height: 22, borderRadius: "50%", background: C.primary, border: `4px solid ${C.ink}`, transform: `scale(${garis})` }} />
      <div style={{ position: "absolute", left: dx < 0 ? undefined : x + dx - 10, right: dx < 0 ? 1080 - (x + dx + 10) : undefined, top: y + dy - 58, font: "900 40px Nunito", color: C.ink, background: C.paper, padding: "8px 20px 12px", borderRadius: 6, boxShadow: "0 6px 14px rgba(0,0,0,.12)", opacity: kartu, transform: `translateY(${interpolate(kartu, [0, 1], [14, 0])}px) scale(${interpolate(kartu, [0, 1], [0.9, 1])})`, whiteSpace: "nowrap" }}>{teks}</div>
    </div>
  );
};
