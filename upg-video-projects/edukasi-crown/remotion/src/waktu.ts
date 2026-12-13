// Waktu panel & subtitle dari audio asli ElevenLabs (Denas, eleven_v4, 4 Des 2026), dipotong per kalimat di jeda.
export const ADA_AUDIO = true;
export const P = { wa: 0.6, p2: 6.6, p3: 17.6, p4: 22.6, p5: 27.5, p6: 31.5, banding: 34.2, sapu: 37.2, akhir: 46.5 };
export type Baris = { teks: string; kunci?: string[]; a: number; b: number; audio: number };
export const NARASI: Baris[] = [
  { teks: "Kalau tambalan di gigi geraham sudah besar, dinding gigi yang tersisa bisa menjadi tipis dan mudah retak.", kunci: ["tipis dan mudah retak."], a: 0.4, b: 6.2, audio: 0.4 },
  { teks: "Pada kondisi seperti ini, dokter bisa menyarankan crown, atau mahkota gigi.", kunci: ["crown,", "mahkota gigi."], a: 6.7, b: 11.25, audio: 6.7 },
  { teks: "Crown menutupi seluruh bagian gigi yang terlihat, sehingga gigi lebih terlindungi saat mengunyah.", kunci: ["seluruh bagian gigi"], a: 11.6, b: 16.9, audio: 11.6 },
  { teks: "Pertama, gigi dikikis sedikit di semua sisi, agar ada ruang untuk crown.", kunci: ["dikikis sedikit"], a: 17.8, b: 22.3, audio: 17.8 },
  { teks: "Lalu bentuk gigi dipindai atau dicetak, dan crown dibuat sesuai ukuran.", kunci: ["dipindai atau dicetak,"], a: 22.75, b: 27.35, audio: 22.75 },
  { teks: "Sebelum direkatkan, dokter memeriksa kecocokan dan gigitannya.", kunci: ["kecocokan dan gigitannya."], a: 27.7, b: 31.3, audio: 27.7 },
  { teks: "Setelah itu, crown direkatkan secara permanen, dan bentuk gigi kembali utuh.", kunci: ["kembali utuh."], a: 31.65, b: 36.2, audio: 31.65 },
  { teks: "Apakah gigi Anda perlu crown?", kunci: [], a: 37.0, b: 38.57, audio: 37.0 },
  { teks: "Di UPG Dental Care, dokter akan memeriksa kondisi gigi Anda terlebih dahulu.", kunci: ["memeriksa"], a: 39.0, b: 43.58, audio: 39.0 },
];
