# Rancangan V5: iklan Reels behel versi lengkap + progres pasien, UPG Hertasning (revisi dari V4; belum ACC produksi)
Sesi Dir, 7 Des 2026. Arahan Dir: "bikin versi fullnya, footage before after tambahkan di akhir supaya orang percaya, mulai dari papan gambar".
**V5 (8 Des 2026): yang berubah hanya ejaan narasi "Uu-pe-ge" → "Uupe-ge" (pilihan Dir dari uji 3 ejaan). Gambar, adegan, teks layar, potongan, label, dan kalimat narasi sama persis dengan V4 yang sudah dirender.** Waktu adegan disesuaikan ke stempel waktu narasi baru.
Dasar: V2 yang sudah di-ACC (adegan 1–7, naskah 1–7, suara Rocky, warna SDR). **Yang berubah hanya:** (a) label kertas sekarang bergerak, (b) adegan 8 diganti 4 kasus pasien (3 progres + 1 gigitan terbuka sesudah lepas behel), (c) adegan 9 ajakan WA dipisah.
Papan gambar: `out/papan-gambar-V3.jpg` (adegan 8–9: `papan/papan-v3-akhir.html`).

## Perubahan 1: label kertas bergerak (contoh 2 dtk yang sudah dilihat Dir)
Desain label tetap label B resmi (label kecil Nunito oranye + Courier Prime, stabilo, selotip). Geraknya:
kertas masuk dari samping lalu "ditempel" (miring → mendarat, 0,5 dtk) → selotip muncul → stabilo oranye disapukan di kata kunci (0,35 dtk) → napas kecil. Berlaku di label adegan 1, 3, 4 dan kartu harga adegan 7. Bunyi: tidak ada (gerak tanpa bunyi).

## Storyboard (detik perkiraan, final mengikuti stempel waktu narasi)
| # | Detik | Gambar | Teks layar / narasi |
|---|---|---|---|
| 1 | 0–4 | 3491 tangan memasang kawat | Label bergerak: BEHEL BISA DICICIL / "Mau gigi lebih rapi?" |
| 2 | 4–7 | 3490 close-up behel | - |
| 3 | 7–11 | **3487 close-up pemeriksaan behel dengan kaca mulut (tanpa wajah dokter)** | Label bergerak: LANGKAH 1 / "Periksa dulu" |
| 4 | 11–16 | 3493 tangan memasang bracket | Label bergerak: LANGKAH 2 / "Bracket & kawat" |
| 5 | 16–19 | **3498 dokter bekerja, dibingkai dari bahu ke bawah: baju dokter, sarung tangan, alat terlihat; wajah tidak masuk bingkai** | - |
| 6 | 19–22 | 3496 pasien melihat behel di cermin | - |
| 7 | 22–28 | 3487 diburamkan + kartu harga bergerak | "Behel metal, mulai Rp3 jt per rahang. DP 50%, sisanya dicicil 2 kali." |
| 8a | 28–30 | 3487 diburamkan + kartu kertas: foto SEBELUM atas, PROGRES bawah (Pasien 1, P10) | "Ini progres pasien behel kami di Uupe-ge." |
| 8b | 30–33 | idem, Pasien 2 (P11) | (lanjutan kalimat) |
| 8c | 33–35 | idem, Pasien 3 (P12) | (lanjutan kalimat) |
| 8d | 35–39 | idem, kasus **gigitan terbuka** (foto feed before-after 6 Des), label SEBELUM / **SESUDAH** (behel sudah dilepas); penutup bukti, pilihan Dir | "Gigitan terbuka pun kini lebih rapi!" |
| 9 | 39–46 | kartu "KLINIK GIGI UPG DENTAL / Konsultasi dulu" + tombol WA 0896-7341-5806 + catatan kecil "Hasil tiap orang berbeda-beda." | "Hasil tiap orang memang berbeda-beda. Yuk, konsultasi dulu, chat WhatsApp Uupe-ge sekarang!" |

Ganti pasien: kertas lama digeser keluar, kertas baru ditempel (gerak yang sama dengan label). Foto PROGRES muncul 0,4 dtk setelah foto SEBELUM.

## Naskah narasi (Rocky; baris 1–7 sama dengan V2, baris 8–9 baru)
1. Mau gigi lebih rapi? Pasang behel di Uupe-ge Dental Care, sekarang bisa dicicil!
2. Behel membantu merapikan susunan gigi dan gigitan.
3. Semua dimulai dari pemeriksaan, supaya rencananya pas untuk gigimu.
4. Bracket dipasang satu per satu, lalu kawatnya. Rapi dan teliti!
5. Dikerjakan langsung oleh dokter gigi.
6. Dan ini dia, behel barunya!
7. Mulai tiga juta rupiah per rahang. Cukup DP lima puluh persen, sisanya dicicil dua kali!
8. Ini progres pasien behel kami di Uupe-ge. Gigitan terbuka pun kini lebih rapi!
9. Hasil tiap orang memang berbeda-beda. Yuk, konsultasi dulu, chat WhatsApp Uupe-ge sekarang!
(Teks layar tetap "UPG".) Suara: Rocky, seluruh narasi dibuat ulang satu kali supaya nada sambung (±700 kredit ElevenLabs).

## Foto pasien (dari zip Dir "A-progres-jelas")
- Dipakai: P10 (gigi berjejal), P11 (gigi renggang depan), P12 (berjejal + gigi berubah warna). Dipilih karena perbedaannya paling terlihat di layar HP.
- Ditambah (arahan Dir "sama yg open bite itu sy suka kasusnyaa jadi 4 kasus"): kasus gigitan terbuka dari proyek `beforeafter-behel`, ditaruh terakhir karena satu-satunya yang sudah selesai.
- Label jujur: **SEBELUM / PROGRES**, bukan "sesudah", karena foto kedua masih memakai behel (perawatan berjalan).
- Ukuran sedang di kartu kertas (lebar ±60% layar), bukan layar penuh: mengikuti keputusan Dir soal sebelum/sesudah di iklan Meta/TikTok.
- Foto pasien tidak disimpan di repo (folder `aset-drive/` dan `papan/img/` diabaikan git).

## Data, privasi, klaim
- Harga/cicilan dan WA Hertasning sama dengan V2 (data resmi).
- **Izin tertulis keempat pasien wajib dipastikan sebelum iklan tayang.**
- Tanpa janji durasi atau hasil; disclaimer "Hasil tiap orang berbeda-beda" di narasi dan di layar.
- Durasi total ±46 dtk (memenuhi TikTok min. 40 dtk).

## Riwayat
- V5 (8 Des 2026): ejaan narasi diganti "Uupe-ge" (Dir: "Uupe-ge", dari uji Uupe-g / Uu-pe-ge / Uupe-ge). Narasi Rocky direkam ulang saat produksi V5 (±705 kredit). Lainnya tidak berubah.
- V4 (7 Des 2026): ejaan narasi diganti "Uu-pe-ge" (pilihan Dir dari uji 5 ejaan: "Nomor 3 bagus sudah ok"), jadi narasi Rocky direkam ulang saat produksi V4.
- V4 (7 Des 2026, arahan Dir setelah melihat render V3): wajah dokter tidak tampil dari depan (dari belakang boleh), jadi adegan 3 (3485) dan 5 (3498) diganti footage close-up tangan/alat; label kecil kartu adegan 9 "BEHEL UPG HERTASNING" diganti "KLINIK GIGI UPG DENTAL" (Dir: "hilangkan saja care-nya"). Adegan 5: penonton tetap tahu dikerjakan dokter gigi, tapi wajah dokter tidak bisa dikenali (bingkai dari bahu ke bawah). Narasi, waktu, dan adegan lain tidak berubah.
- V3 (7 Des 2026): label bergerak, progres 3 pasien di akhir, ajakan WA dipisah (arahan Dir). Revisi sebelum ACC: + kasus gigitan terbuka (4 kasus).
