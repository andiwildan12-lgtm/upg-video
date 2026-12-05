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
| **D. Judul tiga lapis** | Hook atau 1 kalimat inti | Ada ruang kosong (dinding) di atas kepala | Serif miring kecil (*Instrument Serif*) → kata kunci **Nunito 900 amber `#F8C000`** besar → serif miring kecil; muncul per lapis. Di dinding atas (y ±320), tidak menutup wajah/subtitle/logo. Opsional label merah kecil di bawahnya |
| **E. Panel penjelas kertas + ilustrasi** | 2–3 langkah penjelasan dokter | Ada dinding kosong di atas kepala | Label kertas B (kertas sobek, label kecil oranye, teks Courier berstabilo) + ilustrasi 2.5D, **1 langkah per tampilan**, dokter tetap terlihat. **Tidak boleh layar penuh.** |
| **F. Punch-in (rasa banyak kamera)** | Potongan bicara yang panjang (>5 dtk) | Rekaman ≥1080p | Pecah jadi lebar ↔ dekat (crop 1,25×, maks. 1,3×), hard cut |
| **G. Transisi aksen** | 1 momen pindah ke close-up penting | — | Sapuan partikel amber + kata reaksi serif dari ucapan asli ("*nah,*"); **maks. 1 per video** |
| **H. Tanpa bunyi perpindahan sama sekali** | Video yang ingin terasa sangat natural/kalem | — | Hard cut tanpa swish/klik, pudar suara 0,05 dtk; SFX maks. 1–2 aksen (`"sfx_potongan": false`). Bawaan semua video UPG sudah **jarang** (jarak min. ±8 dtk, keputusan Dir 2 Des 2026); alat ini untuk yang mau lebih sepi lagi |

## Ditolak Dir (jangan ditawarkan)
- Kartu penjelas **layar penuh** yang menghilangkan dokter.
- Gigi **3D realistis** melayang besar.
- Kartu kertas **pop-out** dokter (foto diam maupun video hidup) dan **sosok dokter dibesarkan/dinaikkan** ("terkesan memaksa").
- Subtitle per kata/karaoke (gaya baku: subtitle S1 kalimat utuh).

## Catatan footage
Footage dengan **face shield + masker** (contoh drg. Firdha) membuat alat C dan D kurang terasa. Saat syuting: wajah dokter terlihat, 2 sudut (lebar + dekat), dinding kosong di atas kepala, B-roll 5–10 dtk, mic clip-on.

## Teknis (terbukti di proyek uji)
- Lapisan grafis: salin `alat-tambahan/template/` + font `assets/` (`nunito-*`, `instrument-serif-latin-400-italic.woff2`, `courier-prime-latin-700-normal.woff2`, `logo-upg-mendatar.png`) ke `papan/` proyek; isi `tl.json` (contoh `alat-tambahan/contoh-tl.json`: `logo`, `t3`, `sub` kalimat S1 dengan `*kata*` = oranye, `obj`, `lead`, `panel`, `circle`, `particles`, `word`, `end`); `node render_ov.js <folder-png> [t1,t2,…]` (dengan daftar waktu = papan/probe; tanpa = semua frame 30 fps), lalu `overlay` di atas trek dasar ffmpeg.
- Alat C: frame ±4 dtk → `rembg` model `u2net_human_seg` per frame (haluskan 3 frame, buang potongan di atas kepala) → `alt_text.html` (ubah nama) + `shot_alt.js` → `kenalan_sorotan.py C <folder-kerja>`.
- Alat F/H: sub-klip ffmpeg (crop) → concat; audio per potongan dinaikkan ke ±−16 LUFS, `afade` 0,05 dtk di sambungan, loudnorm dua tahap −14 LUFS.
- Paket: `faster-whisper`, `opencv-python-headless==4.10.*`, `rembg[cpu]`, `scipy`; Playwright + Chromium tersedia. Claude tidak bisa mendengar: pengguna cek audio.
