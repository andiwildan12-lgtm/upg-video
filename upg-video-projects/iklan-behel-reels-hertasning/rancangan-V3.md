# Rancangan V3: iklan Reels behel versi lengkap + progres pasien, UPG Hertasning (belum ACC produksi)
Sesi Dir, 7 Des 2026. Arahan Dir: "bikin versi fullnya, footage before after tambahkan di akhir supaya orang percaya, mulai dari papan gambar".
Dasar: V2 yang sudah di-ACC (adegan 1–7, naskah 1–7, suara Rocky "U-pege", warna SDR). **Yang berubah hanya:** (a) label kertas sekarang bergerak, (b) adegan 8 diganti progres 3 pasien, (c) adegan 9 ajakan WA dipisah.
Papan gambar: `out/papan-gambar-V3.jpg` (adegan 8–9: `papan/papan-v3-akhir.html`).

## Perubahan 1: label kertas bergerak (contoh 2 dtk yang sudah dilihat Dir)
Desain label tetap label B resmi (label kecil Nunito oranye + Courier Prime, stabilo, selotip). Geraknya:
kertas masuk dari samping lalu "ditempel" (miring → mendarat, 0,5 dtk) → selotip muncul → stabilo oranye disapukan di kata kunci (0,35 dtk) → napas kecil. Berlaku di label adegan 1, 3, 4 dan kartu harga adegan 7. Bunyi: tidak ada (gerak tanpa bunyi).

## Adegan (detik perkiraan, final mengikuti stempel waktu narasi)
| # | Detik | Gambar | Teks layar / narasi |
|---|---|---|---|
| 1–7 | 0–28 | sama dengan V2 | sama dengan V2 (naskah 1–7) |
| 8a | 28–31 | 3487 diburamkan + kartu kertas: foto SEBELUM atas, PROGRES bawah (Pasien 1, P10) | "Ini progres pasien behel kami di U-pege." |
| 8b | 31–33 | idem, Pasien 2 (P11) | (lanjutan kalimat) |
| 8c | 33–36 | idem, Pasien 3 (P12) | "Hasil tiap orang memang berbeda-beda." |
| 9 | 36–42 | kartu "Konsultasi dulu" + tombol WA 0896-7341-5806 + catatan kecil "Hasil tiap orang berbeda-beda." | "Yuk, konsultasi dulu, chat WhatsApp U-pege sekarang!" |

Ganti pasien: kertas lama digeser keluar, kertas baru ditempel (gerak yang sama dengan label). Foto PROGRES muncul 0,4 dtk setelah foto SEBELUM.

## Naskah narasi yang berubah (baris 8–9; baris 1–7 tetap)
8. Ini progres pasien behel kami di U-pege. Hasil tiap orang memang berbeda-beda.
9. Yuk, konsultasi dulu, chat WhatsApp U-pege sekarang!
(Teks layar tetap "UPG".) Suara: Rocky, seluruh narasi dibuat ulang satu kali supaya nada sambung (±700 kredit ElevenLabs).

## Foto pasien (dari zip Dir "A-progres-jelas")
- Dipakai: P10 (gigi berjejal), P11 (gigi renggang depan), P12 (berjejal + gigi berubah warna). Dipilih karena perbedaannya paling terlihat di layar HP.
- Label jujur: **SEBELUM / PROGRES**, bukan "sesudah", karena foto kedua masih memakai behel (perawatan berjalan).
- Ukuran sedang di kartu kertas (lebar ±60% layar), bukan layar penuh: mengikuti keputusan Dir soal sebelum/sesudah di iklan Meta/TikTok.
- Foto pasien tidak disimpan di repo (folder `aset-drive/` dan `papan/img/` diabaikan git).

## Data, privasi, klaim
- Harga/cicilan dan WA Hertasning sama dengan V2 (data resmi).
- **Izin tertulis ketiga pasien wajib dipastikan sebelum iklan tayang.**
- Tanpa janji durasi atau hasil; disclaimer "Hasil tiap orang berbeda-beda" di narasi dan di layar.
- Durasi total ±42 dtk (memenuhi TikTok min. 40 dtk).

## Riwayat
- V3 (7 Des 2026): label bergerak, progres 3 pasien di akhir, ajakan WA dipisah (arahan Dir).
