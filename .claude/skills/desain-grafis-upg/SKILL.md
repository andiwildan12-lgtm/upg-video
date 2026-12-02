---
name: desain-grafis-upg
description: Membuat desain grafis statis UPG Dental Care untuk Instagram (feed, carousel, before-after, promo; story hanya bila diminta) dengan gaya baku yang sudah di-ACC Dir 1-2 Des 2026 - latar putih, feed 3:4 (1080x1440), judul besar maks. ±6 kata, kertas sobek krem + selotip + stabilo oranye, foto asli berbingkai, logo kiri atas, pojok kanan atas kosong. Pakai setiap kali Dir atau staf meminta feed, postingan, carousel, before-after, flyer/poster promo, atau desain Instagram untuk UPG (bukan Ruma). Template + skrip siapkan/cek/ekspor ada di skill ini.
---

# Desain grafis UPG (feed Instagram)

Gaya baku hasil trial 1-2 Des 2026 (proyek `contoh-desain-feed-upg`, `carousel-cabut-saat-sakit`, `beforeafter-*`, `feed-promo-scaling`, `simulasi-grid-ig`), **di-ACC Dir 2 Des 2026 ("fix mi, sudah bagus")**. Hanya untuk **UPG**; Ruma Dental punya skill sendiri.

## Aturan tetap (jangan ditawar tanpa Dir)
| Unsur | Ketentuan |
|---|---|
| Warna, logo, huruf | Dari brand style guide UPG (`panduan-visual-terpadu`): oranye #FA7209, oranye tua #CF6515, krem #FFF7EF, teks #2A2A2A; **Nunito saja**; logo asli `logo-upg-mendatar.png`. **Teks di atas oranye = gelap**, bukan putih |
| Latar | **Putih** untuk semua feed (pilihan Dir). Krem hanya untuk elemen kertas (label, kartu, daftar) |
| Ukuran | **Feed & carousel 3:4 = 1080×1440** (tampil utuh di grid profil). **Story 1080×1920 hanya bila Dir/staf minta** |
| Judul | Besar (±92–120 px), **maks. ±6 kata**, satu bagian berstabilo oranye. Harus terbaca di grid seukuran thumbnail Reels |
| Kepala | Logo kiri atas + nama rubrik di sebelahnya. **Pojok kanan atas kosong** (ditutup ikon carousel/Reels Instagram) |
| Unsur khas | Kertas sobek krem + bayangan lembut, selotip, stabilo oranye, foto asli berbingkai putih sedikit miring. Tanpa emoji sebagai ikon, tanpa gradasi, tanpa ilustrasi stok |
| Label & teks kecil | **Label rubrik huruf biasa** ("Promo", "Sebelum & sesudah", "Tanya dokter"), tanpa huruf kapital direnggangkan, tanpa garis pemisah. **Tanpa titik tengah** sebagai pemisah info (pakai koma atau baris baru). Tanpa angka/testimoni karangan (lantai `hallmark`, keputusan Dir 2 Des 2026). Pengecualian: tag foto SEBELUM/SESUDAH |
| Foto | Foto/footage asli UPG. Pasien: mosaik mata bila wajah tampak. **Foto pasien dan hasil PNG tidak masuk repo** (`.gitignore` foto/ out/) |
| Data | Harga, jadwal, syarat, WA **hanya dari data resmi** (skill `upg-video` / catatan Dir). Klaim klinis divalidasi Dir sebelum tayang |

## Jenis desain & template (`templates/`)
| Jenis | Template | Aturan khusus |
|---|---|---|
| **Promo** | `feed-promo.html` | Urutan flyer baku: logo → judul (layanan + harga) → jadwal → foto → benefit → ajakan + WA. "S&K berlaku", "Wajib booking dulu" bila berlaku. Tanpa "kuota terbatas" kecuali dikonfirmasi Dir |
| **Before-after** | `feed-beforeafter.html` | **Feed saja**. Label perawatan di atas judul. **Tanpa nama dokter. Tanpa tulisan "sudah izin".** Wajib "Hasil tiap orang berbeda-beda." berstabilo. **Lingkaran penanda (`.cincin`) hanya untuk kasus cabut gigi** (satu gigi); kasus banyak gigi (bleaching, gigi tiruan, behel, scaling) tanpa lingkaran. Foto sebelum/sesudah sudut & cahaya sama, tanpa filter/edit (tanya bila tampak diedit). Izin tertulis pasien wajib, dicatat internal di `IZIN.md` proyek |
| **Carousel** | `carousel.html` | 5–7 slide 3:4. Slide 1 sampul (judul + foto + "Geser →"), slide isi 1 poin per slide (daftar kertas, `tanda ok` ✓ / `tanda awas` !), slide terakhir ajakan + "Jangan tunggu sakit untuk ke dokter gigi." + "Simpan / tanya lewat DM" |
| Rubrik edukasi lain (tebak 3 clue, tim A/B, fakta gigi) | turunkan dari carousel/feed di atas | Ide dari trial `contoh-desain-feed-upg`; ikuti aturan tetap (putih, 3:4, judul pendek) |

Ritme grid yang disetujui (simulasi `simulasi-grid-ig/v2`): **2 Reels + 1 feed per baris**; Reels (thumbnail gelap) berselang-seling dengan feed putih.

## Alur kerja
1. **Brief singkat**: jenis, topik, data resmi, foto. Kalau data/klaim belum ada → tanya sekali atau tandai "[perlu validasi Dir]".
2. **Teks dulu**: tulis judul (≤6 kata) + isi per slide di chat. Untuk materi klinis/promo, minta OK teks sebelum desain.
3. **Siapkan proyek**: `python3 .claude/skills/desain-grafis-upg/scripts/desain.py siapkan upg-video-projects/<slug> <promo|beforeafter|carousel>` → taruh foto di `<slug>/foto/`, ubah teks di HTML (jangan ubah `upg.css`).
4. **Cek**: `desain.py cek <slug>/<file>.html` harus **kesalahan: 0** (peringatan titik tengah & label kapital juga dibereskan); lalu `node .claude/skills/hallmark/scripts/sloplint.mjs <slug>/<file>.html` (tanpa `--render`): bereskan semua FAIL kecuali pengecualian tetap: "no Hallmark stamp" (aturan website), "pure #fff" (latar putih = keputusan Dir), tanda pisah rentang hari/jam ("Senin–Jumat", "10.00–14.00"), dan tag foto SEBELUM/SESUDAH huruf kapital (disetujui Dir). (ukuran, keluar bidang, teks < 24 px, pojok kanan atas, foto terbaca). Lalu periksa manual dengan daftar `antislop-gesso/references/rules.md` (tanpa emoji ikon, tanpa em dash, tanpa label berlebihan) dan `antislop-copywriting`.
5. **Ekspor**: `desain.py ekspor <slug>/<file>.html` → `<slug>/out/*.png`. **Lihat PNG-nya** sebelum dikirim; untuk feed baru, bayangkan di grid (kecilkan ke ±360 px lebar).
6. **Kirim di chat** + catatan yang perlu divalidasi. Tidak ada unggah otomatis; posting manual oleh tim. ACC akhir oleh Dir (sesi Dir) atau staf pembuat (sesi staf, sesuai CLAUDE.md).

## Skill pendukung (dipakai otomatis, tidak perlu dilaporkan)
`panduan-visual-terpadu` (brand), `hallmark` (lantai anti-AI-slop + `sloplint`), `uupm-banner-design` (tipografi tebal, area aman), `upg-video` (data resmi, thumbnail Reels), `social-post-design` (prinsip layout), `antislop-gesso` + `antislop` + `antislop-copywriting` (anti tampilan AI), `design-critique`, `accessibility-review`, `carousel-writer`, `before-after-and-transformation` (aturan kejujuran before-after), `caption-writer` + `hashtag-strategy` (caption).
