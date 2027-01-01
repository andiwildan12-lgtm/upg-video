---
name: desain-grafis-upg
description: Membuat desain grafis statis UPG Dental Care untuk Instagram (feed promo, fakta gigi, tebak 3 clue, kamu tim mana, carousel, before-after; story hanya bila diminta) dengan gaya baku versi 1 Jan 2027: foto klinik dipudarkan jadi latar krem, feed 3:4 (1080x1440), judul Poppins besar maks. ±6 kata berstabilo oranye, kotak dan foto lurus, logo kiri atas, pojok kanan atas kosong. Pakai setiap kali Dir atau staf meminta feed, postingan, carousel, before-after, flyer/poster promo, atau desain Instagram untuk UPG (bukan Ruma). Template + skrip siapkan/cek/ekspor ada di skill ini.
---

# Desain grafis UPG (feed Instagram)

> **Cakupan (keputusan Dir 2 Des 2026): skill ini = gaya desain UPG HERTASNING.** UPG Antang akan punya skill/gaya desain sendiri (belum dibuat). Sampai ada, desain untuk Antang **tanya Dir dulu**; jangan anggap gaya ini otomatis berlaku untuk Antang. Data (WA, alamat, harga, isi paket) & footage hanya dari skill `upg-hertasning-video`; jangan tertukar dengan Antang/Ruma.

Gaya baku hasil trial 1-2 Des 2026 (proyek `contoh-desain-feed-upg`, `carousel-cabut-saat-sakit`, `beforeafter-*`, `feed-promo-scaling`, `simulasi-grid-ig`), **di-ACC Dir 2 Des 2026 ("fix mi, sudah bagus")**. Hanya untuk **UPG**; Ruma Dental punya skill sendiri.

> **Versi 1 Jan 2027 (acuan: carousel dan story Instagram UPG yang disetujui Dir 31 Des 2026).** Yang berubah: latar foto klinik pudar (bukan putih polos), huruf Poppins, kotak dan foto lurus, tanpa kertas sobek dan selotip. Semua template sudah ikut lewat `templates/upg.css`. Nama kelas lama (`.sobek`, `.stabilo`) tetap dipakai, tampilannya saja yang baru. Bila bagian lain di berkas ini masih menyebut latar putih, kertas sobek, atau selotip, tabel di bawah yang menang. Sebelum mulai, lihat dulu postingan terakhir akun supaya sewarna.

## Aturan tetap (jangan ditawar tanpa Dir)
| Unsur | Ketentuan |
|---|---|
| Warna, logo, huruf | Dari brand style guide UPG (`panduan-visual-terpadu`): oranye #FA7209, oranye tua #CF6515, krem #FFF7EF, teks #2A2A2A; **Poppins saja**; logo asli `logo-upg-mendatar.png`. **Teks di atas oranye = gelap**, bukan putih. **Teks kecil (< 48 px: rubrik, kicker, label clue, kalimat penutup) = #2A2A2A**; oranye #FA7209 untuk stabilo, blok, aksen; oranye tua #CF6515 hanya untuk judul besar ≥ 48 px tebal (keputusan Dir 2 Des 2026, kontras) |
| Latar | **Foto klinik tanpa orang, dipudarkan** di bawah lapisan krem (`aset/latar-klinik.jpg`, boleh diganti foto klinik lain). Jangan polos, jangan gradasi warna lain |
| Ukuran | **Feed & carousel 3:4 = 1080×1440** (tampil utuh di grid profil). **Story 1080×1920 hanya bila Dir/staf minta** |
| Judul | Poppins 800, ±82–112 px, **maks. ±6 kata**, satu bagian berstabilo oranye muda #FDB27C. Harus terbaca di grid seukuran thumbnail Reels |
| Kepala | Logo kiri atas + nama rubrik di sebelahnya. **Pojok kanan atas kosong** (ditutup ikon carousel/Reels Instagram) |
| Unsur khas | Stabilo oranye, kartu putih lurus bersudut 18 px, kotak oranye penuh dengan teks gelap untuk ajakan, foto asli bersudut 18 px. **Semua lurus, tidak miring.** Warna bertahap halus dan bagian bawah tidak kosong. Tanpa kertas sobek, selotip, emoji sebagai ikon, ilustrasi stok |
| Label & teks kecil | **Label rubrik huruf biasa** ("Promo", "Sebelum & sesudah", "Tanya dokter"), tanpa huruf kapital direnggangkan, tanpa garis pemisah. **Tanpa titik tengah** sebagai pemisah info (pakai koma atau baris baru). Tanpa angka/testimoni karangan (lantai `hallmark`, keputusan Dir 2 Des 2026). Pengecualian: tag foto SEBELUM/SESUDAH |
| Aset dari internet | **Hanya yang bebas hak cipta** (domain publik / CC0 / lisensi bebas pakai komersial), keputusan Dir 2 Des 2026. Cari di Wikimedia Commons dll., cek halaman lisensinya, catat sumber + lisensi di `FOTO.md` proyek, tulis kredit singkat di desain bila lisensi meminta atau foto arsip ("Foto: arsip …, domain publik"). Aset milik UPG sendiri tetap diutamakan |
| Foto iklan | **Promo/iklan: wajah dokter tidak boleh tampak** (kode etik, keputusan Dir 2 Des 2026). Pakai foto **tangan dokter** saat tindakan (scaling, kontrol behel, PSA, dll.) atau alat/hasil. Konten edukasi (carousel tanya dokter, fakta gigi) tetap boleh menampilkan dokter |
| Foto | Foto/footage asli UPG. Pasien: mosaik mata bila wajah tampak. **Foto pasien dan hasil PNG tidak masuk repo** (`.gitignore` foto/ out/) |
| Data | Harga, jadwal, syarat, WA **hanya dari data resmi** (skill `upg-video` / catatan Dir). Klaim klinis divalidasi Dir sebelum tayang |

## Wajib ikut gaya baku (keputusan Dir 2 Des 2026)
**Apa pun yang didesain, oleh Dir maupun tim marketing, tidak boleh keluar dari gaya baku ini**: semua desain memakai `upg.css` (latar foto klinik pudar, kartu lurus, stabilo oranye, Poppins, logo kiri atas, pojok kanan atas kosong) dan harus lolos `desain.py cek`. Tidak ada warna, huruf, ornamen, atau tema lain di luar brand style guide, termasuk untuk momen khusus.
- Kalau permintaan mengarah keluar gaya (mis. "pakai warna hijau-emas Lebaran", "pakai template Canva", "tambah ornamen ketupat/kembang api", huruf latin indah), Claude **tetap membuat dalam gaya baku** dan menjelaskan singkat alasannya; nuansa momen cukup lewat kata-kata, foto asli tim/klinik, dan stabilo.
- Jenis baru yang direncanakan Dir (dibuat saat diminta, ikut aturan di atas):
  - **Story info layanan** (perubahan jam pelayanan, libur, jadwal khusus): story 1080×1920, judul besar ("Jam layanan berubah"), jam/tanggal di kertas krem, berlaku mulai tanggal berapa, cabang mana. **Jam & tanggal hanya dari Dir/data resmi.**
  - **Ucapan hari besar** (Tahun Baru, Idul Fitri, Idul Adha, dll.): feed 3:4 dan/atau story bila diminta, kalimat ucapan pendek berstabilo, foto asli tim/dokter UPG bila ada, tanpa promo/harga kecuali Dir minta, tanpa ilustrasi stok/clipart.
  Setelah contoh pertama di-ACC Dir, simpan sebagai template di `templates/` + masukkan ke tabel contoh resmi.

## Jenis desain & template (`templates/`)
| Jenis | Template | Aturan khusus |
|---|---|---|
| **Promo** | `feed-promo.html` | Urutan flyer baku: logo → judul (layanan + harga) → jadwal → foto → benefit → ajakan + WA. "S&K berlaku", "Wajib booking dulu" bila berlaku. Tanpa "kuota terbatas" kecuali dikonfirmasi Dir |
| **Before-after** | `feed-beforeafter.html` | **Feed saja**. Label perawatan di atas judul. **Tanpa nama dokter. Tanpa tulisan "sudah izin".** Wajib "Hasil tiap orang berbeda-beda." berstabilo. **Lingkaran penanda (`.cincin`) hanya untuk kasus cabut gigi** (satu gigi); kasus banyak gigi (bleaching, gigi tiruan, behel, scaling) tanpa lingkaran. Foto sebelum/sesudah sudut & cahaya sama, tanpa filter/edit (tanya bila tampak diedit). Izin tertulis pasien wajib, dicatat internal di `IZIN.md` proyek |
| **Carousel** | `carousel.html` | 5–7 slide 3:4. Slide 1 sampul (judul + foto + "Geser →"), slide isi 1 poin per slide (daftar kertas, `tanda ok` ✓ / `tanda awas` !), slide terakhir ajakan + "Jangan tunggu sakit untuk ke dokter gigi." + "Simpan / tanya lewat DM" |
| **Fakta gigi** | `feed-fakta.html` | Judul pertanyaan + jawaban singkat + foto dokter + **kutipan asli dokter** (dari rekaman/ucapan, bukan karangan) + "Simpan untuk nanti" |
| **Tebak 3 clue** | `feed-tebak.html` | Foto benda/alat/kondisi + 3 clue pendek (divalidasi dokter). Jawaban tidak ditulis di gambar (di caption/komentar) |
| **Kamu tim mana?** | `feed-tim.html` | Dua pilihan A/B relatable (menyentil kebiasaan, bukan orangnya), 2 foto asli, label maks. ±4 kata, ajakan "Komen A atau B" |
| **Story info layanan** | `story-info.html` | Libur, perubahan jam, jadwal khusus. Tanggal besar, judul berstabilo, kotak oranye berisi WA. Jam dan tanggal hanya dari Dir/data resmi. `desain.py siapkan <folder> info` |
| **Iklan Meta (berbayar)** | `iklan.html` | Feed **4:5** (`iklan45`) + story 9:16. Logo saja, pembuka keluhan, judul + harga terbesar, foto tangan dokter saja, S&K, WA. Wajib `teks-iklan.md`. Detail: bagian "Varian iklan" |
| **Ucapan hari besar** | `ucapan.html` | Feed 3:4 + story 9:16. **Satu gambar utama** (lembar kalender kertas, atau foto tim/arsip bebas hak cipta + kredit), judul pendek berstabilo, satu kalimat hangat ≤12 kata, "Salam hangat dari UPG Dental Care.". Tanpa promo/clipart |
| **Katalog WhatsApp admin** | `katalog-wa-hertasning/katalog.html` (contoh) | Persegi **1080x1080** (`.canvas.kotak`). Logo + nama koleksi, foto tangan/gigi berbingkai, nama layanan + **harga berstabilo** + 1 baris keterangan di kertas krem (keputusan Dir 3 Des 2026: harga ditulis di gambar; bila harga berubah, gambar diekspor ulang). Foto kurang: ambil dari folder Drive **"Before After"** (`1lvH2TihGOz4mxnTOkLWATrdSzXdqJNvW`), pakai foto *after* yang rapi; tanpa foto rontgen, tanpa luka/jahitan. Data item di `katalog.csv` |

Ritme grid yang disetujui (simulasi `simulasi-grid-ig/v2`): **2 Reels + 1 feed per baris**; Reels (thumbnail gelap) berselang-seling dengan feed putih.

**Jenis konten baru (keputusan Dir 2 Des 2026: "tim marketing bisa tambah terus"):** Dir dan staf boleh langsung membuat jenis/rubrik baru di proyeknya (mis. "Mitos atau fakta", "Sehari di klinik", "Tanya jawab"), dengan syarat tetap memakai `upg.css` dan aturan tetap di atas (latar foto klinik pudar, 3:4, judul pendek berstabilo, kartu lurus, pojok kanan atas kosong) dan lolos `desain.py cek`. Untuk dijadikan **template resmi** di skill ini: sesi Dir langsung ditambahkan; sesi staf dikirim sebagai **usulan** (cabang `usulan/<nama>-<topik>`, lihat CLAUDE.md) beserta contoh PNG-nya.

**Contoh lama (tiru isi dan urutannya, tampilannya ikut template baru; ACC Dir 2 Des 2026, semua sudah di template baku 3:4, lolos `desain.py cek`), tiru strukturnya:**
| Jenis | Proyek |
|---|---|
| Carousel edukasi, ucapan dokter + jurnal | `carousel-psa` |
| Carousel edukasi, langsung dari pedoman/riset | `carousel-scaling-atau-tambal` |
| Carousel edukasi + promo di akhir | `carousel-scaling-pertama-kali` |
| Carousel tanya jawab (isi klinis belum bersumber: **perlu dicek dokter sebelum dipakai ulang**; tiru tata letaknya saja, bukan isinya) | `carousel-cabut-saat-sakit` |
| Feed promo | `feed-promo-scaling` |
| Iklan Meta (scaling, behel, PSA mulai Rp1,2 jutaan) | `iklan-scaling-hertasning`, `iklan-behel-hertasning`, `iklan-psa-hertasning` |
| Iklan Meta + foto sebelum/sesudah kecil + panel kertas krem (ACC Dir 7 Des 2026) | `iklan-behel-beforeafter-hertasning` |
| Ucapan hari besar | `ucapan-tahun-baru`, `ucapan-sumpah-pemuda` |
| Before-after (cabut = pakai lingkaran; bleaching & gigi tiruan = tanpa) | `beforeafter-cabut-geraham`, `beforeafter-bleaching`, `beforeafter-gigi-tiruan-depan` |
Foto tiap proyek tidak ada di repo; sumbernya di `FOTO.md` proyek itu.

## Varian iklan berbayar (Meta Ads), pola hasil trial 2 Des 2026
Iklan memakai latar foto klinik pudar yang sama dengan feed (bukan latar oranye penuh). Contoh: `iklan-scaling-hertasning` (A + story), `iklan-behel-hertasning`, `iklan-psa-hertasning` (harga resmi mulai Rp1,2 jutaan, keputusan Dir 2 Des 2026).
- **Ukuran wajib:** feed **4:5 = 1080x1350** (kelas `.canvas.iklan45`; feed iklan Meta memotong 3:4) + **story/reels 9:16** (`.canvas.story`, atas 250 px & bawah 340 px kosong).
- **Isi:** logo saja (**tanpa label "Promo"**), pembuka keluhan kecil berupa **pernyataan**, bukan pertanyaan yang menebak kondisi penonton (mis. "Karang gigi perlu dibersihkan.", aturan Meta di `caption-platform.md`), **judul + harga paling besar** berstabilo, 1-2 baris detail (jadwal/cicilan), **foto tangan dokter saja** (tanpa wajah dokter), "S&K berlaku", ajakan + tombol WA.
- **Foto sebelum/sesudah di iklan** (arahan Dir 7 Des 2026, menghindari pelanggaran aturan Meta/TikTok): boleh, tapi **kecil** (2 foto kecil berdampingan, tinggi ±200 px, bukan fokus utama), dengan keterangan "Contoh hasil perawatan pasien UPG." + "Hasil tiap orang berbeda-beda." berstabilo. **Harga tetap fokus terbesar.** Siapkan juga versi tanpa sebelum/sesudah sebagai cadangan bila iklan ditolak. Contoh: `iklan-behel-beforeafter-hertasning`.
- Happy Hour ditulis sebagai **"Happy Hour, khusus reservasi Senin–Jumat, jam 10.00–14.00 WITA"**; tanpa snack/es krim.
- Setiap iklan punya `teks-iklan.md`: 3 teks utama (keluhan, harga, edukasi; ≤125 karakter), judul ≤40, deskripsi ≤30, rencana uji 7 hari (metrik: biaya per chat WA) + tabel log. Kalimat klinis hanya dari ucapan dokter/jurnal yang sudah di-ACC.
- Paket untuk tim: zip berisi PNG + teks iklan + `BACA-DULU.txt`, disimpan di `dist/` (tidak masuk repo karena foto pasien).

## Ucapan hari besar (keputusan Dir 2 Des 2026)
Gaya baku, tanpa promo, tanpa clipart/kembang api/warna tema lain. Pola yang sedang diuji: **satu gambar besar dari unsur kertas** (mis. lembar kalender sobek berpita oranye, `ucapan-tahun-baru`) + judul pendek berstabilo + satu kalimat hangat + "Salam hangat dari UPG Dental Care.". Versi teks saja dinilai Dir "kurang": **selalu ada satu gambar utama**. Contoh: `ucapan-tahun-baru` (kalender), `ucapan-sumpah-pemuda` (foto arsip 1928 + kredit). Foto arsip/internet hanya yang bebas hak cipta + kredit. Feed 3:4 + story 9:16.

**Galeri semua template:** `galeri-template.jpg` di folder skill ini (kirim ke staf bila bertanya "ada desain apa saja").

**Pembagian kerja (keputusan Dir 2 Des 2026):** yang wajib dijaga Claude adalah **gaya** (aturan tetap + template di atas). Perapian teknis kecil (geser posisi, potong foto, ganti kata) boleh dikerjakan tim marketing sendiri, asal hasil akhirnya tetap lolos `desain.py cek`.
Sisa perapian kecil dan tambahan kecil pada template/contoh juga boleh dikerjakan tim marketing sebagai **usulan** (pesan Dir 2 Des 2026: "sisa edit tambahan-tambahan kecil mungkin akan tim marketing edit tambahkan"); aturan gaya di atas tetap, tidak berubah.

## Cara tim marketing meminta (contoh kalimat)
| Mau buat | Kirim ke Claude |
|---|---|
| Iklan Meta | "Bikin iklan [layanan] cabang Hertasning, feed + story + teks iklan" |
| Ucapan hari besar | "Bikin ucapan [hari besar], feed + story" (lampirkan foto tim bila ada) |
| Promo | "Bikin feed promo [layanan]" (data harga/jadwal harus sudah resmi; kalau belum ada, Claude bertanya ke Dir) |
| Fakta gigi | "Bikin feed fakta gigi: [topik], pakai kutipan drg. [nama] dari video [proyek]" |
| Tebak 3 clue | "Bikin feed tebak 3 clue tentang [alat/kebiasaan]" |
| Kamu tim mana | "Bikin feed tim A/B: [pilihan A] atau [pilihan B]" |
| Carousel | "Bikin carousel [jumlah] slide tentang [topik]" |
| Before-after | "Bikin before-after dari 2 foto ini, sudah izin pasien, perawatannya [jenis]" + kirim 2 foto |
Lampirkan foto bila ada (dokter/klinik/pasien yang sudah izin). Tanpa foto, Claude memakai foto dari footage klinik yang sudah ada.

## Sumber isi klinis (keputusan Dir 2 Des 2026)
Isi klinis carousel/feed edukasi diambil dengan salah satu cara ini:
1. **Ucapan dokter UPG** (dari footage/rekaman) **dicocokkan dengan jurnal, pedoman, atau buku teks**. Kalau bertentangan, laporkan ke Dir; jangan ditayangkan dulu.
2. **Langsung dari jurnal, riset, atau pedoman resmi** (mis. sekolah kedokteran gigi, PDGI, Kemenkes, ADA), walau foto tetap dari footage/foto UPG.
Aturan: cari lewat WebSearch (sumber utama: PubMed/PMC, pedoman universitas/organisasi profesi; hindari blog/situs jualan), catat daftar sumber di komentar HTML proyek, tulis **baris sumber singkat di slide terakhir** (≥24 px), dan tandai di laporan kalimat mana yang **kesimpulan Claude** (tidak tertulis langsung di sumber). Tanpa angka/statistik yang tidak ada di sumber. Contoh: cara 1 = `carousel-psa` (ucapan drg. Naya & drg. Arham + Cochrane, AAE; **contoh resmi, ACC Dir 2 Des 2026**, salin strukturnya untuk topik lain); cara 2 = `carousel-scaling-atau-tambal`.

## Alur kerja
1. **Brief singkat**: jenis, topik, data resmi, foto. Isi klinis: ikuti "Sumber isi klinis" di atas; data promo hanya dari data resmi.
   **Foto/footage belum ada di sesi** (foto pasien memang tidak disimpan di repo): Claude **meminta tim marketing menyediakan footage** (link Google Drive atau unggah), sebutkan adegan apa saja yang dibutuhkan per slide. Untuk membuat ulang/mengubah desain yang sudah ada, lihat `FOTO.md` di folder proyeknya (nama footage, detik, isi). Setiap proyek desain baru menulis `FOTO.md` serupa (keputusan Dir 2 Des 2026).
2. **Teks dulu**: tulis judul (≤6 kata) + isi per slide di chat. Untuk materi klinis/promo, minta OK teks sebelum desain.
3. **Siapkan proyek**: `python3 .claude/skills/desain-grafis-upg/scripts/desain.py siapkan upg-video-projects/<slug> <promo|beforeafter|carousel|fakta|tebak|tim>` → taruh foto di `<slug>/foto/`, ubah teks di HTML (jangan ubah `upg.css`).
4. **Cek**: `desain.py cek <slug>/<file>.html` harus **kesalahan: 0** (alat ini juga memeriksa ukuran iklan 4:5 dan teks yang tertimpa foto/kertas di titik mana pun pada barisnya) (peringatan titik tengah & label kapital juga dibereskan); lalu `node .claude/skills/hallmark/scripts/sloplint.mjs <slug>/<file>.html` (tanpa `--render`): bereskan semua FAIL kecuali pengecualian tetap: "no Hallmark stamp" (aturan website), "pure #fff" (kartu putih), tanda pisah rentang hari/jam ("Senin–Jumat", "10.00–14.00"), tag foto SEBELUM/SESUDAH huruf kapital, dan stabilo satu bagian judul (ciri khas UPG, disetujui Dir). (ukuran, keluar bidang, teks < 24 px, pojok kanan atas, foto terbaca). Lalu periksa manual dengan daftar `antislop-gesso/references/rules.md` (tanpa emoji ikon, tanpa em dash, tanpa label berlebihan) dan `antislop-copywriting`.
   **Cara menjalankan di sesi cloud** (modul Python `playwright` belum terpasang): `pip install --target <folder-scratch>/pw playwright`, lalu jalankan dengan `PYTHONPATH=<folder-scratch>/pw PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 .claude/skills/desain-grafis-upg/scripts/desain.py cek ...` (sama untuk `ekspor`). Jangan lewati cek hanya karena modul belum ada.
5. **Ekspor**: `desain.py ekspor <slug>/<file>.html` → `<slug>/out/*.png`. **Lihat PNG-nya** sebelum dikirim; untuk feed baru, bayangkan di grid (kecilkan ke ±360 px lebar).
6. **Kirim di chat** + catatan yang perlu divalidasi. Tidak ada unggah otomatis; posting manual oleh tim. ACC akhir oleh Dir (sesi Dir) atau staf pembuat (sesi staf, sesuai CLAUDE.md).

## Skill pendukung (dipakai otomatis, tidak perlu dilaporkan)
`panduan-visual-terpadu` (brand), `hallmark` (lantai anti-AI-slop + `sloplint`), `uupm-banner-design` (tipografi tebal, area aman), `upg-video` (data resmi, thumbnail Reels), `social-post-design` (prinsip layout), `antislop-gesso` + `antislop` + `antislop-copywriting` (anti tampilan AI), `design-critique`, `accessibility-review`, `carousel-writer`, `before-after-and-transformation` (aturan kejujuran before-after), `caption-writer` + `hashtag-strategy` (caption).
