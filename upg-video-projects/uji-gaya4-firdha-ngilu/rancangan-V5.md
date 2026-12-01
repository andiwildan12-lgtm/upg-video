# Rancangan V5 — Uji "Gaya 4 — Editorial" (revisi Dir 1 Des 2026, belum ACC)

**Asal:** referensi Dir 1 Des 2026 (rekaman layar Reels review laptop, Drive `1Axf6XFudqed9OrTGODfmFx2CU6OVToBD`). Dir: "usahakan ada gaya referensi 1–9, coba dipakai semua".
**Footage uji:** proyek `firdha-ngilu-sekali` (drg. Firdha, 26 Nov 2026; klip IMG_1389, IMG_1401, IMG_9882, VID_20261126_140712, VID_20261126_150412). Proyek asli **tidak disentuh**; ini pembanding A/B gaya saja.
**Papan:** `out/papan-gaya4-V1.jpg` (10 panel, still 1080×1920). Belum ada render video.

## Unsur 1–9 → wujud UPG
| # | Unsur referensi | Di papan |
|---|---|---|
| 1 | Judul tiga lapis (serif miring kecil / sans tebal besar kuning / serif miring) | Panel 1, 4, 9 — Nunito 900 amber #F8C000 + Instrument Serif Italic [usulan, OFL] |
| 2 | Pill kecil gelap 1–3 kata | Panel 2, 3, 5, 8 |
| 3 | Objek 3D melayang saat disebut | Panel 3 — penampang geraham (molar.js): vital vs nekrosis |
| 4 | Lingkaran merah coretan tangan | Panel 5 |
| 5 | Label merah di bawah judul | Panel 4 |
| 6 | Kartu penjelas latar abu + ikon 3D | Panel 6 (3 langkah, sesuai ucapan dokter) |
| 7 | Banyak sudut + punch-in | Panel 8 (lebar) → 9 (dekat 1,25×) |
| 8 | Transisi partikel/kilat + kata reaksi serif | Panel 7 ("nah," dari ucapan asli) |
| 9 | Ending kembali ke hook (loop) | Panel 10: penutup standar 2 dtk lalu potong ke hook |

## Keputusan yang perlu Dir
- Penutup organik 3 dtk → 2 dtk agar loop (unsur 9) jalan?
- Font serif miring Instrument Serif (OFL) jadi font kedua UPG khusus Gaya 4?
- Label merah #E0312B: warna di luar palet UPG (dipakai hanya untuk penegasan kecil).
Privasi: wajah pasien di panel 3–4 dimosaik; close-up hanya mulut/hidung (sama dengan versi asli).

## Keputusan Dir (1 Des 2026, "gaskan instal dan acc papan")
Papan V1 di-ACC. Tiga keputusan terbuka dianggap **setuju** (asumsi, belum dikonfirmasi eksplisit): penutup 2 dtk → loop ke hook; font kedua Instrument Serif Italic (OFL) khusus Gaya 4; merah #E0312B hanya untuk label/lingkaran kecil.
Audio: suara asli dokter + SFX perpindahan, **tanpa musik** (aturan organik UPG).

## Revisi V2 (masukan Dir 1 Des 2026)
Dir: "tetap harus ada subtitle apa yang dia bilang dokter ... ilustrasi gigi kurang masuk dengan video."
| Sebelum (V1) | Sesudah (V2) | Alasan |
|---|---|---|
| Pill kata kunci saja | **Subtitle penuh** ucapan dokter (pill gelap, kata kunci amber), 3,6–43,5 dtk | Permintaan Dir |
| Gigi 3D besar melayang di dinding kiri-kanan | Gigi lebih kecil di kanan atas, warna disesuaikan cahaya ruangan, **garis putus-putus ke mulut pasien** | Ilustrasi menyatu dengan tindakan |
| Kartu penjelas menutup layar 7,5 dtk (dokter hilang) | **Panel krem di dinding atas**, 1 langkah per tampilan (titik progres), dokter tetap bicara di bawahnya | Video tidak terputus |
| Judul akhir di dada | Judul akhir di atas kepala | Subtitle & wajah tidak tertutup |
Tidak diubah: potongan, durasi 45,5 dtk, hook, judul MASIH VITAL + label, lingkaran, transisi, penutup, audio.
Teks subtitle = ucapan asli; salah tangkap Whisper dikoreksi (fetal→vital, niluh→ngilu, misal uran→saluran akar, anekrosis→nekrosis). Kalimat tidak jelas 37,3–38,0 dtk tidak diberi subtitle.
Papan: `out/papan-gaya4-V2.jpg`.

## Revisi V3 (Dir: "gigi 2.5D coba")
| Sebelum (V2) | Sesudah (V3) | Alasan |
|---|---|---|
| Gigi 3D (three.js, kilap realistis) | **Gigi 2.5D**: penampang datar (email/dentin/saraf), ketebalan samping krem, bayangan lantai, garis tepi tipis (`papan/tooth25d.html`) | Permintaan Dir |
Tidak diubah: semua bagian lain V2 (subtitle, garis ke mulut, panel, posisi). Papan: `out/papan-gaya4-V3.jpg`.

## Revisi V4 (Dir: kartu kertas nama dokter + dokter keluar dari papan kertas + judul video)
| Sebelum (V3b) | Sesudah (V4) | Alasan |
|---|---|---|
| Name tag kecil "drg. Firdha" 3,3–7,0 dtk | **Kartu kertas pop-out** 3,05–5,95 dtk: latar digelapkan, kartu foto krem + selotip, kepala dokter keluar dari bingkai foto dan membesar (3,5 dtk), nama "drg. Firdha" di pita amber, judul tulisan tangan "Gigi ngilu sekali, tanda apa?" | Permintaan Dir |
Sosok dokter dipotong dari frame footage (rembg u2net_human_seg). Subtitle tetap jalan di bawah kartu. Audio = V3b (tanpa bunyi perpindahan). Bagian lain tidak diubah.
Papan: `out/papan-gaya4-V4-kartu-dokter.jpg`.

## Revisi V5 (Dir: kertas "tetap bergerak ... natural, tadi kayak foto saja")
| Sebelum (V4) | Sesudah (V5) | Alasan |
|---|---|---|
| Foto di kartu & sosok pop-out = 1 frame diam, sosok dibesarkan 12% | **Footage hidup**: isi bingkai dan sosok dokter yang keluar bergerak mengikuti video (90 frame, cutout rembg per frame + penghalusan tepi antar-frame); sosok **tidak dibesarkan** (pas 1:1 dengan video, kepala cukup menembus batas bingkai) — Dir: "terkesan memaksa karena agak naik" | Permintaan Dir |
Pratinjau gerak: `out/pratinjau-V5-kartu-hidup.mp4` (2,5–6,5 dtk). Bagian lain = V4.

## Naskah narasi
Tanpa narasi AI, tanpa musik. Ucapan asli drg. Firdha (subtitle, urut tayang):

Gimana, ada keluhan sejauh ini dengan giginya yang sudah dirawat? dengan gigi sebelahnya ada yang masih aktif sarafnya, ada yang sudah nekrosis atau mati. Jadi kalau sakitnya ada kita rasa tapi sedikit-sedikit. Nah, kalau ini hampir secara keseluruhan masih vital kita punya saraf. Jadi ngilu sekali. Nah, kalau ngilu sekali itu tandanya dia mendekati saluran akar. Cuman itu tetap saya bersihkan dan tetap saya kasih lapisan supaya dia regenerasi kita punya sel. Tapi kalau ternyata regenerasinya tidak berhasil, entah dia sakit atau ngilu sekali kita rasa. Dan itu berarti gigi ini harus dirawat saluran akar.

## Storyboard
Lihat papan `out/papan-gaya4-V3.jpg` (15 panel) dan `papan/tl-V3.json` (waktu tiap elemen).
