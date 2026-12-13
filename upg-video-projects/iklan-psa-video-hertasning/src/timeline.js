// Iklan Meta PSA UPG Hertasning, Rancangan V1 (ACC Bayu). Footage sudah dirakit urut di public/footage.mp4.
const w = (s, hl = []) => s.split(' ').map((t) => ({text: t, hl: hl.includes(t)}));
export const CUTS = [{src: 0.0, dur: 24.86}];
export const CAPTIONS = [
	{from: 0.3, to: 3.6, words: w('Gigi berlubang sampai ke saraf, apa harus dicabut?', ['saraf,', 'dicabut?'])},
	{from: 3.7, to: 4.8, words: w('Belum tentu.', ['tentu.'])},
	{from: 4.85, to: 7.98, words: w('Ada perawatan saluran akar, atau PSA,', ['saluran', 'akar,'])},
	{from: 7.98, to: 10.45, words: w('yang membantu mempertahankan gigi asli.', ['mempertahankan'])},
	{from: 10.5, to: 12.5, words: w('Saluran akarnya dibersihkan dulu,', ['dibersihkan'])},
	{from: 12.5, to: 14.95, words: w('lalu ditambal setelah bersih dan kering.', ['ditambal'])},
	{from: 15.05, to: 17.85, words: w('Berapa kali datangnya, tergantung kondisi gigi.', ['kondisi', 'gigi.'])},
	{from: 17.9, to: 19.9, words: w('Dokter jelaskan dulu sebelum mulai.', ['jelaskan', 'dulu'])},
	{from: 19.95, to: 22.1, words: w('Di UPG Dental Care Hertasning,', ['Hertasning,'])},
	{from: 22.1, to: 24.86, words: w('PSA mulai Rp1,2 jutaan aja.', ['Rp1,2', 'jutaan'])},
];
export const HOOK = {from: 0, to: 3.6, lines: [['BERLUBANG', false], ['SAMPAI SARAF,', true], ['HARUS DICABUT?', false]]};
export const PROMO = {from: 20.2, to: 24.86, title: 'PERAWATAN SALURAN AKAR', pre: 'mulai', price: 'Rp1,2 jutaan', note: 'Harga tergantung kondisi gigi · S&K berlaku'};
export const LABELS = [
	{from: 4.85, to: 7.98, top: 'PSA', text: 'Perawatan saluran akar', pos: 'top'},
	{from: 10.5, to: 12.5, top: 'LANGKAH 1', text: 'Dibersihkan', pos: 'top'},
	{from: 12.5, to: 14.95, top: 'LANGKAH 2', text: 'Ditambal', pos: 'top'},
	{from: 17.9, to: 19.9, text: 'Dijelaskan dokter dulu', pos: 'top'},
];
export const LOGO_BUG = true;
export const END_CARD_SEC = 5.14;
export const WA = '0896-7341-5806';
export const ALAMAT = 'Jl. Letjen Hertasning No.50, Makassar';
export const MUSIC = null;
export const AUDIO = 'mix.m4a'; // narasi Denas + 2 whoosh, sudah loudnorm -14 LUFS
export const totalSec = () => CUTS.reduce((a, c) => a + c.dur, 0) + END_CARD_SEC;
