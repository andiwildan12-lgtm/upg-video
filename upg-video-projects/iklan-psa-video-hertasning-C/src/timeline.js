// Iklan Meta PSA UPG Hertasning, Konsep C "Biaya transparan" V1 (ACC Bayu). Footage dirakit + larut di public/footage.mp4.
const w = (s, hl = []) => s.split(' ').map((t) => ({text: t, hl: hl.includes(t)}));
export const CUTS = [{src: 0.0, dur: 24.5}];
export const CAPTIONS = [
	{from: 0.3, to: 4.5, words: w('Harga perawatan saluran akar, atau PSA, berapa sih?', ['PSA,'])},
	{from: 4.6, to: 6.9, words: w('Tergantung gigi yang dirawat dan kondisinya.', ['kondisinya.'])},
	{from: 6.9, to: 9.15, words: w('Mulai Rp1,2 jutaan.', ['Rp1,2', 'jutaan.'])},
	{from: 9.25, to: 13.45, words: w('Saluran akarnya dibersihkan sampai bersih dan kering, lalu ditambal.', ['dibersihkan', 'ditambal.'])},
	{from: 13.55, to: 17.4, words: w('Biaya dan berapa kali datang, dijelaskan dulu sebelum tindakan.', ['dijelaskan', 'dulu'])},
	{from: 17.5, to: 19.6, words: w('Setelah itu, kamu yang putuskan.', ['kamu', 'putuskan.'])},
	{from: 19.7, to: 23.35, words: w('Konsultasi dulu di UPG Dental Care Hertasning.', ['Konsultasi', 'dulu'])},
	{from: 23.35, to: 24.5, words: w('Klik tombol di bawah, ya.', ['Klik', 'tombol'])},
];
export const HOOK = null;
export const PROMO = null;
export const INFO = {from: 19.9, to: 24.5};
export const LABELS = [
	{from: 0.2, to: 4.5, l1: 'Harga PSA', l2: 'berapa sih?'},
	{from: 4.7, to: 9.1, l1: 'tergantung', l2: 'gigi & kondisinya'},
	{from: 9.3, to: 13.4, l1: 'saluran akar', l2: 'dibersihkan & ditambal'},
	{from: 13.7, to: 17.3, l1: 'Biaya dijelaskan', l2: 'sebelum tindakan'},
	{from: 17.6, to: 19.5, l1: 'Kamu yang', l2: 'putuskan'},
];
export const LOGO_BUG = true;
export const END_CARD_SEC = 3.5;
export const WA = '0896-7341-5806';
export const ALAMAT = 'Jl. Letjen Hertasning No.50, Makassar';
export const MUSIC = null;
export const AUDIO = 'mix.m4a';
export const totalSec = () => CUTS.reduce((a, c) => a + c.dur, 0) + END_CARD_SEC;
