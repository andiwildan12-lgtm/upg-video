# Alat tambahan visual UPG (keputusan Dir 1 Des 2026)

**Bukan gaya video terpisah.** Ini kumpulan unsur visual yang sudah diuji dan disukai Dir (uji coba `upg-video-projects/uji-gaya4-firdha-ngilu`, dulu disebut "Gaya 4 Editorial", kini **arsip latihan**). Alat ini boleh **ditambahkan ke gaya/jalur mana pun** (Gaya 1, Gaya 3, jalur 5 halaman kertas, edit rekaman) untuk konten UPG dari rekaman asli. Dir: *"nanti kalau staf marketing mau pakai, kau sarankan gayanya, kau jelaskan, terus kau berikan papan gambarnya."*

Gaya baku semua jalur (`references/gaya-baku.md`: hook footage, subtitle S1, label kertas B, logo oranye kiri atas) **selalu menang**; alat tambahan hanya menambah.

## Cara Claude memakai (untuk Dir dan staf)
1. Saat membuat rancangan konten dari footage, **pilih 1–3 alat yang paling cocok** dengan isi (jangan semua sekaligus) dan **jelaskan singkat** di rancangan: alat apa, di detik berapa, kenapa membantu penonton paham.
2. Tampilkan alat itu di **papan gambar** (frame probe berlabel), supaya pengguna melihat sebelum memutuskan.
3. Pengguna memilih lewat ACC biasa (staf: ACC oleh staf pembuatnya). Alat yang tidak dipilih dihapus dari rancangan; jangan dipaksakan.
4. Bila footage tidak memenuhi syarat alat (lihat kolom "Syarat"), jangan ditawarkan.

## Daftar alat
| Alat | Cocok untuk | Syarat footage | Cara |
|---|---|---|---|
| **A. Ilustrasi gigi 2.5D + garis penunjuk** | Menjelaskan yang tak terlihat: saraf hidup/mati, lubang dekat saraf, lapisan, karang gigi | Ada shot tindakan/pasien yang bisa ditunjuk | Penampang 2.5D datar (`alat-tambahan/template/tooth25d.html`: `vital`, `mati`, `ngilu`, `lapisan`), kecil ±270 px, warna disesuaikan cahaya ruangan, **garis putus-putus ke lokasi asli** (mulut pasien). Muncul tepat pada kata yang diucapkan. Garis tidak melintasi wajah. **Bukan 3D realistis.** |
| **B. Lingkaran merah coretan** | Menunjuk detail di close-up (gigi yang dirawat, karang, tambalan) | Close-up tindakan yang cukup terang | Garis merah `#E0312B` tergambar ±0,45 dtk mengelilingi detail; 1–2 kali per video |
| **C. Sorotan dokter + zoom kamera** | Perkenalan dokter (alternatif halaman kertas jalur 5) | **Wajah dokter terlihat** (tanpa face shield), dokter terpisah jelas dari latar | Kamera mendekat (zoom seluruh gambar 1,0→1,15, bukan memperbesar sosok), ruangan meredup ±55%, dokter tetap terang + cahaya amber tipis, judul "bersama / **drg. Nama**" di dinding atas. ±3,5 dtk. `alat-tambahan/template/kenalan_sorotan.py C` |
| **D. Judul tiga lapis** | Hook atau 1 kalimat inti | Ada ruang kosong (dinding) di atas kepala | Serif miring kecil (*Instrument Serif*) → kata kunci **Poppins 900 amber `#F8C000`** besar → serif miring kecil; muncul per lapis. Di dinding atas (y ±320), tidak menutup wajah/subtitle/logo. Opsional label merah kecil di bawahnya |
| **E. Panel penjelas kertas + ilustrasi** | 2–3 langkah penjelasan dokter | Ada dinding kosong di atas kepala | Label kertas B (kertas sobek, label kecil oranye, teks Courier berstabilo) + ilustrasi 2.5D, **1 langkah per tampilan**, dokter tetap terlihat. **Tidak boleh layar penuh.** |
| **F. Punch-in (rasa banyak kamera)** | Potongan bicara yang panjang (>5 dtk) | Rekaman ≥1080p | Pecah jadi lebar ↔ dekat (crop 1,25×, maks. 1,3×), hard cut |
| **G. Transisi aksen** | 1 momen pindah ke close-up penting | — | Sapuan partikel amber + kata reaksi serif dari ucapan asli ("*nah,*"); **maks. 1 per video** |
| **H. Tanpa bunyi perpindahan sama sekali** | Video yang ingin terasa sangat natural/kalem | — | Hard cut tanpa swish/klik, pudar suara 0,05 dtk; SFX maks. 1–2 aksen (`"sfx_potongan": false`). Bawaan semua video UPG sudah **jarang** (jarak min. ±8 dtk, keputusan Dir 2 Des 2026); alat ini untuk yang mau lebih sepi lagi |

## Efek tambahan I–Q (I–O disetujui Dir 11 Des 2026: "semua efek", Claude menyarankan per konten)
Sumber ide: reel charliecumming_ "17 video effects Claude can create" (instagram.com/reels/DgzRM1ypyUf). Contoh jadi: proyek veneer drg. Meuthia, `contoh-efek/efek.py` (salinan di `alat-tambahan/efek_contoh.py`). Setiap efek ±8 dtk di contoh; di konten nyata cukup 2–4 dtk. **Pakai 1–3 efek per video**, sarankan ke Dir/staf di tahap rancangan beserta alasannya, tampilkan di papan gambar.

| Efek | Sarankan untuk | Syarat footage | Cara singkat |
|---|---|---|---|
| **I. Glass type** | Hook atau kalimat inti | Ada dinding/latar tenang di sepertiga atas | Panel kaca buram (crop area → `boxblur`, warna gelap transparan 12–28%, garis putih 3 px, sudut 36 px), di dalamnya serif miring kecil + judul Poppins 900 dengan 1 kata oranye. Teks kecil wajib bayangan gelap supaya terbaca |
| **J. Pull-back reveal** | Pembuka close-up (gigi, alat) yang awalnya membingungkan lalu jelas | Close-up ≥1080p | Mulai 2,6× di detail, mundur ke 1× dalam ±3 dtk (`scale eval=frame`, kurva pangkat 3) |
| **K. Zoom-through cut** | Pindah dari dokter bicara ke close-up tindakan | 2 klip: wajah/dada dokter + close-up | Klip A membesar cepat (0,7 dtk terakhir, sampai 3,2×), klip B mulai 3,2× lalu kembali 1× dalam 0,7 dtk; `tmix=frames=3` + 1 whoosh pelan. Maks. 1 per video |
| **L. Paper cut** | Satu langkah penting / hasil | Close-up yang giginya jelas (hindari bagian sarung tangan hitam) | Latar kertas krem #FFF7EF, footage dalam bingkai kertas sobek putih + selotip, masuk dari bawah 0,6 dtk, judul Poppins berstabilo + tulisan tangan Caveat oranye. Sejalan dengan label kertas B |
| **M. Doodle boil** | Menunjuk gigi/area yang dirawat | Close-up terang | Lingkaran coretan oranye #FA7209 tebal 12 px, 3 variasi bergantian tiap 3 frame (efek bergetar), panah + tulisan tangan Caveat. Pengganti/varian alat B |
| **N. Checklist** | Proses bertahap (3–6 langkah) | Footage tindakan apa saja (dibuat buram) | Kartu kertas Courier, langkah dicentang satu per satu (±1 dtk per langkah), footage di belakang `boxblur` + sedikit gelap |
| **O. Cover story** | Perkenalan dokter / judul seri | Dokter duduk menghadap kamera, ada dinding di atas kepala | Masthead Alfa Slab oranye (maks. 168 px, tetap di area aman), baris sampul gelap #2A2A2A di dinding krem, nama dokter putih bergaris tepi gelap. **Jangan menulis cabang/jabatan yang belum dikonfirmasi** |
| **P. Digital zoom** | Kata kunci di kalimat bicara (pertanyaan hook, angka, nama tindakan) | Orang bicara ke kamera, rekaman ≥1080p (4K lebih tajam) | Seluruh gambar mendekat 1,22× (maks. 1,3×) dalam 0,2 dtk tepat saat kata kunci diucapkan, kembali dalam 0,35 dtk; kata kunci muncul membesar di subtitle (oranye). **Tanpa bunyi.** Maks. 1–2 denyut per video, bukan di setiap potongan (pelajaran 3.30: zoom berulang di adegan sama terasa berkedip) |
| **Q. Phone mockup** | Mengajak "intip" ruangan/tindakan, atau menampilkan konten yang memang terlihat di layar HP | Footage apa saja (latar dibuat buram) | Footage tampil di bingkai HP gelap di tengah, latar footage yang sama dibuat buram, HP masuk dengan pantulan kecil; teks bawah. **Tanpa nomor WA, harga, atau ikon like/komentar palsu di layar HP** |

Ruma: efek yang sama boleh, tetapi warna dan font mengikuti Ruma (turquoise/Deep Teal, Neue Montreal/Montserrat, tanpa kertas sobek oranye); utamakan I, J, N yang kalem.

**Siap pakai (12 Des 2026, permintaan Dir setelah melihat video contoh 5 efek):** efek **P, N, Q, O, J** bisa langsung dibuat dengan `produksi-video-klinik/scripts/efek/efek_lima.py` (`zoom`, `checklist`, `ponsel`, `sampul`, `mundur`; `--brand upg`), cara pakai di `produksi-video-klinik` SKILL.md §12i. Tambah `--pratinjau 0.5,2` untuk PNG papan gambar. Efek lain (I, K, L, M) masih dibuat manual mengikuti resep di tabel.
 Efek tidak dipakai: green screen, chart grow (butuh data asli), orbit, frame break (butuh pemisahan objek).

## Ditolak Dir (jangan ditawarkan)
- Kartu penjelas **layar penuh** yang menghilangkan dokter.
- Gigi **3D realistis** melayang besar.
- Kartu kertas **pop-out** dokter (foto diam maupun video hidup) dan **sosok dokter dibesarkan/dinaikkan** ("terkesan memaksa").
- Subtitle per kata/karaoke (gaya baku: subtitle S1 kalimat utuh).

## Catatan footage
Footage dengan **face shield + masker** (contoh drg. Firdha) membuat alat C dan D kurang terasa. Saat syuting: wajah dokter terlihat, 2 sudut (lebar + dekat), dinding kosong di atas kepala, B-roll 5–10 dtk, mic clip-on.

## Teknis (terbukti di proyek uji)
- Lapisan grafis: salin `alat-tambahan/template/` + font `assets/` (`poppins-*`, `instrument-serif-latin-400-italic.woff2`, `courier-prime-latin-700-normal.woff2`, `logo-upg-mendatar.png`) ke `papan/` proyek; isi `tl.json` (contoh `alat-tambahan/contoh-tl.json`: `logo`, `t3`, `sub` kalimat S1 dengan `*kata*` = oranye, `obj`, `lead`, `panel`, `circle`, `particles`, `word`, `end`); `node render_ov.js <folder-png> [t1,t2,…]` (dengan daftar waktu = papan/probe; tanpa = semua frame 30 fps), lalu `overlay` di atas trek dasar ffmpeg.
- Alat C: frame ±4 dtk → `rembg` model `u2net_human_seg` per frame (haluskan 3 frame, buang potongan di atas kepala) → `alt_text.html` (ubah nama) + `shot_alt.js` → `kenalan_sorotan.py C <folder-kerja>`.
- Alat F/H: sub-klip ffmpeg (crop) → concat; audio per potongan dinaikkan ke ±−16 LUFS, `afade` 0,05 dtk di sambungan, loudnorm dua tahap −14 LUFS.
- Paket: `faster-whisper`, `opencv-python-headless==4.10.*`, `rembg[cpu]`, `scipy`; Playwright + Chromium tersedia. Claude tidak bisa mendengar: pengguna cek audio.
