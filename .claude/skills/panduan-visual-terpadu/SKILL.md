---
name: panduan-visual-terpadu
description: Aturan visual TERKUNCI untuk tiga akun (UPG Dental Care, Ruma Dental, GrowWith) dari deck Canva "Panduan Visual Terpadu": palet, font, kontras, logo, urutan flyer, gaya bahasa, funnel + CTA, area aman video, struktur video, editing per brand, foto, larangan antar-akun, checklist unggah. Baca sebelum membuat grafis, cover, caption, atau video untuk akun mana pun, bersama skill identitas brand-nya. Setelah render video apa pun, jalankan scripts/cek_area_aman.py (lembar area aman); edit manual CapCut/Canva pakai aset/bingkai-area-aman-1080x1920.png.
---

# Panduan Visual Terpadu (UPG · Ruma · GrowWith): DIKUNCI

Sumber: deck Canva "Panduan Visual Terpadu" (https://canva.link/0m2f1ndo9c44tsi, DAHbTZUHi_Q), versi yang sudah diperbaiki dan disimpan 20 Nov 2026 setelah audit antislop 001 (laporan: repo `upg-video`, `docs/audit-canva-panduan-001-2026-11-20.md`).

**Skill bersama:** salinan identik ada di repo `upg-video` dan `ruma-video` (daftar di `.claude/skill-bersama.txt`). Ubah di satu repo, lalu jalankan `bash .claude/scripts/skill-bersama.sh kirim` supaya repo satunya ikut terbarui.
Keputusan Dir: "Canva ikut skill", lalu isi Canva dikunci sebagai aturan skill ("ambil sebagai skill dan lock").

**Status kunci:** semua aturan di bawah adalah keputusan tetap. Jangan ditanyakan ulang. Perubahan hanya bila Dir meminta: Canva dan skill ini diperbarui bersamaan, lalu disinkronkan ke kedua repo.
**Bila bertentangan:** untuk UPG, skill `upg-video` + skill cabang menang. Untuk Ruma, skill `ruma-dental-video` (repo `ruma-video`) menang, tetapi selisihnya dicatat dan ditanyakan ke Dir.
**Label "usulan":** bagian GrowWith yang di Canva bertanda *usulan awal* (proporsi warna, grafis, kolom editing) dipakai sebagai bawaan sampai Dir mengesahkan.

## 1. Peran tiga akun

| Akun | Fungsi | Funnel | Rasa | Warna dominan | Isi |
|---|---|---|---|---|---|
| UPG Dental Care (Hertasning) | klinik volume tinggi, kepercayaan, promo layanan | IG TOFU–BOFU, TikTok TOFU–MOFU | ramah, hangat, jelas, konsisten | Oranye #FA7209 | edukasi, layanan, promo, testimoni |
| Ruma Dental | klinik premium, bersih, nyaman | IG TOFU–BOFU, TikTok TOFU–MOFU | segar, tenang, terpercaya, elegan | Turquoise #28CDBD | edukasi, layanan, teknologi, testimoni |
| GrowWith | mengenalkan orang-orang UPG dan Ruma lewat cerita (akun gabungan) | **TOFU saja** | hidup, jujur, seru diikuti | Hijau #01AB7A + Orange #F28621 | cerita orang; **tanpa** promo, harga, WhatsApp, reservasi, ajakan melamar |

Satu brand, satu rasa: konten UPG tidak memakai palet Ruma, dan sebaliknya. GrowWith punya identitas sendiri.
Panduan UPG di deck berlaku untuk UPG Hertasning; UPG Antang memakai aturan visual video yang sama, data cabang tetap dari skill cabangnya. **Desain grafis Antang: tanya Dir dulu** (belum punya gaya desain, keputusan Dir 2 Des 2026).

## 2. Palet

**UPG** (sama dengan `upg-video/references/brand.md`):
Krem #FFF7EF (latar dominan) · Oranye #FA7209 (aksen, CTA, penekanan) · Oranye Tua #CF6515 (teks sekunder, judul besar di atas krem) · Teks Gelap #2A2A2A (teks isi, teks di atas oranye) · Kuning-Amber #F8C000 (gradasi logo).
Video Gaya 3: Krem #FFF1D0 + Cokelat-Oranye Tua #7A3608. Turquoise tidak dipakai.

**Ruma:** Turquoise #28CDBD (utama, blok aksen) · Mint White #E8F8F6 (latar lembut) · Deep Teal #354B49 (judul dan teks) · Silver Grey #54665D (garis, pendukung) · Soft Grey #F4F5F4 (latar alternatif).
Proporsi: putih 50%, turquoise 25%, mint 15%, silver 5%, deep teal 5%. Orange tidak dominan.

**GrowWith:** Soft White #F3F4F7 (latar) · Hijau #01AB7A (judul besar, blok) · Orange #F28621 (aksen, highlight) · Hitam #020202 (semua teks isi).
Proporsi (usulan): putih/soft 50%, hijau 20%, orange 20%, hitam 10%.

## 3. Font

| Medium | UPG | Ruma | GrowWith |
|---|---|---|---|
| Grafis | Poppins ExtraBold (judul, harga) + Poppins (isi) | Neue Montreal (judul) + Montserrat (isi) | Neue Montreal + Montserrat |
| Video | Poppins; Gaya 3 boleh Alfa Slab One + Caveat + Courier Prime | Neue Montreal + Montserrat | Neue Montreal + Montserrat |

- Maksimal 2 keluarga font per desain (kecuali video Gaya 3 UPG).
- Huruf kapital semua hanya untuk judul retro Gaya 3. Bold hanya untuk informasi penting.
- Font Ruma "Poppins + Open Sans" (versi lama halaman 3) **sudah diganti** ke Neue Montreal + Montserrat (berlaku; selama file Neue Montreal belum ada, render memakai Montserrat).

**Hierarki ukuran (kanvas 1080 × 1350):** headline 64–90 px · subjudul 40–52 · isi 26–32 · keterangan 20–24 · disclaimer 16–18 · harga dan CTA 40–56 · jarak baris 1,2–1,4×.

## 4. Kontras (Hard Gate, sejalan antislop R-25)

| Brand | Salah | Benar |
|---|---|---|
| UPG | putih di atas oranye #FA7209 (±2,8:1); judul oranye di atas krem (pudar) | teks #2A2A2A di atas oranye (±5:1); judul #2A2A2A atau #CF6515 (judul besar) di atas krem |
| Ruma | teks turquoise di atas putih/mint (2:1) | teks Deep Teal; di atas turquoise pakai Deep Teal (4,7:1) |
| GrowWith | putih kecil di atas hijau (2,95:1); putih di atas orange (2,3:1); hijau kecil di atas putih (3:1) | hitam di atas hijau (7,0:1), di atas orange (8,1:1), di atas putih |

Cek cepat: buka di HP, kecerahan sedang. Kalau harus menyipitkan mata, kontras belum cukup.

## 5. Logo dan layout

- UPG punya **versi logo mendatar resmi** (ikon kiri, tulisan kanan; disetujui Dir 23 Nov 2026) untuk video: logo pojok dan penutup. Versi tegak tetap sah.
- Logo asli, proporsi ikon dan tulisan tidak diubah, tanpa bayangan berlebihan, ada ruang kosong, tidak di atas foto ramai.
- Posisi: feed edukasi di bawah atau sudut atas · flyer di atas atau bawah · story di atas, ukuran proporsional · banner di area yang mudah terlihat. GrowWith: logo di atas.
- Layout: hierarki jelas, seimbang, rata konsisten, ruang kosong cukup.
- **Urutan flyer promo (UPG dan Ruma):** logo → headline → gambar utama → nama layanan → harga → benefit → ajakan reservasi → nomor WhatsApp.
- Format: feed/carousel 1080 × 1350, story 1080 × 1920. **Pembaruan UPG 2 Des 2026:** feed/carousel UPG = **3:4 (1080 × 1440), latar foto klinik pudar** (`desain-grafis-upg`, 1 Jan 2027); 4:5 hanya untuk iklan Meta.
- Ruma: lebih banyak putih, teks lebih sedikit, tanpa blok warna besar yang ramai; hindari kata "murah".
- Tombol carousel "Geser →" boleh (fungsi ajakan geser, bukan dekorasi).

## 6. Gaya bahasa (sapaan semua brand: **kamu**)

| Brand | Rasa | Pakai | Hindari |
|---|---|---|---|
| UPG | ramah, hangat, jelas, to the point | "Gigi ngilu tiap minum dingin? Bisa jadi ini penyebabnya." · "Scaling sekitar 30 menit, gigi bersih, napas lebih segar." | "PROMO GILA!!! BURUAN!!!" · "Dijamin 100% tidak sakit." |
| Ruma | tenang, elegan, meyakinkan | "Setiap tindakan kami jelaskan dulu sebelum dimulai." · "Senyum rapi yang dirancang sesuai bentuk wajahmu." | "Murah meriah, diskon besar-besaran!" · "Gaskeun, bestie!" |
| GrowWith | hidup, jujur, seperti ngobrol | "Hari pertama jadi perawat, ternyata begini rasanya." · "Tebak, siapa yang paling cepat pakai APD lengkap?" | "Promo scaling minggu ini, chat WA sekarang!" · "Kami membuka lowongan, kirim CV Anda." |

Yang membedakan brand adalah nadanya, bukan sapaannya. Klaim terlarang tetap berlaku (mis. "steril", "dijamin", "100%").

## 7. Konten per funnel (mengacu dokumen 017/TOMA-UPG/SMS/06/2026)

| | UPG | Ruma |
|---|---|---|
| TOFU (kenal) | Dokter Menjelaskan, Mitos vs Fakta · CTA: simpan dan bagikan | Ruma Menjelaskan, Kalau Ditunda · CTA: simpan untuk nanti |
| MOFU (pertimbangkan) | Sehari di Klinik, Cerita Pasien · CTA: tanya lewat DM | Tur Klinik, Disiapkan untukmu · CTA: tanyakan langsung |
| BOFU (putuskan) | Flyer promo, Testimoni · CTA: reservasi WhatsApp | Cerita Pasien lintas usia, Before-After + konteks · CTA: jadwalkan konsultasi |

**Pilar tambahan dari tim (keputusan Dir 14 Des 2026):** staf boleh menambah pilar baru tanpa menunggu Dir, dicatat di `pustaka-tim/pilar-tambahan.md` repo brand-nya (nama pilar, funnel, CTA, format, contoh, siapa, tanggal). Pilar tambahan setara dengan pilar di tabel ini. Pilar yang sudah ada tidak dihapus. Style video boleh diganti bebas, asal setiap konten tetap masuk salah satu pilar (tabel ini atau pilar tambahan).

Before-after dan testimoni **wajib izin tertulis pasien**, tanpa klaim berlebihan. Contoh testimoni di desain selalu placeholder yang jelas ("[Kutipan asli pasien, wajib izin tertulis]"), tidak pernah kutipan karangan.

## 8. Video / Reels (semua brand)

- 1080 × 1920; UPG 30 fps, −14 LUFS (sesuai `upg-video/references/produksi.md`).
- **Area aman:** kosongkan ±250 px atas, **±400 px bawah**, ±120 px kanan (teks di y 250–1520).
  - **Alat cek (wajib setelah render, semua brand):** `python3 .claude/skills/panduan-visual-terpadu/scripts/cek_area_aman.py video.mp4` → `video-area-aman.jpg`: semua potongan video dalam satu lembar, area terlarang diarsir merah. Teks/subtitle yang menyentuh merah digeser sebelum dikirim; logo pojok kiri atas pengecualian. Bingkai pemandu untuk CapCut/Canva: `aset/bingkai-area-aman-1080x1920.png` (sembunyikan sebelum ekspor).
- **Struktur 15–60 dtk:** 0–3 dtk HOOK (pertanyaan/masalah pasien, teks besar di sepertiga atas) → isi 1 poin per adegan, potongan 2–4 dtk → **5 dtk terakhir: logo + 1 ajakan sesuai funnel** (TOFU follow/simpan · MOFU tanya di DM · BOFU reservasi WhatsApp).
- **Subtitle selalu ada**, maksimal 2 baris, 5–7 kata per baris. UPG Gaya 1/3 memakai caption per kata (1–3 kata per kemunculan); aturan 2 baris tetap jadi batas atas.
- **Cover/thumbnail:** judul maksimal 6 kata, wajah atau objek jelas, warna brand.
- **Story:** satu pesan per slide, stiker poll/tanya di tengah layar, tidak di area atas/bawah.
- **Gaya terbaru 1 Jan 2027, UPG dan Ruma: `references/gaya-video-2027.md` (wajib dibaca).** Judul hook di **dada**, bukan di sepertiga atas; penutup berisi pertanyaan untuk penonton + tombol komentar.
- UPG: `upg-video/references/gaya-baku.md`. Ruma: `ruma-dental-video/references/aturan-berlaku.md` §2.
- GrowWith: judul hijau/orange besar, teks isi hitam, subtitle jelas, **label nama dan peran** orang yang tampil.

## 9. Editing per brand

| | UPG | Ruma | GrowWith (usulan) |
|---|---|---|---|
| Animasi teks | fade in, slide up, pop ringan | fade halus; footage slow zoom in/out | jump cut mengikuti cerita |
| Transisi | white flash / white fade (**sudah tidak bawaan**, lihat aturan berlaku UPG) | hampir tanpa transisi, cut bersih (**video footage Ruma: standar natural 21 Nov 2026**, lihat aturan berlaku Ruma) | cut langsung |
| SFX | **organik tanpa bunyi perpindahan** (31 Des 2026) | ambience lembut, sangat minim | suara asli lokasi, musik pelan |
| Overlay | label krem, kartu ilustrasi gigi bila perlu, blur data pasien | kartu putih ilustrasi gigi bernomor | label nama dan peran |
| Layout teks | judul di dada + subtitle kotak gelap; Gaya 3: judul retro + coretan | judul kotak putih + Turquoise di dada, subtitle 2–4 kata | teks hitam di atas blok hijau/orange |

## 10. Foto dan grading

- UPG, hangat dan dekat: warm natural, sedikit glow, kulit natural. Dokter tersenyum genuine, interaksi pasien, klinik asli. Hindari foto stok luar negeri, filter dingin kebiruan, pose kaku.
- Ruma, clean dan tenang: soft, low contrast, cahaya merata. Latar bersih, ruang kosong, ekspresi tenang, detail alat/ruangan. Hindari latar berantakan, warna terlalu jenuh, terlalu ramai orang.
- GrowWith, candid: terang, natural, minim filter. Momen spontan, ekspresi asli, ada gerak. Hindari pose formal, wajah pasien tanpa izin, area tindakan yang tidak steril.
- Wajah pasien hanya tampil dengan izin tertulis.
- **Warna rekaman tetap asli**: tanpa koreksi warna, filter, saturasi, atau pertajam. Rekaman iPhone HDR harus jadi warna standar sebelum ditempel teks dan logo, dengan alat Apple, bukan FFmpeg biasa (hasilnya pucat): di Mac `avconvert --preset Preset1920x1080 --source A.MOV --output A-sdr.mov` (pakai `Preset3840x2160` bila akan di-zoom). Di sesi cloud yang tidak punya `avconvert`, minta rekaman versi standar: iPhone, Pengaturan, Kamera, Rekam Video, matikan Video HDR (semua brand).

## 11. GrowWith: tiga format video

1. **Real Storytelling:** kejadian nyata dengan perubahan awal ke akhir, lewat potongan kejadian/percakapan/keputusan/hasil; bukan karyawan bercerita di depan kamera. Contoh: "Hari pertama jadi perawat, hampir menyerah".
2. **POV:** penonton di posisi salah satu orang UPG/Ruma; satu video, satu situasi, satu tujuan, di bawah 30 dtk; bukan "ikuti aktivitas saya seharian". Contoh: "POV: kamu admin, 20 chat masuk bersamaan".
3. **Reality Game:** permainan ringan untuk karakter dan chemistry tim; aturan dirancang, jawaban dan reaksi tidak ditulis. Contoh: "Tim dokter vs tim admin: siapa paling hafal nama alat?".

Semua format: TOFU, tanpa promo/harga/WhatsApp/reservasi/lowongan, wajib izin tampil karyawan.
**Keputusan Dir (20 Nov 2026):** POV staf satu brand (mis. POV Nur FO UPG Hertasning) boleh tayang di akun brand itu; untuk UPG memakai Gaya 3. GrowWith untuk cerita lintas brand.

Grafis GrowWith (usulan): cover video, kutipan cerita, pengenalan tim, ajakan follow. Latar putih/soft, blok hijau dan orange, judul hijau atau hitam, isi hitam.

## 12. Larangan antar-akun

- Orange bukan warna dominan Ruma; turquoise bukan warna dominan UPG.
- Satu konten tidak mencampur font atau palet brand lain.
- **Mirroring** hanya dari TikTok ke IG brand yang sama dengan funnel sama. Tidak antar-brand, tidak ke/dari GrowWith. **Konten baru (sejak 29 Nov 2026) dibuat khusus per platform** — lihat §14.
- GrowWith tidak memuat harga, promo, atau ajakan apa pun selain follow.
- Proporsi logo tidak diubah.

## 13. Checklist sebelum unggah (dipakai di daftar periksa penyerahan)
Cek mutu sebelum draf pertama (brief, Brand/Bukan-AI/Data, penyebab revisi): **`references/gerbang-mutu.md`**.

- [ ] Akun dan brand benar
- [ ] Warna dan font sesuai panduan
- [ ] Teks terbaca di HP (kontras dan ukuran)
- [ ] Logo asli, ruang kosong cukup
- [ ] Video: hook 3 dtk, subtitle, teks di area aman (lembar `cek_area_aman.py` sudah dilihat)
- [ ] Funnel sesuai (TOFU/MOFU/BOFU) dan CTA sesuai funnel
- [ ] Konten klinis sudah direview dokter
- [ ] Data pasien tidak terlihat; angka dan klaim sesuai fakta
- [ ] **Thumbnail/cover sudah dibuat dan dikirim** begitu video final, sebelum lanjut ke konten berikutnya (keputusan Dir 25 Nov 2026, semua brand; detail `produksi-video-klinik` 9a)

## 14. Konten per platform & alur kerja tim (keputusan Dir 29 Nov 2026)
Detail lengkap: **`references/alur-kerja-konten.md`** (wajib dibaca setiap ada footage/konten Reels baru, oleh siapa pun yang memakai repo).
- Empat gaya: **UPG IG** (janji jawaban, layak simpan) · **UPG TikTok** (cold open kalimat dokter, sentilan tingkat 2, cepat, ≥40 dtk, pertanyaan pilihan + Komen) · **Ruma IG** (kalem menjelaskan) · **Ruma TikTok** (pertanyaan relatable, tingkat 1–2). Hook selalu dari footage (H1–H6), bukan kartu teks.
- **Setiap konten Reels: tawarkan paketnya** (TikTok, IG, carousel, before-after bila ada izin), kerjakan **satu per satu** dengan gerbang ACC + thumbnail masing-masing, ukur 7 hari, pola pemenang jadi kiblat.

## 15. Peta skill otomatis
Setiap permintaan konten (Dir maupun staf): buka **`references/peta-skill.md`** dan muat skill yang cocok sendiri, tanpa disebut pengguna dan tanpa dilaporkan.

## Yang belum bisa diselesaikan lewat alat (manual di Canva)

- Halaman duplikat: 6/7 (kontras) dan 9–13 (contoh reels, termasuk halaman 12 yang kosong) belum bisa dihapus/digabung lewat alat. Saran: sisakan 1 halaman kontras + 2 halaman contoh reels (UPG, Ruma).
- Latar halaman palet UPG (hlm 16) masih oranye lama #E97818 → ganti manual ke #FA7209.
- Font di gambar contoh (mockup) belum Poppins/Neue Montreal → ganti manual oleh tim desain.
- Nomor WA Ruma sudah resmi (0898-7735-463, skill `ruma-dental-video`); di deck Canva perlu diganti manual bila masih placeholder.
