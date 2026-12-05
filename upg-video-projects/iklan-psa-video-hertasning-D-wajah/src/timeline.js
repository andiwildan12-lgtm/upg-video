// Iklan PSA versi WAJAH DOKTER, rancangan baru ±37 dtk (apa itu PSA → kenapa → harga), V3 pakai suara ElevenLabs Denas (U. Pe. Ge.). Pembuat & ACC: Bayu (staf), 5 Des 2026.
// Footage dirakit + larut di public/footage.mp4 (6 klip, lihat rancangan-V1.md).
const w = (s, hl = []) => s.split(' ').map((t) => ({text: t, hl: hl.includes(t)}));
export const CUTS = [{src: 0.0, dur: 35.0}];
export const CAPTIONS = [
	{from: 0.2, to: 2.75, words: w('PSA atau perawatan saluran akar', ['perawatan', 'saluran', 'akar'])},
	{from: 2.8, to: 6.8, words: w('adalah perawatan bagian dalam gigi, tempat saraf gigi berada.', ['tempat', 'saraf'])},
	{from: 6.9, to: 8.95, words: w('Saat lubang sudah sampai ke saraf,', ['saraf,'])},
	{from: 9.0, to: 11.3, words: w('saraf bisa meradang atau terinfeksi.', ['meradang', 'terinfeksi.'])},
	{from: 11.6, to: 14.25, words: w('Lewat PSA, saluran akarnya dibersihkan', ['dibersihkan'])},
	{from: 14.3, to: 16.8, words: w('sampai bersih dan kering, lalu ditambal.', ['bersih', 'kering,', 'ditambal.'])},
	{from: 17.1, to: 19.95, words: w('Tujuannya membantu mempertahankan gigi asli.', ['mempertahankan', 'gigi', 'asli.'])},
	{from: 20.4, to: 23.35, words: w('Di UPG Dental Care Hertasning,', ['UPG'])},
	{from: 23.4, to: 26.1, words: w('PSA gigi depan mulai Rp1,2 juta,', ['Rp1,2', 'juta,'])},
	{from: 26.2, to: 28.4, words: w('geraham kecil Rp1,4 juta,', ['Rp1,4', 'juta,'])},
	{from: 28.5, to: 30.8, words: w('geraham besar Rp1,6 juta.', ['Rp1,6', 'juta.'])},
	{from: 30.9, to: 32.8, words: w('Harga tergantung kondisi gigi,', ['kondisi', 'gigi,'])},
	{from: 32.85, to: 34.95, words: w('dan dijelaskan dulu sebelum tindakan.', ['dijelaskan', 'dulu'])},
];
export const HOOK = null;
export const PROMO = null;
export const INFO = {from: 23.3, to: 35.0, top: 1230, rows: [['Gigi depan', 'Rp1,2 jt'], ['Geraham kecil', 'Rp1,4 jt'], ['Geraham besar', 'Rp1,6 jt']]};
export const LABELS = [
	{from: 0.2, to: 4.4, l1: 'Apa itu', l2: 'PSA?'},
	{from: 4.8, to: 8.0, l1: 'bagian dalam gigi', l2: 'tempat saraf'},
	{from: 8.4, to: 12.3, l1: 'Kenapa', l2: 'perlu PSA?'},
	{from: 12.7, to: 16.6, l1: 'saluran akar', l2: 'dibersihkan & ditambal'},
	{from: 17.0, to: 22.9, l1: 'tujuannya', l2: 'pertahankan gigi asli'},
];
export const LOGO_BUG = true;
export const END_CARD_SEC = 2.6;
export const WA = '0896-7341-5806';
export const ALAMAT = 'Jl. Letjen Hertasning No.50, Makassar';
export const MUSIC = null;
export const AUDIO = 'mix.m4a';
export const totalSec = () => CUTS.reduce((a, c) => a + c.dur, 0) + END_CARD_SEC;
