# Gaya baku tampilan video UPG (versi 1 Jan 2027)

Berlaku untuk semua jalur video UPG. Asalnya video TikTok dan Instagram UPG 2 sampai 10 Januari 2027 yang disetujui Dir 31 Des 2026, dijadikan acuan repo atas persetujuan Dir 1 Jan 2027. Hanya untuk UPG; Ruma punya gaya sendiri.
Gaya lama (kertas sobek, selotip, mesin ketik, subtitle bergaris tepi, penutup oranye) tidak dipakai untuk video baru. Video lama tidak perlu dirender ulang.

## Unsur
| Unsur | Ketentuan | Di template |
|---|---|---|
| **1. Judul hook** | Kalimat dokter yang paling kuat, terdengar sejak **detik 0**, sekaligus jadi judul. 2 baris di dada (y ±1010), Poppins 800 80 px, baris terakhir di kotak oranye tua **#C65A00** teks putih, miring −1,6°. Hilang saat kalimat selesai. Jangan menutupi wajah | edukasi `titles` `kind:"hook"` (baris dipisah `\n`); rekaman `LABELS` `pos:"center"` |
| **2. Subtitle** | Potongan pendek sesuai ucapan, maks. ±5 kata. Poppins 600 50 px putih, kotak rgba(31,31,31,.77), sudut 12 px, kata kunci #FF9A4D. Ujung bawah y 1520. Ucapan pasien diawali "Pasien:" | bawaan; kata kunci lewat `"hl"` |
| **3. Label tahap** | Kotak krem #FFF8EE kecil di bawah logo (x 64, y 282), Poppins 700 40 px, **lurus**. Contoh: "Diperiksa dulu", "Langkah berikutnya" | `kind:"pill"`; rekaman `pos:"top"` |
| **4. Label nama** | Sekali saja, ±3 detik: kotak gelap x 64, y 1130, "drg. Nama" + "UPG Dental Care Hertasning" | `nametag` (`name`, `sub`) |
| **5. Logo** | `logo-upg-mendatar-putih.png`, lebar 290, x 64, y 170, sepanjang video | `"logo": true` |
| **6. Kartu ilustrasi** | Pilihan, hanya bila menjelaskan hal yang tidak terlihat. Kartu krem sudut 24 px di kiri atas | tempel lewat alat tambahan |
| **7. Penutup** | 4 dtk: gambar terakhir diburamkan dan digelapkan, logo tegak oranye, garis, pertanyaan untuk penonton, tombol putih "Tulis di komentar" | `end`: `line1`, `line2` (bergaris bawah), `cta` |

## Gambar dan suara
- Perpindahan adegan halus ±0,24 dtk. **Tanpa bunyi perpindahan, pop, ding, dan musik** di video organik.
- Wajah dokter memakai lebar rekaman asli, tanpa zoom dekat.
- **Warna rekaman tetap asli**: tanpa koreksi warna, filter, saturasi, atau pertajam. Rekaman iPhone HDR harus jadi warna standar sebelum ditempel teks dan logo, dengan alat Apple, bukan FFmpeg biasa (hasilnya pucat): di Mac `avconvert --preset Preset1920x1080 --source A.MOV --output A-sdr.mov` (pakai `Preset3840x2160` bila akan di-zoom). Di sesi cloud yang tidak punya `avconvert`, minta rekaman versi standar: iPhone, Pengaturan, Kamera, Rekam Video, matikan Video HDR.
- Urutan isi: pembuka, diperiksa, dijelaskan, dikerjakan, pesan di meja. Jangan ada adegan diam atau berulang sebelum penutup.
- Kertas di meja, layar, alat dan foto rontgen, serta wajah pasien yang jelas terlihat tetap disamarkan sesuai `aturan-berlaku.md` §4.

## Sampul
Boleh memakai gambar detik pertama video yang sudah berjudul, atau template `thumbnail/`.

## CSS untuk jalur HTML (MOTION, 3D, papan gambar)
```html
<style>
@font-face{font-family:P;font-weight:600;src:url(poppins-latin-600-normal.woff2)}
@font-face{font-family:P;font-weight:700;src:url(poppins-latin-700-normal.woff2)}
@font-face{font-family:P;font-weight:800;src:url(poppins-latin-800-normal.woff2)}
.lg{position:absolute;left:64px;top:170px;width:290px;filter:drop-shadow(0 2px 8px #0008)}
.th{position:absolute;left:64px;top:282px;background:#FFF8EE;color:#2A2A2A;font:700 40px P;padding:10px 24px;border-radius:12px}
.j{position:absolute;left:0;right:0;top:1010px;text-align:center;font:800 80px/1.25 P;color:#fff}
.j b{text-shadow:0 0 14px #000c,0 4px 10px #000c}
.j span{display:inline-block;background:#C65A00;padding:4px 30px 8px;transform:rotate(-1.6deg)}
.nm{position:absolute;left:64px;top:1130px;background:#2b2b2bcc;color:#fff;font:600 32px/1.35 P;padding:14px 22px}.nm b{display:block;font:700 46px/1.25 P}
.sb{position:absolute;left:120px;right:120px;bottom:400px;text-align:center}
.sb span{display:inline-block;background:#1f1f1fc4;color:#fff;font:600 50px/1.35 P;padding:12px 26px;border-radius:12px}.sb i{font-style:normal;color:#FF9A4D}
</style>
<img class="lg" src="logo-upg-mendatar-putih.png"><div class="th">Diperiksa dulu</div>
<div class="j"><b>Gigi palsu depan,</b><br><span>kenapa dicoba dulu?</span></div>
<div class="sb"><span>jadi masih <i>bisa diubah</i></span></div>
```

## Gaya 3 (retro, POV staf)
Tetap ada sebagai pilihan: judul slab diketik dan coretan tangan. Subtitle, logo, dan penutupnya ikut gaya baku ini.
