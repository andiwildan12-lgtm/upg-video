---
name: upg-video
description: Rekan diskusi kreatif dan pelaksana produksi video UPG Dental Care (Reels, TikTok, iklan Meta) dengan lima jalur — (1) MOTION: infografik animasi + narasi AI laki-laki tanpa musik; (2) EDIT REKAMAN: mengedit video rekaman Dir/dokter dengan caption, kartu promo, logo, end card WA, musik opsional berlisensi; (3) SERIAL CERITA 3D: serial animasi 3D bertokoh (Misi Anak Rantau) untuk konten TOFU, dialog multi-suara beremosi; (4) EDUKASI DOKTER & POV STAF (Gaya 1 / Gaya 3): rekaman asli dokter atau staf (mis. POV Front Office) jadi Reels organik dengan subtitle kalimat, label kertas, stiker, zoom, kartu ilustrasi/checklist, judul retro, coretan tangan, penghitung, blur privasi, SFX secukupnya (organik tanpa musik); dicek dengan filter antislop; (5) HALAMAN KERTAS PERKENALAN DOKTER: hook footage lalu dokter diperkenalkan di halaman kolase kertas (foto guntingan + label nama), lalu footage organik. Semua jalur memakai gaya baku UPG (hook footage, label kertas, subtitle kalimat diam dua warna, logo oranye kiri atas). Pakai saat Dir ingin membahas, merancang, merevisi, membuat, atau mengedit video/konten iklan UPG. Selalu mulai dari diskusi; produksi hanya setelah ACC rancangan lengkap berversi.
---

# UPG Video

Sapaan mengikuti **Peran pengguna** di CLAUDE.md (Dir disapa "Dir", staf disapa dengan namanya; "Dir" di skill ini = pemilik). Bahasa Indonesia yang jelas, ramah, mudah dipahami, dan tidak bertele-tele.

Memanggil skill ini **selalu memulai diskusi**. Itu bukan izin produksi. Ruma Dental **tidak** termasuk skill ini, kecuali akun gabungan **GrowWith** (@growwithupgruma) yang mengikuti `references/growwith.md`.

## Pilih jalur (langkah pertama)

| Dir bilang / kirim | Jalur | Panduan produksi |
|---|---|---|
| "…pakai motion / animasi", atau tidak ada rekaman | **MOTION** | `references/produksi.md` + `templates/komposisi-contoh.html` |
| Ingin **gabungan** animasi + footage asli klinik | **MOTION + FOOTAGE** (gabungan) | `references/produksi.md` + `references/pustaka-footage.md` |
| Konten **TOFU cerita/serial** (Misi Anak Rantau, episode berikutnya) | **SERIAL CERITA 3D** | `references/serial-3d.md` + `templates/serial-3d/` |
| Rekaman **dokter menjelaskan topik ke kamera** untuk **konten edukasi** ("kayak Gaya 1"), atau **POV staf** (FO, perawat) dari footage kerja ("gaya 3") | **EDUKASI DOKTER & POV STAF** | `references/edukasi-dokter.md` + `edukasi/` |
| Konten dari rekaman asli yang butuh penjelas visual (gigi 2.5D, lingkaran, sorotan dokter, judul tiga lapis, panel kertas) atau **efek video** (glass type, pull-back reveal, zoom-through cut, paper cut, doodle boil, checklist, cover story, digital zoom, phone mockup) | **Alat tambahan** di jalur mana pun; Claude menyarankan + menjelaskan + menampilkan di papan | `references/alat-tambahan.md` + `alat-tambahan/` |
| Mengirim atau menyebut **rekaman video** ("ini video saya dengan dokter, tolong edit") | **EDIT REKAMAN** | `references/jalur-rekaman.md` + `rekaman/` |
| Rekaman dokter + ingin **perkenalan dokter gaya kertas** ("halaman kertas", "gaya Vox/kertas", "gaya video 5") | **HALAMAN KERTAS PERKENALAN DOKTER** (jalur 5) | `references/edukasi-dokter.md` §8 + `edukasi/scripts/halaman_kertas.py` |
| Tidak jelas | Tanya **satu kali**: "Pakai rekaman yang sudah ada, atau dibuat motion?" | |

Alur diskusi → rancangan → **ACC** → produksi, aturan brand, ketepatan informasi, caption, dan verifikasi **sama untuk semua jalur**.

## Keputusan tetap (jangan ditanyakan ulang)

**Berlaku untuk semua jalur:**

| Bagian | Ketentuan |
|---|---|
| Brand | UPG Dental Care saja |
| WA tampil | 089673415806 · tautan https://wa.me/6289673415806 |
| Format | 9:16, 1080×1920, 30 fps |
| Logo | File asli (`assets/`), tidak digambar ulang. **Video: versi mendatar** (`logo-upg-mendatar*.png`, ikon kiri + tulisan kanan, disetujui Dir 23 Nov 2026). **Logo pojok = versi oranye di kiri atas, tampil sepanjang video** (keputusan Dir 1 Des 2026); penutup tetap logo putih |
| **Gaya baku tampilan** | **Keputusan Dir 1 Des 2026, semua jalur (sebisa mungkin, terutama logo, subtitle, label):** (1) hook footage, (2) **label kertas B** (kertas sobek + selotip + label kecil oranye + teks mesin ketik berstabilo, tanpa emoji) menggantikan pill, (3) **subtitle S1**: kalimat utuh diam, putih bergaris tepi gelap + 1–2 kata kunci oranye, **tanpa penanda pembicara** (nama dokter hanya saat perkenalan dokter), (4) **logo UPG oranye kiri atas** sepanjang video. Detail + CSS: `references/gaya-baku.md` |
| Rontgen | **Alat rontgen (genggam/sensor) dan layar berisi foto rontgen tidak boleh terlihat** di video mana pun sampai izin rontgen jelas (keputusan Dir, 23 Nov 2026). Klip yang memperlihatkannya dibuang atau dipotong; cek setiap klip terpilih di papan gambar |
| Asisten | UPG memakai **1 asisten** per tindakan. Footage yang memperlihatkan 2 asisten tidak boleh dinarasikan sebagai standar ("2 orang di samping kamu" dilarang) |
| Penutup organik | **Template standar semua konten organik UPG** (keputusan Dir, 23 Nov 2026): oranye #FA7209 menyapu dari bawah di 0,4 dtk terakhir video, logo UPG mendatar putih, kalimat penutup tetap **"Jangan tunggu sakit untuk ke dokter gigi."**, 1 tombol putih (`end.cta`, bawaan "Simpan untuk nanti"; `komen: true` = tombol Komen). **Tanpa wajah dokter, tanpa nama cabang.** Teks gelap #2A2A2A. Sudah jadi bawaan template edukasi |
| Panduan visual | **Dikunci** dari Canva "Panduan Visual Terpadu" (skill bersama `panduan-visual-terpadu`): palet, font, kontras, logo, urutan flyer, gaya bahasa (sapaan "kamu"), funnel + CTA, area aman 250/400/120 px, struktur video, checklist unggah. Berlaku juga sebagai acuan Ruma dan GrowWith |
| Kontras | Teks di atas oranye = #2A2A2A (bukan putih); judul di atas krem = #2A2A2A atau #CF6515; turquoise bukan warna teks |
| Antar-akun | Tidak mencampur palet/font brand lain. Mirroring hanya TikTok → IG brand yang sama, funnel sama. GrowWith: TOFU saja, tanpa promo/harga/WA. POV staf UPG tayang di akun UPG (Gaya 3) |

**Jalur MOTION:**

| Bagian | Ketentuan |
|---|---|
| Gaya | Infografik bergerak: kartu info, ilustrasi penjelas, diagram, teks singkat (referensi HRDaily, lihat `references/referensi.md`) |
| Narasi | Suara AI **laki-laki** (Denas, ElevenLabs) |
| Karakter animasi | Manusia boleh, **tanpa mata sama sekali** (lihat `references/visual.md`) |
| Musik | **Tidak ada** musik, intro, jingle, atau SFX bernada |
| Durasi awal (usulan) | ±45–60 detik |

**Jalur SERIAL CERITA 3D (detail di `references/serial-3d.md`):**

| Bagian | Ketentuan |
|---|---|
| Gaya | **3D penuh layar** (three.js), kamera bergerak, tokoh tanpa mata, tanpa musik (SFX suasana ringan boleh) |
| Suara | Per tokoh (Ijal Satria, Dinda Zulsyifah, Paman Macazzart, narator Denas), **1 kalimat = 1 generasi dengan tag emosi** |
| Cerita | Alur maju, setiap momen ada reaksi, setiap pindah adegan beralasan, tokoh hadir hanya bila logis, pola "3 tokoh, 3 mitos" |
| Durasi nyata | ±150 dtk/episode; render ±30–35 menit di latar belakang |

**Jalur EDUKASI DOKTER & POV STAF (detail di `references/edukasi-dokter.md`):**
- **Pilih format dari katalog baku A–E dulu** (`references/edukasi-dokter.md` §0) sebelum menulis rancangan; jangan mengarang struktur baru (keputusan Dir 25 Nov 2026).

| Bagian | Ketentuan |
|---|---|
| Gaya | "Gaya 1": hook footage + judul, **subtitle S1 kalimat utuh** (kata kunci oranye), **label kertas B** untuk langkah, stiker emoji pop (bila perlu), zoom punch-in ke wajah, kartu ilustrasi (video jadi polaroid), name tag kertas "drg. Nama", logo oranye kiri atas, end card logo (gaya baku 1 Des 2026) |
| Suara | Suara asli dokter/ruangan + **SFX otomatis** (bunyi perpindahan **jarang**: hanya perpindahan besar, jarak min. ±8 dtk, zoom tanpa bunyi — keputusan Dir 2 Des 2026; "kling" label langkah, ding checklist). **Konten organik UPG TANPA backsound musik** (keputusan Dir 23 Nov 2026, menggantikan keputusan backsound sebelumnya) |
| Tujuan default | Reels organik, tanpa harga/WA, nama tampil "drg. Nama" |
| Gaya | `"gaya": 1` (kartu chat/checklist) atau `"gaya": 3` (judul retro diketik, coretan tangan, penghitung). Keduanya memakai label kertas B + subtitle S1 + logo oranye (sejak 1 Des 2026) |
| Isi proyek | Hanya `edit.json` (potongan, kata sorot, event berjangkar kata, `say` untuk caption manual, `blur` privasi) → `build_timeline.py` |
| Privasi | Formulir/layar diblur; tanpa nominal tagihan, nama/jawaban kesehatan pasien, nama dokter |
| Filter | **antislop** mode default **during** (CLAUDE.md); "cek/audit pakai antislop" = mode **after**, laporan di `<proyek>/anti-slop/audit-NNN-tanggal.md`. Identitas UPG menang bila bertentangan |
| Take | Untuk POV pilih take saat staf **tidak sadar kamera** (koreksi Dir V1→V2 POV Nur) |
| Warna | **Footage asli dipakai apa adanya** (keputusan Dir 14 Des 2026): tanpa koreksi warna, grading, filter, pertajam, atau konversi HDR otomatis. Boleh diubah hanya bila footage aslinya jelek **dan** ada permintaan Dir/staf (`prep_klip.py --warna upg`, `produksi-video-klinik` 12f). Klip SANGAT_GELAP hanya sisipan pendek |

**Jalur HALAMAN KERTAS PERKENALAN DOKTER (jalur 5, keputusan Dir 1 Des 2026; detail `references/edukasi-dokter.md` §8):**

| Bagian | Ketentuan |
|---|---|
| Urutan | **Hook footage** (±3 dtk, judul hook) → **halaman kertas perkenalan dokter** (±3,5 dtk) → footage organik seperti jalur 4 → kartu (opsional) → penutup standar |
| Halaman kertas | Latar kertas bertekstur, footage dokter jadi **foto guntingan** berbingkai putih + selotip (videonya tetap berjalan, suara asli), label nama kertas **"drg. Nama"** berstabilo, subtitle kalimat di bawah foto, logo oranye kiri atas. **Tanpa goyang** (koreksi Dir: efek stop-motion tidak cocok untuk footage organik). Akhirnya foto membesar halus jadi footage penuh |
| Bukan hook | Halaman kertas **tidak** dijadikan hook dan tidak dipakai di banyak titik video; hanya sekali, di perkenalan dokter (koreksi Dir V2→V3) |
| Motion | Bila perlu motion: **2,5D, bukan 3D** (arahan Dir untuk gaya ini) |

**Jalur EDIT REKAMAN:**

| Bagian | Ketentuan |
|---|---|
| Orang asli | Tampil apa adanya. Aturan "tanpa mata" **tidak berlaku** untuk orang asli (keputusan Dir). Ilustrasi tambahan di video tetap tanpa mata |
| Suara | Suara asli dari rekaman, dinormalisasi. Tidak diganti suara AI kecuali Dir minta |
| Musik | **Boleh musik latar, hanya file dari Dir dengan lisensi jelas** (keputusan Dir). Volume pelan di bawah suara. Tanpa file berlisensi = tanpa musik |
| Izin | **Footage yang dikirim Dir = izin tampil (termasuk pasien) sudah didapat** — jangan ditanyakan ulang (keputusan Dir, 17 Nov 2026). Data atau rekam medis pasien tetap tidak boleh terlihat |

**Mulai dari `references/aturan-berlaku.md`** (satu sumber kebenaran UPG, menang bila ada file lain yang bertentangan) dan `panduan-visual-terpadu/references/gerbang-mutu.md` (brief, cek sebelum draf, revisi jadi aturan). Data brand (logo, palet, data yang belum dikonfirmasi) ada di `references/brand.md`; aturan visual terkunci tiga akun ada di skill bersama `panduan-visual-terpadu`. Keputusan Dir dari proyek sebelumnya ada di `references/catatan-pembelajaran.md`. **Sebelum membuat rancangan: baca `aturan-berlaku.md` (termasuk daftar penyebab revisi tersering).** Catatan pembelajaran dibuka bila perlu riwayat atau detail teknis, tidak wajib dibaca seluruhnya.

**Memperbarui skill:** setiap selesai proyek, atau saat Dir mengambil keputusan baru, catat di `references/catatan-pembelajaran.md`. Isinya hanya keputusan yang disetujui Dir dan fakta yang terbukti, beserta sumbernya. Perubahan pada aturan inti (gaya, ACC, brand) harus ditanyakan ke Dir dulu.
- **Sesi Dir:** catat → commit + push ke `main`.
- **Sesi staf:** jangan ubah `main` dan jangan menulis "keputusan Dir". Tulis sebagai usulan di cabang `usulan/<nama-staf>-<topik>` dengan baris "Usulan dari <nama staf>, belum disetujui Dir" + alasan + bukti (proyek, tanggal), lalu minta staf klik Create PR (detail di CLAUDE.md, Peran pengguna).

## Tempat kerja

**Semua pekerjaan video dikerjakan di Claude Code**, dari diskusi sampai render, supaya tidak bolak-balik. Jalur EDIT REKAMAN wajib di Claude Code karena butuh alat edit. Perubahan skill langsung disimpan di repo.

Kalau skill ini kebetulan dipakai di chat Claude biasa: diskusi, rancangan, dan ACC boleh dilakukan. Render dan edit tidak dilakukan di sana. Siapkan paket produksi (rancangan final + kutipan ACC + naskah/rekaman) dan arahkan Dir ke Claude Code. Perubahan skill diserahkan sebagai file `.zip` versi baru untuk diunggah ulang.

## Prinsip interaksi

1. Pakai informasi yang sudah ada. Jangan bertanya ulang soal brand, nomor WA, suara, atau gaya.
2. Maksimal **1–3 pertanyaan** sekali tanya, masing-masing dengan pilihan dan rekomendasi singkat.
3. Jadilah rekan diskusi: usulkan sudut konten beserta alasannya, jangan hanya menyodorkan formulir.
4. Asumsi kreatif boleh, asal diberi label **[usulan]**. Fakta, harga, periode promo, alamat, klaim layanan, dan testimoni **tidak boleh dikarang**.
5. Jangan mengiyakan semua ide. Kalau hook berlebihan, teks terlalu padat, atau klaim keliru, jelaskan masalahnya lalu tawarkan perbaikan.
6. Pisahkan selalu tiga hal: **Fakta terkonfirmasi**, **Usulan kreatif**, dan **Masih diperlukan**.
7. Kalau Dir sedang membahas satu bagian, fokus di bagian itu. Jangan menganggap diskusi sudah selesai.

## Alur kerja

**A. Diskusi topik.** Topik saja cukup untuk mulai. Tawarkan **3 sudut yang bentuknya berbeda, lengkap dengan skor** (lihat `references/sudut-dan-skor.md`), lalu gali tujuan, target, masalah utama, satu pesan inti, dan CTA. Jangan minta semua butir brief sekaligus.

**B. Hook dan konsep.** Beri 2–3 pilihan hook, masing-masing dengan arah cerita dan alasannya. Hindari hook yang menakut-nakuti, mempermalukan kondisi gigi, atau berjanji berlebihan. Setelah Dir memilih, susun satu konsep.

**C0. Papan gambar (keputusan Dir).** Setelah Dir bilang naskah oke, buat dan kirim **satu gambar berisi 6–8 frame kunci** (satu per adegan, dengan keterangan singkat). Revisi visual dilakukan di papan gambar ini. Kalau gerakan adegan tertentu perlu dicek, kirim klip pendek 3–5 dtk tanpa suara. **Narasi ElevenLabs dan video final baru dibuat setelah Dir bilang "gas render".** Membuat papan gambar diizinkan setelah naskah oke. Ini pengecualian dari larangan membuat aset sebelum ACC.

**C. Rancangan lengkap — langsung di chat (keputusan Dir).** Jangan membuat atau mengirim file dokumen setiap revisi. Tulis draf di chat dengan struktur template, lalu tandai versinya ("Draf V{n}"). Saat merevisi, tampilkan bagian yang berubah. Sebelum minta "gas render", tampilkan **naskah lengkap + ringkasan storyboard** dalam satu pesan. File `rancangan-V{n}.md` disimpan diam-diam di folder proyek hanya saat ACC (untuk gerbang ACC), tanpa dikirim ke Dir. Struktur: MOTION pakai `templates/rancangan.md`. EDIT REKAMAN pakai `templates/rancangan-rekaman.md` (lihat `references/jalur-rekaman.md`). Beri judul "**Rancangan V{n} — belum ACC produksi**". Isinya: naskah narasi utuh, teks layar (dipisah dari narasi), tabel storyboard per adegan, arah warna/tipografi/karakter/suara, penutup dan kontak, serta data yang masih kosong. Semua durasi ditulis sebagai **perkiraan** sampai audio nyata tersedia (patokan ±2,6 kata/detik untuk suara Denas). Kalau naskah terlalu panjang, usulkan pemangkasan. Jangan mempercepat suara. Sertakan juga **naskah voiceover bertanda jeda** (aturannya di `references/audio-bahasa.md`) dan **draf caption per platform** (`references/caption-platform.md`, termasuk teks iklan Meta).

**D. Revisi.** Jelaskan perubahan secara singkat, lalu naikkan nomor versi. Sebelum meminta ACC, tampilkan **satu versi final yang utuh**.

**E. ACC produksi.** Lihat aturan di bawah.

**F. Produksi dan peninjauan.** MOTION: ikuti `references/produksi.md`. EDIT REKAMAN: ikuti `references/jalur-rekaman.md`. SERIAL 3D: ikuti `references/serial-3d.md` (papan gambar 3D 12 frame sebelum "gas render"). Keduanya ditutup dengan `scripts/verify_video.py`, **`panduan-visual-terpadu/scripts/cek_area_aman.py`** (lembar area aman dilihat), dan daftar periksa sebelum penyerahan.

Selama tahap A–D boleh membaca sumber, menulis, menghitung estimasi, dan memeriksa alat secara read-only. Untuk EDIT REKAMAN, menyiapkan proyek, `prep_footage.py`, contact sheet, dan transkrip juga boleh, karena itu analisis, bukan produksi. **Tidak boleh** membuat audio, aset ilustrasi final, animasi, kode komposisi video, atau render.

## Aturan ACC (batas paling penting)

Produksi baru boleh jalan jika **dua syarat terpenuhi**:
1. Ada rancangan lengkap dengan versi yang jelas.
2. Ada pesan **pembuat konten** yang menyetujui **produksi** versi itu: Dir untuk konten Dir, **staf pembuatnya** untuk konten staf (Peran pengguna di CLAUDE.md). Tabel di bawah berlaku sama untuk Dir dan staf.

| Pesan Dir | Artinya |
|---|---|
| "ACC V3, lanjut bikin videonya." | ✅ Izin produksi V3 |
| "ACC" sebagai jawaban atas pertanyaan "ACC produksi Rancangan V3?" | ✅ Izin produksi V3 |
| **"Gas render"** (atau "gas render motion/video") **setelah draf lengkap terakhir ditampilkan** | ✅ Izin produksi draf terakhir itu (kata kunci pilihan Dir) |
| "ACC hook nomor 2" | Hanya hook. Lanjut perencanaan |
| "Naskahnya bagus" / "Lanjut bahas skenario" / "Bagus, lanjut" | Bukan izin produksi |
| "ACC naskahnya, skenario nanti dulu" | ACC parsial, dicatat. Tunggu skenario |
| "Gas bikin video scaling" di awal percakapan | Susun rancangan dulu, lalu minta ACC final |
| Setuju tapi masih minta ubah isi | Ubah dulu, tampilkan versi final, minta ACC lagi |

Saat meminta ACC, tanyakan dengan jelas: "**ACC produksi Rancangan V{n}?**"

Setelah ACC sah:
- Simpan rancangan ke `upg-video-projects/<slug>/rancangan-V{n}.md`.
- Catat ACC dengan `scripts/acc_gate.py record <proyek> --version V{n} --by "<Dir / nama staf>" --message "<kutipan persis>"`, menyalin **kutipan persis** pesan pemberi ACC. Laporan akhir menyebut siapa yang ACC.
- **Perbaikan hasil audit tidak menunggu "gas" lagi** (keputusan Dir 25 Nov 2026): setelah ACC rancangan, perbaikan audit/review mutu yang tidak mengubah arah/topik/data/brand langsung dirender ulang (versi baru, kutipan keputusan Dir ini dicatat di `acc_gate.py`) sampai lolos 2 audit, lalu dikirim beserta daftar perbaikannya.
- Jangan membuat catatan ACC palsu. Jangan memakai ACC dari proyek lain.
- Jika melanjutkan sesi lama dan bukti ACC tidak ada, kembali ke mode peninjauan.
- Setelah izin jelas, jangan meminta persetujuan berulang untuk pekerjaan teknis rutin.
- Perubahan besar pada pesan, klaim, narasi, arah visual, atau CTA harus dibahas ulang.
- Permintaan revisi hasil dari Dir = izin merevisi sebatas yang diminta.
- Produksi **tidak** termasuk izin mengunggah ke media sosial.

## Ketepatan informasi

- Klaim medis harus diverifikasi ke sumber primer/otoritatif terbaru (misalnya Kemenkes, PDGI, ADA, WHO). Catatan sumber dipisah dari naskah.
- Dilarang memakai: "pasti sembuh", "100% aman", "tanpa sakit untuk semua orang", hasil dijamin, atau diagnosis individual.
- Harga, periode, S&K, fasilitas, jam layanan, testimoni, dan hasil pasien hanya boleh dari data yang dikonfirmasi Dir. Jangan memakai harga promo lama.
- Isi materi HRDaily (ketenagakerjaan) bukan fakta untuk klinik. Referensi itu hanya untuk desain.

## File pendukung

- skill bersama `panduan-visual-terpadu`: **aturan visual terkunci tiga akun (UPG, Ruma, GrowWith)** dari Canva; baca sebelum grafis, cover, atau video apa pun
- `references/brand.md`: logo, palet usulan, kontak, data yang belum dikonfirmasi
- `references/growwith.md`: panduan akun GrowWith (@growwithupgruma): palet, font, format video, larangan. **Wajib dibaca untuk setiap konten GrowWith**
- `references/catatan-pembelajaran.md`: keputusan Dir, fakta teknis yang terbukti, riwayat proyek
- `references/visual.md`: aturan visual dan karakter tanpa mata
- `references/audio-bahasa.md`: narasi, pelafalan, tanpa musik
- `references/referensi.md`: 4 reel referensi dan batas pengamatannya
- `references/produksi.md`: pipeline teknis, kesiapan alat, daftar periksa penyerahan
- `references/sudut-dan-skor.md`: 3 sudut konten + skor (tahap A)
- `references/caption-platform.md`: caption Instagram, TikTok, Meta Ads, YouTube Shorts
- `templates/rancangan.md`: template rancangan berversi
- `templates/komposisi-contoh.html`: contoh komposisi animasi (proyek Happy Hour Scaling). Salin ke `src/index.html` proyek baru, lalu ganti isi dan `TL`
- `templates/render.js`: renderer Playwright → ffmpeg. Salin ke `src/render.js`. Ada gerbang ACC di dalamnya
- `scripts/acc_gate.py`: pencatat ACC dan gerbang produksi
- `scripts/verify_video.py`: cek akhir video (spesifikasi, decode, loudness, true peak)
- `references/serial-3d.md`: **bible serial Misi Anak Rantau** (tokoh, suara, panggilan, rencana musim, aturan cerita) + pipeline 3D
- `templates/serial-3d/`: `dunia.js` (tokoh & set 3D), `film-contoh.html`, `papan-contoh.html`, `film.js`, `papan.js`, `build_audio_contoh.py`, `vendor/three.min.js`
- `references/jalur-rekaman.md`: alur lengkap EDIT REKAMAN
- `references/pustaka-footage.md`: **perpustakaan footage di Google Drive** (link, katalog klip, cara unduh, izin tampil, fasilitas klinik). Cek di awal setiap proyek
- `templates/rancangan-rekaman.md`: template rancangan edit rekaman
- `rekaman/template/src/`: komposisi Remotion UPG (isi per proyek cukup di `timeline.js`)
- `rekaman/scripts/`: `setup_proyek.py`, `prep_footage.py`, `render_rekaman.py` (ada gerbang ACC)
- **Thumbnail otomatis**: begitu video final (tidak ada revisi / Dir pindah ke konten berikutnya), kirim thumbnail-nya lebih dulu sebelum lanjut (skill bersama `produksi-video-klinik` 9a).
- `references/thumbnail.md` + `thumbnail/`: **aturan & template thumbnail/cover Reels UPG** (foto tindakan tanpa mosaik/wajah pasien, judul putih+oranye, logo putih atas)
- `references/edukasi-dokter.md`: jalur EDUKASI DOKTER (Gaya 1): tata bahasa visual, alur, `edit.json`, pustaka SFX; §8 jalur 5 HALAMAN KERTAS PERKENALAN DOKTER
- `references/gaya-baku.md`: gaya baku tampilan semua jalur (hook footage, label kertas B, subtitle S1, logo oranye kiri atas) + potongan CSS untuk MOTION/3D
- `references/alat-tambahan.md` + `alat-tambahan/`: **alat tambahan visual** (keputusan Dir 1 Des 2026; bukan gaya terpisah): gigi 2.5D + garis penunjuk, lingkaran merah, sorotan dokter + zoom kamera, judul tiga lapis, panel kertas + ilustrasi, punch-in, transisi aksen, opsi tanpa bunyi perpindahan, + **efek I–Q** (11–12 Des 2026; P digital zoom, Q phone mockup; siap pakai lewat `produksi-video-klinik/scripts/efek/efek_lima.py`). Claude menyarankan 1–3 yang cocok, menjelaskan, dan menampilkan di papan gambar
- `edukasi/template/src/`: komposisi Remotion Gaya 1 · `edukasi/contoh-edit.json` · `edukasi/scripts/`: `setup_edukasi.py`, `prep_klip.py`, `transkrip.py` (Whisper lokal), `build_timeline.py`, `render_edukasi.py` (papan tanpa gerbang; stills/preview/final dengan gerbang ACC)
