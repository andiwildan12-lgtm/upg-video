// Iklan PSA konsep E (prompt Meta Ads dari Bayu, 5 Des 2026): hook gigi berlubang → kenali PSA → solusi → CTA booking. Suara Denas (U. Pe. Ge.) + backsound berlisensi (LISENSI-MUSIK.md). Tanpa wajah dokter.
const w = (s, hl = []) => s.split(' ').map((t) => ({text: t, hl: hl.includes(t)}));
export const CUTS = [{src: 0.0, dur: 31.6}];
export const CAPTIONS = [
	{from: 0.2, to: 3.5, words: w('Gigi berlubang semakin dalam dan sering terasa sakit?', ['sering', 'sakit?'])},
	{from: 3.6, to: 5.65, words: w('Jangan buru-buru berpikir harus dicabut!', ['dicabut!'])},
	{from: 5.85, to: 7.9, words: w('Ada perawatan yang bisa menjadi pilihan', ['pilihan'])},
	{from: 7.95, to: 9.9, words: w('untuk mempertahankan gigi asli,', ['gigi', 'asli,'])},
	{from: 9.95, to: 13.45, words: w('yaitu Perawatan Saluran Akar atau PSA.', ['PSA.'])},
	{from: 13.6, to: 15.55, words: w('Perawatan ini bertujuan membersihkan', ['membersihkan'])},
	{from: 15.6, to: 18.85, words: w('jaringan pulpa yang mengalami peradangan atau infeksi,', ['peradangan', 'infeksi,'])},
	{from: 18.9, to: 21.4, words: w('sehingga gigi masih berpeluang dipertahankan', ['dipertahankan'])},
	{from: 21.45, to: 23.05, words: w('sesuai kondisi klinisnya.', ['kondisi', 'klinisnya.'])},
	{from: 23.2, to: 26.2, words: w('Jangan biarkan masalah gigi mengganggu aktivitasmu.', ['mengganggu'])},
	{from: 26.25, to: 29.25, words: w('Yuk, konsultasikan kondisi gigimu bersama dokter gigi', ['konsultasikan'])},
	{from: 29.35, to: 31.5, words: w('UPG Dental Care Hertasning.', ['UPG'])},
];
export const HOOK = null;
export const PROMO = null;
export const INFO = null;
export const LABELS = [
	{from: 0.2, to: 5.5, l1: 'Sering sakit gigi?', l2: 'lubangnya sudah dalam'},
	{from: 5.9, to: 13.3, l1: 'Kenali', l2: 'Perawatan Saluran Akar'},
	{from: 13.6, to: 19.2, l1: 'membersihkan jaringan', l2: 'pulpa yang terinfeksi'},
	{from: 19.5, to: 23.0, l1: 'membantu', l2: 'mempertahankan gigi asli'},
	{from: 23.3, to: 29.1, l1: 'Jangan tunggu', l2: 'sampai makin parah!'},
	{from: 29.4, to: 31.5, l1: 'UPG Dental Care', l2: 'Hertasning'},
];
export const LOGO_BUG = true;
export const END_CARD_SEC = 3.9;
export const WA = '0896-7341-5806';
export const ALAMAT = 'Jl. Letjen Hertasning No.50, Makassar';
export const MUSIC = null;
export const AUDIO = 'mix.m4a';
export const totalSec = () => CUTS.reduce((a, c) => a + c.dur, 0) + END_CARD_SEC;
