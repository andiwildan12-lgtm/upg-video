// Waktu panel & subtitle dari audio asli ElevenLabs (Denas, eleven_v4, 4 Des 2026), dipotong per kalimat di jeda.
export const ADA_AUDIO = true;
export const P = { wa: 0.6, p2: 9.1, p3: 20.4, p4: 35.0, p5: 43.4, sapu: 50.4, akhir: 54.7 };
export type Baris = { teks: string; kunci?: string[]; a: number; b: number; audio: number };
export const NARASI: Baris[] = [
  { teks: "Kalau Anda sedang mempertimbangkan veneer, mungkin pernah mendengar istilah direct dan indirect.", kunci: ["direct", "indirect."], a: 0.4, b: 5.8, audio: 0.4 },
  { teks: "Bedanya paling mudah dilihat dari cara pembuatannya.", kunci: ["cara pembuatannya."], a: 5.85, b: 8.84, audio: 5.85 },
  { teks: "Pada veneer direct, dokter membentuk bahan komposit langsung di permukaan gigi, lalu memolesnya.", kunci: ["langsung"], a: 9.4, b: 15.0, audio: 9.4 },
  { teks: "Pada kasus yang sesuai, proses ini bisa selesai dalam satu kunjungan.", kunci: ["satu kunjungan."], a: 15.05, b: 19.02, audio: 15.05 },
  { teks: "Pada veneer indirect, misalnya yang berbahan keramik, bentuk gigi dipindai atau dicetak.", kunci: ["dipindai atau dicetak."], a: 20.8, b: 26.35, audio: 20.8 },
  { teks: "Veneer dibuat sesuai ukuran, lalu dokter memeriksa kecocokannya sebelum merekatkannya.", kunci: ["dibuat sesuai ukuran,"], a: 26.4, b: 31.45, audio: 26.4 },
  { teks: "Proses ini biasanya memerlukan lebih dari satu kunjungan.", kunci: ["lebih dari satu kunjungan."], a: 31.5, b: 34.84, audio: 31.5 },
  { teks: "Jadi, pada teknik direct, bentuk akhirnya dibuat langsung di mulut.", kunci: ["langsung di mulut."], a: 35.3, b: 39.4, audio: 35.3 },
  { teks: "Pada teknik indirect, lapisannya sudah dibentuk sebelum dipasang.", kunci: ["sebelum dipasang."], a: 39.45, b: 43.22, audio: 39.45 },
  { teks: "Mana yang sesuai untuk Anda?", kunci: [], a: 43.7, b: 45.25, audio: 43.7 },
  { teks: "Di UPG Dental Care, dokter akan memeriksa kondisi gigi dan gigitan, lalu mendiskusikan hasil yang Anda inginkan.", kunci: ["memeriksa"], a: 45.3, b: 52.36, audio: 45.3 },
];
