# Gaya 4 — Editorial (keputusan Dir 1 Des 2026)

Gaya resmi ke-4 untuk konten organik UPG dari **rekaman asli dokter** (format A dokter bicara ke kamera, C footage tindakan + penjelasan, E interaksi). Lahir dari referensi yang Dir suka (Reels review laptop, Drive `1Axf6XFudqed9OrTGODfmFx2CU6OVToBD`), diuji di proyek `upg-video-projects/uji-gaya4-firdha-ngilu` (V1→V5, papan + video).
Rasa: **editorial, rapi, mahal, natural**. Efek bekerja *di sekitar* dokter, bukan menempel atau mengubah dokter.

> **Ikut gaya baku semua jalur UPG** (`references/gaya-baku.md`, keputusan Dir 1 Des 2026): hook footage, **subtitle S1**, **label kertas B**, **logo UPG oranye kiri atas sepanjang video**. Bila ada yang bertentangan dengan tabel di bawah, gaya baku yang menang; ciri khas Gaya 4 lainnya tetap.

## 1. Unsur (semua sudah dilihat & disetujui Dir)
| # | Unsur | Aturan |
|---|---|---|
| 1 | **Judul tiga lapis** | Baris kecil *Instrument Serif Italic* putih → kata kunci **Nunito 900 amber `#F8C000`** besar (huruf kapital) → baris kecil serif miring. Muncul per lapis (pegas, bukan linear). Hook 0–3 dtk, 1–2 kali lagi untuk kalimat inti. Letakkan di dinding kosong / dada, **tidak menutup wajah**. |
| 2 | **Subtitle S1 (gaya baku)** | **Wajib, ucapan dokter lengkap** (Dir: "harus ada subtitle apa yang dia bilang"). Kalimat utuh tampil diam (bukan per kata), putih tebal bergaris tepi gelap, 1–2 kata kunci oranye `#FA7209`, maks. 7 kata/tampilan, y ±1240. Teks = ucapan asli; salah tangkap Whisper dikoreksi; kalimat tidak jelas dibiarkan tanpa subtitle. Tanpa penanda pembicara. Judul Gaya 4 diletakkan di dinding atas (y ±320) supaya tidak bertumpuk dengan subtitle. |
| 2b | **Logo oranye kiri atas (gaya baku)** | `logo-upg-mendatar.png` 270 px di x 60 / y 160, sepanjang video (kecuali penutup). Judul/panel mulai di bawah y ±280. |
| 3 | **Perkenalan dokter = "sorotan" (versi C)** | Saat nama dokter pertama muncul: **kamera mendekat** (zoom seluruh gambar 1,0→1,15), ruangan meredup ±55% + desaturasi, dokter tetap terang + cahaya amber tipis di sekelilingnya, judul "bersama / **drg. Nama**" di dinding atas. ±3,5 dtk. Skrip: `gaya4/template/kenalan_sorotan.py C`. |
| 4 | **Ilustrasi 2.5D** | Gigi/objek **2.5D** (penampang datar + ketebalan samping krem + bayangan lantai; `gaya4/template/tooth25d.html`: `vital`, `mati`, `ngilu`, `lapisan`). Kecil (±270 px), warna disesuaikan cahaya ruangan, **garis putus-putus ke lokasi asli** (mis. mulut pasien). Muncul tepat pada kata yang diucapkan. Garis tidak boleh melintasi wajah. |
| 5 | **Panel penjelas = label kertas B** | Kertas putih tepi sobek di **dinding atas** (bukan layar penuh), label kecil oranye ("SATU", "KALAU TIDAK BERHASIL"), teks Courier Prime berstabilo oranye, + ilustrasi 2.5D; 1 langkah per tampilan + titik progres; dokter tetap terlihat. Teks = ucapan dokter. |
| 6 | **Lingkaran merah coretan** | Melingkari detail di close-up (gigi yang dirawat), tergambar ±0,45 dtk. Merah `#E0312B` hanya untuk aksen kecil (lingkaran, label). |
| 7 | **Label merah** | Bar merah kecil di bawah judul untuk penegasan kedua (mis. "jadi ngilu sekali"), muncul dengan sapuan. |
| 8 | **Punch-in (banyak sudut)** | Potongan panjang dipecah: lebar ↔ dekat (crop 864×1536 → 1080×1920 = 1,25×; maks. 1,3× untuk rekaman 1080p). Hard cut. |
| 9 | **Transisi aksen** | Maks. **1 per video**: sapuan partikel amber + kata reaksi serif dari ucapan asli (mis. "*nah,*"). |
| 10 | **Penutup** | Penutup standar UPG 2 dtk (logo + "Jangan tunggu sakit untuk ke dokter gigi." + CTA funnel). |

## 2. Audio (keputusan Dir)
- Suara asli dokter, **tanpa musik**.
- **Tanpa bunyi perpindahan** (Dir: bunyi tiap ganti klip "annoying, template, tidak natural"): hard cut, pudar suara 0,05 dtk di sambungan; teks/subtitle muncul tanpa bunyi.
- SFX maks. **1–2 aksen** per video (kilau di transisi aksen, pop lembut di logo penutup).
- Suara pelan dinaikkan per potongan (target ±−16 LUFS) lalu loudnorm dua tahap −14 LUFS, TP ≤ −1,5.

## 3. Ditolak Dir (jangan dipakai di Gaya 4)
- Kartu penjelas **layar penuh** yang menghilangkan dokter.
- Gigi **3D realistis** melayang besar (diganti 2.5D).
- **Kartu kertas pop-out** dokter (foto diam maupun video hidup) dan **sosok dokter yang dibesarkan/dinaikkan** — "terkesan memaksa".
- Bunyi swish/klik di setiap perpindahan.

## 4. Syarat footage
Footage drg. Firdha (face shield + masker) dinilai Dir **kurang cocok**. Untuk Gaya 4:
1. Wajah dokter terlihat saat bicara ke kamera (tanpa face shield; masker dilepas saat tidak menangani pasien).
2. Dua sudut: lebar (setengah badan + meja) dan dekat (wajah).
3. Ruang kosong di dinding atas kepala (untuk judul, panel, nama).
4. B-roll 5–10 dtk: tangan dokter, alat, model gigi, close-up tindakan (wajah pasien tidak perlu).
5. Mic clip-on, ruangan tenang; satu kalimat satu take.

## 5. Cara produksi (alur terbukti, lihat proyek uji)
Gerbang ACC tetap: rancangan + papan → ACC → render. Setiap perubahan visual = papan baru.
1. Klip → potong per kalimat, `koreksi_warna.py terapkan --brand upg`, wajah pasien `privasi/samarkan.py --gaya mosaik` (skill `produksi-video-klinik`).
2. Transkrip per kata: `edukasi/scripts/transkrip.py` (faster-whisper). Tulis subtitle per 1–4 kata dengan waktu dari transkrip (koreksi ejaan manual).
3. Trek dasar: sub-klip ffmpeg (lebar/punch-in) → concat. Trek audio: lihat §2.
4. Lapisan grafis: salin `gaya4/template/` + font `assets/` (`nunito-*`, `instrument-serif-latin-400-italic.woff2`, `logo-upg-mendatar.png`) ke `papan/` proyek; isi `tl.json` (contoh lengkap `gaya4/contoh-tl.json`: `logo`, `t3`, `sub` (kalimat S1, `*kata*` = oranye), `obj`, `lead`, `panel`, `circle`, `particles`, `word`, `end`); font tambahan `courier-prime-latin-700-normal.woff2`; `node render_ov.js <folder-png> [t1,t2,…]` (tanpa daftar waktu = semua frame 30 fps; dengan daftar = probe/papan).
5. Perkenalan dokter (versi C): frame ±4 dtk → `rembg` model `u2net_human_seg` per frame (haluskan 3 frame, buang potongan di atas kepala) → `alt_text.html` (ubah nama dokter) + `shot_alt.js` → `kenalan_sorotan.py C <folder-kerja>`; tempel hasilnya ke trek dasar di rentang itu.
6. Gabung: `overlay` PNG di atas trek dasar + audio → `verify_video.py` + `qc.sh` + lembar frame tiap 0,5 dtk. Laporkan jujur: Claude tidak bisa mendengar; Dir/staf cek audio.
Paket Python: `faster-whisper`, `opencv-python-headless==4.10.*`, `rembg[cpu]`, `scipy`; Playwright + Chromium sudah tersedia.
