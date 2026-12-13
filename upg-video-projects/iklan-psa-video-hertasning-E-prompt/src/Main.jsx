// Komposisi Edit Rekaman UPG Video (Remotion). Diadaptasi dari template skill `shortform-edit`.
// Overlay didesain di kanvas 1080x1920 lalu di-scale ke resolusi footage (S = lebar / 1080).
// Isi proyek cukup lewat src/timeline.js; file ini jarang perlu diubah.
import {AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {ALAMAT, AUDIO, CAPTIONS, CUTS, END_CARD_SEC, HOOK, INFO, LABELS, LOGO_BUG, MUSIC, PROMO, WA, totalSec} from './timeline.js';

const W = 1080, H = 1920;
const C = {or: '#FA7209', yl: '#F8C000', or2: '#CF6515', ink: '#2A2A2A', bg: '#FFF7EF'};
const FONT = 'Nunito, sans-serif';
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const prog = (t, a, b) => interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const fade = (t, from, to, d = 0.25) => Math.min(prog(t, from, from + d), 1 - prog(t, to - d, to));

const fontFace = `
@font-face{font-family:Nunito;font-weight:600;src:url(${staticFile('fonts/nunito-latin-600-normal.woff2')}) format("woff2")}
@font-face{font-family:Nunito;font-weight:800;src:url(${staticFile('fonts/nunito-latin-800-normal.woff2')}) format("woff2")}
@font-face{font-family:Nunito;font-weight:900;src:url(${staticFile('fonts/nunito-latin-900-normal.woff2')}) format("woff2")}
@font-face{font-family:"Courier Prime";font-weight:700;src:url(${staticFile('fonts/courier-prime-latin-700-normal.woff2')}) format("woff2")}`;
const MONO = '"Courier Prime", monospace';

// Subtitle S1 (keputusan Dir 1 Des 2026, semua jalur): kalimat tampil utuh & diam, putih bergaris tepi gelap, kata kunci (hl) oranye.
const OUTLINE = '0 0 2px #141414, 3px 3px 0 #141414, -3px -3px 0 #141414, 3px -3px 0 #141414, -3px 3px 0 #141414, 0 4px 0 #141414, 0 -4px 0 #141414, 4px 0 0 #141414, -4px 0 0 #141414, 0 6px 14px rgba(0,0,0,.45)';
const Word = ({w}) => <span style={{display: 'inline-block', margin: '0 8px', fontSize: 72, fontWeight: 900, lineHeight: 1.2,
	color: w.hl ? C.or : '#fff', textShadow: OUTLINE}}>{w.text}</span>;
const Captions = ({t}) => {
	const g = CAPTIONS.find((c) => t >= c.from && t < c.to);
	if (!g) return null;
	return <div style={{position: 'absolute', left: 90, right: 150, top: 1030, textAlign: 'center'}}>{g.words.map((w, i) => <Word key={i} w={w} />)}</div>;
};

// Label = kertas sobek + selotip + teks mesin ketik berstabilo oranye (keputusan Dir 1 Des 2026, semua jalur). l.top = label kecil oranye (opsional).
const SOBEK = 'polygon(0% 6%, 8% 1%, 17% 5%, 27% 0%, 38% 4%, 49% 1%, 60% 5%, 71% 0%, 82% 4%, 92% 1%, 100% 5%, 99% 50%, 100% 95%, 90% 100%, 79% 96%, 68% 100%, 57% 95%, 46% 99%, 35% 95%, 24% 100%, 13% 96%, 3% 100%, 0% 94%, 1% 50%)';
// Konsep C: label kertas dua baris di kiri atas (ritme referensi), baris 2 berstabilo oranye.
const Label = ({l, t}) => {
	const a = fade(t, l.from, l.to, 0.3);
	if (a <= 0) return null;
	const row = (txt, hl, d) => {
		const k = prog(t, l.from + d, l.from + d + 0.35);
		return <div style={{display: 'inline-block', background: '#FFFDF7', clipPath: SOBEK, padding: '10px 30px 12px', marginTop: 10, opacity: k, transform: `translateX(${(1 - k) * -30}px)`}}>
			<span style={{fontFamily: MONO, fontWeight: 700, fontSize: 52, color: C.ink, padding: '0 6px',
				background: hl ? 'linear-gradient(transparent 38%, rgba(250,114,9,.47) 38%, rgba(250,114,9,.47) 92%, transparent 92%)' : 'none'}}>{txt}</span></div>;
	};
	return <div style={{position: 'absolute', left: 60, top: 400, opacity: a, filter: 'drop-shadow(0 6px 10px rgba(0,0,0,.25))'}}>
		<div>{row(l.l1, false, 0)}</div><div>{row(l.l2, true, 0.15)}</div></div>;
};

const Info = ({t}) => {
	if (!INFO) return null;
	const a = fade(t, INFO.from, INFO.to, 0.35);
	if (a <= 0) return null;
	const HL = 'linear-gradient(transparent 30%, rgba(250,114,9,.55) 30%, rgba(250,114,9,.55) 92%, transparent 92%)';
	return <div style={{position: 'absolute', left: 110, width: 860, top: INFO.top ?? 380, opacity: a, transform: `translateY(${(1 - a) * 40}px)`, filter: 'drop-shadow(0 14px 24px rgba(0,0,0,.25))'}}>
		<div style={{background: '#FFFDF7', clipPath: SOBEK, padding: '50px 60px 56px', color: C.ink}}>
			<div style={{fontWeight: 800, fontSize: 36}}>PSA di UPG Hertasning, mulai</div>
			{INFO.rows.map(([k, v], i) => {
				const r = prog(t, INFO.from + 0.3 + i * 0.25, INFO.from + 0.65 + i * 0.25);
				return <div key={i} style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: i ? 14 : 26, opacity: r, transform: `translateX(${(1 - r) * -24}px)`}}>
					<span style={{fontWeight: 800, fontSize: 50}}>{k}</span>
					<span style={{fontWeight: 900, fontSize: 60, padding: '0 12px', background: HL}}>{v}</span></div>;
			})}
			<div style={{fontWeight: 800, fontSize: 30, marginTop: 26}}>Harga tergantung kondisi gigi · S&K berlaku</div>
		</div>
	</div>;
};

const Promo = ({t}) => {
	if (!PROMO) return null;
	const a = fade(t, PROMO.from, PROMO.to, 0.35);
	if (a <= 0) return null;
	return (
		<div style={{position: 'absolute', left: 0, right: 0, top: 400, display: 'flex', justifyContent: 'center', opacity: a, transform: `translateY(${(1 - a) * 40}px)`}}>
			<div style={{position: 'relative', transform: 'rotate(-1.5deg)', filter: 'drop-shadow(0 12px 18px rgba(0,0,0,.3))'}}>
				<div style={{background: '#FFFDF7', clipPath: SOBEK, padding: '46px 70px 52px', width: 820, textAlign: 'center', color: C.ink}}>
					<div style={{fontWeight: 900, fontSize: 40, letterSpacing: 0.5, whiteSpace: 'nowrap'}}>{PROMO.title}</div>
					<div style={{fontWeight: 800, fontSize: 44, marginTop: 14}}>{PROMO.pre}</div>
					<div style={{display: 'inline-block', marginTop: 6, fontWeight: 900, fontSize: 104, lineHeight: 1.15, padding: '0 18px',
						background: 'linear-gradient(transparent 30%, rgba(250,114,9,.55) 30%, rgba(250,114,9,.55) 92%, transparent 92%)'}}>{PROMO.price}</div>
					<div style={{fontWeight: 800, fontSize: 32, marginTop: 22}}>{PROMO.note}</div>
				</div>
				<div style={{position: 'absolute', left: '42%', top: -16, width: 150, height: 42, background: 'rgba(236,224,196,.9)', transform: 'rotate(-4deg)'}} />
			</div>
		</div>
	);
};

const Hook = ({t}) => {
	if (!HOOK) return null;
	const a = fade(t, HOOK.from, HOOK.to, 0.2);
	if (a <= 0) return null;
	return <div style={{position: 'absolute', left: 60, right: 120, top: 520, textAlign: 'center', opacity: a}}>
		{HOOK.lines.map(([s, hl], i) => <div key={i} style={{fontWeight: 900, fontSize: 92, lineHeight: 1.12, color: hl ? C.or : '#fff', textShadow: OUTLINE}}>{s}</div>)}
	</div>;
};

// Logo UPG oranye mendatar di kiri atas, tampil sepanjang video sebagai cap UPG (keputusan Dir 1 Des 2026, semua jalur).
const LogoBug = () => (
	<Img src={staticFile('logo-upg-mendatar.png')} style={{position: 'absolute', left: 60, top: 160, width: 270,
		filter: 'drop-shadow(0 1px 2px rgba(0,0,0,.45)) drop-shadow(0 2px 8px rgba(0,0,0,.25))'}} />
);

// Kartu penutup jalur rekaman (iklan/rekaman Dir): tombol WA gelap #2A2A2A teks putih, sama dengan tombol WA desain grafis (audit antislop 002 no 2, 13).
// WA wajib diisi dari skill cabang (Hertasning 0896-7341-5806 / Antang 0895-1013-2102); tanpa nilai bawaan supaya cabang tidak tertukar.
const EndCard = ({t0, t}) => {
	if (!WA || !String(WA).trim()) throw new Error('WA kosong di src/timeline.js.');
	const a = prog(t, t0, t0 + 0.4);
	return (
		<AbsoluteFill style={{background: C.or, alignItems: 'center', clipPath: `inset(${(1 - a) * 100}% 0 0 0)`}}>
			<Img src={staticFile('logo-upg-mendatar-putih.png')} style={{marginTop: 520, width: 600}} />
			<div style={{marginTop: 110, fontWeight: 900, fontSize: 64, color: C.ink}}>Konsultasikan kondisi gigimu</div>
			<div style={{marginTop: 50, background: C.ink, color: '#fff', fontWeight: 900, fontSize: 50, borderRadius: 999, padding: '22px 56px'}}>BOOKING KONSULTASI SEKARANG</div>
			<div style={{marginTop: 50, fontWeight: 900, fontSize: 64, color: C.ink}}>WA {WA}</div>
			<div style={{marginTop: 50, fontWeight: 800, fontSize: 40, color: C.ink}}>UPG Dental Care Hertasning</div>
			<div style={{marginTop: 10, fontWeight: 800, fontSize: 36, color: C.ink}}>{ALAMAT}</div>
			<div style={{marginTop: 10, fontWeight: 800, fontSize: 36, color: C.ink}}>IG @upg.dentalcare</div>
		</AbsoluteFill>
	);
};

export const Main = () => {
	const frame = useCurrentFrame();
	const {fps, width, durationInFrames} = useVideoConfig();
	const t = frame / fps;
	const S = width / W;
	const cutsEnd = CUTS.reduce((a, c) => a + c.dur, 0);
	let acc = 0;
	return (
		<AbsoluteFill style={{backgroundColor: '#000', fontFamily: FONT}}>
			<style>{fontFace}</style>
			{CUTS.map((c, i) => {
				const from = Math.round(acc * fps);
				acc += c.dur;
				return (
					<Sequence key={i} from={from} durationInFrames={Math.round(c.dur * fps)}>
						<OffthreadVideo muted src={staticFile('footage.mp4')} startFrom={Math.round(c.src * fps)} />
					</Sequence>
				);
			})}
			<AbsoluteFill>
				<div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, transform: `scale(${S})`, transformOrigin: '0 0'}}>
					{t < cutsEnd && LABELS.map((l, i) => <Label key={i} l={l} t={t} />)}
					{t < cutsEnd && <Promo t={t} />}
					{t < cutsEnd && <Hook t={t} />}
					{t < cutsEnd && <Info t={t} />}
					{t < cutsEnd && <Captions t={t} />}
					{t < cutsEnd && LOGO_BUG && <LogoBug t={t} />}
					{END_CARD_SEC > 0 && t >= cutsEnd - 0.4 && <EndCard t0={cutsEnd - 0.4} t={t} />}
				</div>
			</AbsoluteFill>
			{AUDIO && <Audio src={staticFile(AUDIO)} />}
			{MUSIC && (
				<Audio src={staticFile(MUSIC.file)} loop
					volume={(f) => MUSIC.volume * interpolate(f, [0, 15, durationInFrames - 45, durationInFrames - 1], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
			)}
		</AbsoluteFill>
	);
};

export const _totalSec = totalSec;
