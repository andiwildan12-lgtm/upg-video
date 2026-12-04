// Waktu panel & subtitle: perkiraan (tempo Denas ±2,45 kata/dtk). Setelah ACC diganti dengan waktu audio asli ElevenLabs.
export const ADA_AUDIO = false;
export const P = { wa: 0.6, p2: 7.4, p3: 17.8, p4: 23.0, p5: 27.7, p6: 31.1, banding: 33.6, sapu: 38.2, akhir: 46.0 };
export type Baris = { teks: string; kunci?: string[]; a: number; b: number; audio: number };
export const NARASI: Baris[] = [
  { teks: "Kalau tambalan di gigi geraham sudah besar, dinding gigi yang tersisa bisa menjadi tipis dan mudah retak.", kunci: ["tipis dan mudah retak."], a: 0.4, b: 7.3, audio: 0.4 },
  { teks: "Pada kondisi seperti ini, dokter bisa menyarankan crown, atau mahkota gigi.", kunci: ["crown,", "mahkota gigi."], a: 7.5, b: 12.0, audio: 7.5 },
  { teks: "Crown menutupi seluruh bagian gigi yang terlihat, sehingga gigi lebih terlindungi saat mengunyah.", kunci: ["seluruh bagian gigi"], a: 12.2, b: 17.5, audio: 12.2 },
  { teks: "Pertama, gigi dikikis sedikit di semua sisi, agar ada ruang untuk crown.", kunci: ["dikikis sedikit"], a: 18.0, b: 22.9, audio: 18.0 },
  { teks: "Lalu bentuk gigi dipindai atau dicetak, dan crown dibuat sesuai ukuran.", kunci: ["dipindai atau dicetak,"], a: 23.1, b: 27.6, audio: 23.1 },
  { teks: "Sebelum direkatkan, dokter memeriksa kecocokan dan gigitannya.", kunci: ["kecocokan dan gigitannya."], a: 27.8, b: 31.0, audio: 27.8 },
  { teks: "Setelah itu, crown direkatkan secara permanen, dan bentuk gigi kembali utuh.", kunci: ["kembali utuh."], a: 31.2, b: 35.7, audio: 31.2 },
  { teks: "Apakah gigi Anda perlu crown?", kunci: [], a: 36.3, b: 38.2, audio: 36.3 },
  { teks: "Di UPG Dental Care, dokter akan memeriksa kondisi gigi Anda terlebih dahulu.", kunci: ["memeriksa"], a: 38.4, b: 43.5, audio: 38.4 },
];
