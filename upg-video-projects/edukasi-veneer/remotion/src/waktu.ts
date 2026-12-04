// Waktu panel & subtitle. Tahap storyboard: perkiraan tempo Denas ±2,45 kata/dtk.
// Setelah ACC & narasi jadi: diganti dengan waktu kata asli dari ElevenLabs.
export const ADA_AUDIO = false;
export const P = { wa: 0.6, p2: 9.0, p3: 20.5, p4: 34.5, p5: 43.0, sapu: 51.8, akhir: 55.5 };
export type Baris = { teks: string; kunci?: string[]; a: number; b: number; audio: number };
export const NARASI: Baris[] = [
  { teks: "Kalau Anda sedang mempertimbangkan veneer, mungkin pernah mendengar istilah direct dan indirect.", kunci: ["direct", "indirect."], a: 0.4, b: 5.9, audio: 0.4 },
  { teks: "Bedanya paling mudah dilihat dari cara pembuatannya.", kunci: ["cara pembuatannya."], a: 6.0, b: 8.9, audio: 6.0 },
  { teks: "Pada veneer direct, dokter membentuk bahan komposit langsung di permukaan gigi, lalu memolesnya.", kunci: ["langsung"], a: 9.3, b: 15.0, audio: 9.3 },
  { teks: "Pada kasus yang sesuai, proses ini bisa selesai dalam satu kunjungan.", kunci: ["satu kunjungan."], a: 15.2, b: 20.3, audio: 15.2 },
  { teks: "Pada veneer indirect, misalnya yang berbahan keramik, bentuk gigi dipindai atau dicetak.", kunci: ["dipindai atau dicetak."], a: 21.0, b: 26.0, audio: 21.0 },
  { teks: "Veneer dibuat sesuai ukuran, lalu dokter memeriksa kecocokannya sebelum merekatkannya.", kunci: ["dibuat sesuai ukuran,"], a: 26.2, b: 30.6, audio: 26.2 },
  { teks: "Proses ini biasanya memerlukan lebih dari satu kunjungan.", kunci: ["lebih dari satu kunjungan."], a: 30.8, b: 34.3, audio: 30.8 },
  { teks: "Jadi, pada teknik direct, bentuk akhirnya dibuat langsung di mulut.", kunci: ["langsung di mulut."], a: 34.8, b: 39.0, audio: 34.8 },
  { teks: "Pada teknik indirect, lapisannya sudah dibentuk sebelum dipasang.", kunci: ["sebelum dipasang."], a: 39.2, b: 42.8, audio: 39.2 },
  { teks: "Mana yang sesuai untuk Anda?", kunci: [], a: 43.3, b: 45.4, audio: 43.3 },
  { teks: "Di UPG Dental Care, dokter akan memeriksa kondisi gigi dan gigitan, lalu mendiskusikan hasil yang Anda inginkan.", kunci: ["memeriksa"], a: 45.6, b: 53.6, audio: 45.6 },
];
