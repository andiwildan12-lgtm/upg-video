// Komposisi Edit Rekaman UPG Video (Remotion). Diadaptasi dari template skill `shortform-edit`.
// Overlay didesain di kanvas 1080x1920 lalu di-scale ke resolusi footage (S = lebar / 1080).
// Isi proyek cukup lewat src/timeline.js; file ini jarang perlu diubah.
import {AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {CAPTIONS, CUTS, END_CARD_SEC, LABELS, LOGO_BUG, MUSIC, PROMO, WA, totalSec} from './timeline.js';

const W = 1080, H = 1920;
const C = {or: '#FA7209', yl: '#F8C000', or2: '#CF6515', ink: '#2A2A2A', bg: '#FFF7EF'};
const FONT = 'Poppins, sans-serif';
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const prog = (t, a, b) => interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const fade = (t, from, to, d = 0.25) => Math.min(prog(t, from, from + d), 1 - prog(t, to - d, to));

const fontFace = `
@font-face{font-family:Poppins;font-weight:600;src:url(${staticFile('fonts/poppins-latin-600-normal.woff2')}) format("woff2")}
@font-face{font-family:Poppins;font-weight:800;src:url(${staticFile('fonts/poppins-latin-700-normal.woff2')}) format("woff2")}
@font-face{font-family:Poppins;font-weight:900;src:url(${staticFile('fonts/poppins-latin-800-normal.woff2')}) format("woff2")}`;

// Subtitle (gaya baku 1 Jan 2027): kotak gelap transparan, kata kunci (hl) oranye muda, jangkar bawah y 1520.
const Captions = ({t}) => {
	const g = CAPTIONS.find((c) => t >= c.from && t < c.to);
	if (!g) return null;
	return <div style={{position: 'absolute', left: 120, right: 120, bottom: 400, textAlign: 'center'}}>
		<span style={{display: 'inline-block', background: 'rgba(31,31,31,.77)', color: '#fff', fontWeight: 600, fontSize: 50, lineHeight: 1.35, padding: '12px 26px', borderRadius: 12}}>
			{g.words.map((w, i) => <span key={i} style={{color: w.hl ? '#FF9A4D' : '#fff'}}>{i ? ' ' : ''}{w.text}</span>)}</span></div>;
};

// Label tahap: kotak krem kecil di bawah logo, lurus. pos "center" = judul di dada, baris terakhir di kotak oranye tua.
const Label = ({l, t}) => {
	const a = fade(t, l.from, l.to);
	if (a <= 0) return null;
	const gerak = {opacity: a, transform: `translateY(${(1 - a) * 26}px)`};
	if (l.pos === 'center') {
		const ls = l.text.split('\n');
		return <div style={{position: 'absolute', left: 0, right: 0, top: 1010, textAlign: 'center', ...gerak}}>{ls.map((ln, j) => (
			<div key={j} style={{fontWeight: 900, fontSize: 80, lineHeight: 1.25, color: '#fff'}}>{ls.length > 1 && j === ls.length - 1
				? <span style={{display: 'inline-block', background: '#C65A00', padding: '4px 30px 8px', transform: 'rotate(-1.6deg)'}}>{ln}</span>
				: <span style={{textShadow: '0 0 14px rgba(0,0,0,.8), 0 4px 10px rgba(0,0,0,.8)'}}>{ln}</span>}</div>))}</div>;
	}
	return <div style={{position: 'absolute', left: 64, top: 282, maxWidth: 820, background: '#FFF8EE', color: C.ink, fontWeight: 800, fontSize: 40, lineHeight: 1.4, padding: '10px 24px', borderRadius: 12, ...gerak}}>{l.text}</div>;
};

const Promo = ({t}) => {
	if (!PROMO) return null;
	const a = fade(t, PROMO.from, PROMO.to, 0.35);
	if (a <= 0) return null;
	const top = PROMO.pos === 'center' ? 560 : 280;
	const pp = prog(t, PROMO.from + 0.35, PROMO.from + 0.8);
	return (
		<div style={{position: 'absolute', left: 110, width: 820, top, opacity: a, transform: `translateY(${(1 - a) * 80}px)`,
			borderRadius: 48, background: `linear-gradient(160deg, ${C.or} 0%, #F8A100 60%, ${C.yl} 100%)`,
			boxShadow: '0 24px 60px rgba(0,0,0,.35)', color: '#fff', textAlign: 'center', padding: '44px 30px 34px'}}>
			<div style={{fontWeight: 900, fontSize: 66, letterSpacing: 3, lineHeight: 1.05}}>{PROMO.title}</div>
			<div style={{margin: '26px auto 0', width: 660, borderRadius: 34, background: '#fff', color: C.or, fontWeight: 900, fontSize: 112,
				lineHeight: 1.3, transform: `scale(${0.6 + 0.4 * pp})`, opacity: pp}}>{PROMO.price}</div>
			{(PROMO.lines || []).map((s, i) => <div key={i} style={{marginTop: 18, fontWeight: 900, fontSize: 56}}>{s}</div>)}
			{PROMO.note && <div style={{marginTop: 18, fontWeight: 600, fontSize: 32}}>{PROMO.note}</div>}
		</div>
	);
};

// Logo mendatar putih kiri atas sepanjang video.
const LogoBug = () => (
	<Img src={staticFile('logo-upg-mendatar-putih.png')} style={{position: 'absolute', left: 64, top: 170, width: 290, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,.53))'}} />
);

// Kartu penutup jalur rekaman (iklan/rekaman Dir): tombol WA gelap #2A2A2A teks putih, sama dengan tombol WA desain grafis (audit antislop 002 no 2, 13).
// WA wajib diisi dari skill cabang (Hertasning 0896-7341-5806 / Antang 0895-1013-2102); tanpa nilai bawaan supaya cabang tidak tertukar.
const EndCard = ({t0, t}) => {
	if (!WA || !String(WA).trim()) throw new Error('WA kosong di src/timeline.js. Isi WA cabang dari skill cabang (Hertasning 0896-7341-5806 / Antang 0895-1013-2102), atau set END_CARD_SEC = 0.');
	const a = prog(t, t0, t0 + 0.5);
	return (
		<AbsoluteFill style={{background: C.bg, opacity: a, alignItems: 'center'}}>
			<div style={{marginTop: 380, width: 700, height: 700, borderRadius: 60, background: '#fff', overflow: 'hidden', boxShadow: '0 20px 60px rgba(207,101,21,.15)'}}>
				<Img src={staticFile('logo-upg-dental-care.jpg')} style={{width: '100%', height: '100%'}} />
			</div>
			<div style={{marginTop: 90, fontWeight: 800, fontSize: 52, color: C.ink}}>Booking lewat WhatsApp</div>
			<div style={{marginTop: 16, background: C.ink, color: '#fff', fontWeight: 900, fontSize: 80, borderRadius: 999, padding: '10px 40px'}}>{WA}</div>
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
						<OffthreadVideo src={staticFile('footage.mp4')} startFrom={Math.round(c.src * fps)} />
					</Sequence>
				);
			})}
			<AbsoluteFill>
				<div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, transform: `scale(${S})`, transformOrigin: '0 0'}}>
					{t < cutsEnd && LABELS.map((l, i) => <Label key={i} l={l} t={t} />)}
					{t < cutsEnd && <Promo t={t} />}
					{t < cutsEnd && <Captions t={t} />}
					{t < cutsEnd && LOGO_BUG && <LogoBug t={t} />}
					{END_CARD_SEC > 0 && t >= cutsEnd && <EndCard t0={cutsEnd} t={t} />}
				</div>
			</AbsoluteFill>
			{MUSIC && (
				<Audio src={staticFile(MUSIC.file)} loop
					volume={(f) => MUSIC.volume * interpolate(f, [0, 15, durationInFrames - 45, durationInFrames - 1], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
			)}
		</AbsoluteFill>
	);
};

export const _totalSec = totalSec;
