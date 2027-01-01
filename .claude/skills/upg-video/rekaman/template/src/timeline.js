// =====================================================================
// TIMELINE EDIT REKAMAN: satu-satunya file yang diisi per proyek.
// Semua waktu dalam DETIK. Isi sesuai rancangan yang di-ACC.
// =====================================================================

// 1) POTONGAN dari footage asli, diputar berurutan.
//    src = detik mulai di footage asli, dur = lama potongan.
export const CUTS = [
	{src: 0.0, dur: 8.0},
];

// 2) SUBTITLE (gaya baku 1 Jan 2027; waktu = detik di VIDEO HASIL, bukan di footage asli).
//    Satu grup = potongan pendek sesuai ucapan (maks. ±5 kata), tampil diam di kotak gelap. hl:true pada kata kunci (oranye muda).
//    Ejaan nama/istilah dicek manual (transkrip otomatis sering salah).
export const CAPTIONS = [
	// {from: 0.2, to: 2.4, words: [{text: 'Karang'}, {text: 'gigi', hl: true}, {text: 'tidak'}, {text: 'hilang'}, {text: 'dengan'}, {text: 'sikat'}, {text: 'gigi.'}]},
];

// 3) KARTU PROMO (null bila tidak ada). pos: 'top' | 'center'. Cek wajah tidak tertutup lewat contact sheet.
export const PROMO = null;
// export const PROMO = {from: 4, to: 7.5, pos: 'top', title: 'HAPPY HOUR SCALING', price: 'Rp200.000',
//   lines: ['Senin–Jumat', '10.00–14.00 WITA'], note: 'S&K berlaku'};

// 4) LABEL TAHAP (pos 'top': kotak krem kecil kiri atas) dan JUDUL HOOK (pos 'center': di dada, pisahkan baris dengan \n, baris terakhir jadi kotak oranye).
export const LABELS = [
	// {from: 0.0, to: 2.5, text: 'Kerak kuning,\nkenapa tidak hilang?', pos: 'center'},
];

// 5) LOGO putih kiri atas (true/false) dan END CARD (detik, 0 = tanpa end card).
//    WA WAJIB diisi dari skill cabang video ini (Hertasning 0896-7341-5806 / Antang 0895-1013-2102).
//    Sengaja kosong: render ditolak bila END_CARD_SEC > 0 dan WA kosong, supaya WA cabang tidak tertukar.
export const LOGO_BUG = true;
export const END_CARD_SEC = 3.0;
export const WA = '';

// 6) MUSIK LATAR: hanya file dari Dir dengan lisensi jelas (catat di LISENSI-MUSIK.md proyek).
//    null = tanpa musik. volume 0.08–0.15 agar suara tetap jelas.
export const MUSIC = null;
// export const MUSIC = {file: 'music.mp3', volume: 0.1};

export const totalSec = () => CUTS.reduce((a, c) => a + c.dur, 0) + END_CARD_SEC;
