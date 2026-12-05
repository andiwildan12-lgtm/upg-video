// Iklan PSA versi WAJAH DOKTER, rancangan baru ±37 dtk (apa itu PSA → kenapa → harga), preview TANPA SUARA. Pembuat & ACC: Bayu (staf), 5 Des 2026.
// Footage dirakit + larut di public/footage.mp4 (6 klip, lihat rancangan-V1.md).
const w = (s, hl = []) => s.split(' ').map((t) => ({text: t, hl: hl.includes(t)}));
export const CUTS = [{src: 0.0, dur: 33.0}];
export const CAPTIONS = [
	{from: 0.3, to: 3.95, words: w('PSA atau perawatan saluran akar', ['perawatan', 'saluran', 'akar'])},
	{from: 4.05, to: 7.95, words: w('bagian dalam gigi, tempat saraf berada.', ['tempat', 'saraf'])},
	{from: 8.05, to: 12.95, words: w('Lubang sampai saraf, saraf bisa meradang.', ['saraf', 'bisa', 'meradang.'])},
	{from: 13.05, to: 18.95, words: w('Dibersihkan sampai bersih dan kering, lalu ditambal.', ['bersih', 'dan', 'kering,'])},
	{from: 19.05, to: 22.95, words: w('membantu mempertahankan gigi asli.', ['mempertahankan', 'gigi', 'asli.'])},
	{from: 23.05, to: 28.0, words: w('di UPG Dental Care Hertasning', ['UPG'])},
	{from: 28.1, to: 32.9, words: w('Harga dijelaskan dulu sebelum tindakan.', ['dijelaskan', 'dulu'])},
];
export const HOOK = null;
export const PROMO = null;
export const INFO = {from: 23.2, to: 33.0, top: 1230, rows: [['Gigi depan', 'Rp1,2 jt'], ['Geraham kecil', 'Rp1,4 jt'], ['Geraham besar', 'Rp1,6 jt']]};
export const LABELS = [
	{from: 0.2, to: 3.9, l1: 'Apa itu', l2: 'PSA?'},
	{from: 4.2, to: 7.9, l1: 'bagian dalam gigi', l2: 'tempat saraf'},
	{from: 8.2, to: 12.9, l1: 'Kenapa', l2: 'perlu PSA?'},
	{from: 13.2, to: 18.9, l1: 'saluran akar', l2: 'dibersihkan & ditambal'},
	{from: 19.2, to: 22.9, l1: 'tujuannya', l2: 'pertahankan gigi asli'},
];
export const LOGO_BUG = true;
export const END_CARD_SEC = 4.0;
export const WA = '0896-7341-5806';
export const ALAMAT = 'Jl. Letjen Hertasning No.50, Makassar';
export const MUSIC = null;
export const AUDIO = 'mix.m4a';
export const totalSec = () => CUTS.reduce((a, c) => a + c.dur, 0) + END_CARD_SEC;
