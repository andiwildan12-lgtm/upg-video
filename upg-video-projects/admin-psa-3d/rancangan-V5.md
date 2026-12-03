# Rancangan V5 — Video 3D "Perawatan Saluran Akar" (untuk admin online UPG Hertasning)

**Tujuan:** video penjelasan untuk dikirim admin online ke calon pasien via WhatsApp, agar pasien punya gambaran proses PSA.
**Format:** 1080×1920, 30 fps, motion 3D (Remotion + three.js), tanpa harga, tanpa musik, narasi Denas (`arwfiAiEfIHHZCwcYYx2`, eleven_v4).
**Model:** geraham bawah utuh (SDF + marching cubes), rahang organik, alat mengikuti sumbu saluran akar.
**Papan gambar:** `out/papan-gambar-V5.jpg`, model: `out/model-geraham-V5.jpg`.

## Storyboard (label kertas · teks layar = narasi)
| # | Adegan | Label | Narasi / subtitle |
|---|---|---|---|
| 1 | Satu mulut → zoom ke geraham | GERAHAM · Ini prosesnya | Gigimu disarankan perawatan saluran akar? Ini prosesnya. |
| 2 | Geraham tembus pandang | GIGI GERAHAM · Punya beberapa akar | Di dalam akarnya ada saluran berisi saraf. |
| 3 | Lubang + saraf meradang | LUBANG DALAM · Saraf meradang | Lubang dalam bisa membuat saraf meradang dan sakit. |
| 4 | Jarum bius | LANGKAH 1 · Periksa & bius | Dokter memeriksa, dan bila perlu memberi bius lokal. |
| 5 | Bur akses | LANGKAH 2 · Buka jalan masuk | Lalu dibuat jalan masuk ke saluran akar. |
| 6 | Rubber dam | PENGAMAN · Rubber dam | Bisa dipasang karet pengaman agar ludah dan kuman tidak masuk. |
| 7 | Endomotor per saluran | LANGKAH 3 · Dibersihkan endomotor | Setiap saluran dibersihkan dengan alat putar endomotor. |
| 8 | Apex locator | LANGKAH 4 · Ukur panjang saluran | Panjang saluran diukur dengan apex locator, sampai ujung akar. |
| 9 | Irigasi | LANGKAH 5 · Dibilas | Saluran dibilas dengan cairan pembersih. |
| 10 | Obat + tambalan sementara | BELUM KERING? · Obat & tambalan sementara | Gigi diberi obat, lalu lanjut di kunjungan berikutnya. |
| 11 | Obturasi + tambalan akhir | LANGKAH 6 · Diisi & ditambal | Semua saluran diisi rapat, lalu ditutup tambalan akhir. |
| 12 | Dua geraham: sementara vs akhir | JANGAN BERHENTI · Sampai tambalan akhir | Jumlah kunjungan tergantung kondisi gigi. Datang sesuai jadwal sampai selesai. |
| 13 | Penutup oranye, logo putih | — | Ada yang ingin ditanyakan? Balas chat ini. |

Durasi tiap adegan disesuaikan dengan panjang narasi (minimal durasi animasi tetap).

## Naskah narasi (satu baris = satu adegan; dibuat per adegan di ElevenLabs)
1. Gigimu disarankan perawatan saluran akar? Ini prosesnya.
2. Di dalam akarnya ada saluran berisi saraf.
3. Lubang dalam bisa membuat saraf meradang dan sakit.
4. Dokter memeriksa, dan bila perlu memberi bius lokal.
5. Lalu dibuat jalan masuk ke saluran akar.
6. Bisa dipasang karet pengaman agar ludah dan kuman tidak masuk.
7. Setiap saluran dibersihkan dengan alat putar endomotor.
8. Panjang saluran diukur dengan apex locator, sampai ujung akar.
9. Saluran dibilas dengan cairan pembersih.
10. Gigi diberi obat, lalu lanjut di kunjungan berikutnya.
11. Semua saluran diisi rapat, lalu ditutup tambalan akhir.
12. Jumlah kunjungan tergantung kondisi gigi. Datang sesuai jadwal sampai selesai.
13. Ada yang ingin ditanyakan? Balas chat ini.

Jumlah kata: 101 · Perkiraan durasi: ~41 dtk (±2,45 kata/dtk, suara Denas)

## Catatan validasi dokter
- "bila perlu memberi bius lokal" dan "rubber dam sebagai pilihan" perlu dicek dokter.
- "dioperasi" dari brief Dir ditafsirkan sebagai obturasi (pengisian saluran).
