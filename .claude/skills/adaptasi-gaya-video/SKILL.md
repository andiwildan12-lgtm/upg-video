---
name: adaptasi-gaya-video
description: Mengadaptasi gaya editing dari video referensi (screen record, link Reels/TikTok) ke footage UPG Dental Care atau Ruma Dental tanpa mengubah rasa brand. Gaya (teks, framing, transisi, grafis, ritme) boleh ikut referensi; warna footage, urutan volume, dan aturan brand (logo, tipografi, palet, subtitle, penutup) dikunci. Pakai setiap kali Dir mengirim video referensi lalu minta "bikin seperti ini", "tiru gayanya", "styling seperti video ini", "bedah video ini lalu terapkan", atau mengetik "adaptasi gaya", walaupun tidak menyebut nama skill ini. Dipakai bersama skill brand (upg-video / ruma-dental-video).
---

# Adaptasi Gaya Video (UPG · Ruma)

Lahir dari proyek testimoni bleaching Tika (14-15 Des 2026, 15 versi). Dir menyetujui hasil V15 sebagai "hampir sesuai yang saya mau". Skill ini menyimpan pelajarannya supaya video berikutnya langsung benar.

**Prinsip:** referensi hanya memberi **teknik**. Rasa brand tetap milik UPG atau Ruma. Kalau referensi bertentangan dengan brand, brand yang menang, lalu cari alternatif yang menjaga daya tarik referensi.

## 1. Yang DIKUNCI (tidak berubah karena referensi apa pun)

### A. Warna footage = seperti aslinya
- Kecerahan, saturasi, dan warna kulit tetap seperti footage asli. **Jangan** menurunkan hitam, menaikkan kontras, atau menaikkan saturasi agar mirip referensi. Dir menolak ini di testimoni Tika: wajah jadi gelap ("tidak asli kayak di footage").
- Yang boleh: menyamakan klip yang jelas berbeda (mis. klip pucat ke klip lain), dan hanya bila hasilnya tetap mirip footage asli.
- Cek angka sebelum kirim: luma p50 dan saturasi rata-rata frame jadi dibanding frame asli pada detik yang sama, selisih maks. ±5%.
- Efek hitam-putih (bila dipakai): **hanya latar**. Orang tetap berwarna lewat masker orang (mediapipe selfie_multiclass), grafis tetap berwarna.

### B. Urutan volume (aturan Dir 15 Des 2026)
Dari paling pelan: **musik latar < suara transisi/efek < suara orang yang bicara**.

| Lapis | Patokan (RMS, dari V15 yang diterima Dir) |
|---|---|
| Suara orang | ±-16 dBFS saat bicara; total video -14 LUFS |
| Efek & transisi (whoosh, riser, detak, ketik) | -23 sampai -30 dBFS di sekitar kejadiannya (±8-14 dB di bawah suara) |
| Musik latar | ±27 dB di bawah suara saat orang bicara, ±22 dB saat jeda (ducking), hanya agar tidak hening |

- Efek yang bunyinya jarang-jarang (ketikan, klik) diatur dari **RMS**, bukan puncak. Kalau diatur dari puncak, bunyinya bisa lebih pelan dari musik.
- Sebelum kirim, buat tabel ukuran per kejadian (efek vs musik vs suara) dan pastikan urutannya benar.
- Dir mengartikan "dB" terbalik (angka besar dikira keras). Bicarakan dengan "lebih pelan / lebih keras", angka hanya pelengkap.
- Musik di video organik: aturan brand bilang **tanpa musik**. Pakai musik hanya bila Dir memintanya untuk video itu, dan catat sebagai pengecualian.

### C. Aturan brand
Baca dulu sumber brand yang berlaku. Jangan mengandalkan ingatan:
- UPG: `upg-video/references/aturan-berlaku.md` + `gaya-baku.md`
- Ruma: `ruma-dental-video/references/aturan-berlaku.md`
- Keduanya: `panduan-visual-terpadu`

Ringkasan yang paling sering terlanggar saat meniru referensi:

| | UPG | Ruma |
|---|---|---|
| Logo | oranye 270 px, x 60 · y 160, sepanjang video | 72 px, x 72 · y 262, tanpa kapsul putih |
| Huruf | Poppins 900/800 | Montserrat (Neue Montreal bila ada) |
| Palet | #FA7209, #CF6515, #2A2A2A, #FFF7EF, #F8C000 | Turquoise #28CDBD (blok), Deep Teal #354B49 (teks), putih, Mint |
| Subtitle | S1: kalimat utuh diam, putih bergaris tepi gelap, kata kunci oranye, dipatok bawah y 1520 | label kotak putih, teks Deep Teal, kata kunci blok Turquoise, 2-4 kata |
| Transisi | kilatan putih **tidak dipakai**; bunyi perpindahan jarang (≥ 8 dtk), zoom tanpa bunyi | crossfade ±0,24 dtk, "kertas dibalik", punch-in |
| Penutup organik | sapuan oranye, logo putih, "Jangan tunggu sakit untuk ke dokter gigi.", tombol "Simpan untuk nanti", tanpa WA | penutup seragam 4 dtk (logo, tagline, IG, WA, alamat) |
| Kamera | tanpa goyang buatan (Dir: "annoying") | sama |

Juga tetap berlaku: area aman (teks di y 250-1520, x ≤ 960), privasi pasien, klaim klinis ditandai "perlu cek dokter", tidak menyebut UPG di konten Ruma, dan warna merah/biru dari referensi hanya bila Dir mengizinkan.

## 2. Yang BOLEH diambil dari referensi
Struktur dan teknik: blok kata kunci besar, kata di belakang kepala (masker orang), zona atas/dada, warna = makna (dalam palet brand), pergantian framing digital (mis. 1,0 / 1,25 / 1,45, maks. 1,5× agar tidak pecah), push-in pelan, zoom kilat, whip, objek grafis metafora (2,5D, maks. 2), efek emosi pada kata tertentu (mis. "takut": tepi layar menggelap berdenyut + detak jantung + kata bergetar halus), dan suara efek yang menyatu dengan grafis (mis. ketikan saat kolom pencarian mengetik). Efek dipakai seperlunya, tidak di setiap adegan.

## 3. Alur kerja
1. **Bedah referensi dari file** (screen record lebih baik daripada link karena bisa diukur). Ambil frame 6-30 fps, ukur gerak kamera (optical flow), ukur warna, pisahkan suara (demucs), dan transkrip. Tulis hanya yang teramati.
2. **Laporan kecocokan brand**: tabel unsur referensi → aturan brand → sesuai / konflik → alternatif. Konflik yang menyentuh aturan terkunci ditanyakan ke Dir.
3. **Blueprint per adegan** (timeline, footage, kamera, grafis, subtitle, suara, catatan), lalu **minta ACC**. Jangan render sebelum disetujui.
4. **Pratinjau frame** di titik-titik penting, lalu cek teks menutup wajah atau tidak, dan apakah kata di belakang kepala masih terbaca.
5. **Render penuh**, lalu **QC** (§4), lalu kirim file ≤ 30 MB.

Resep teknis yang sudah terbukti (skrip, venv, angka): `references/resep-teknis.md`.

## 4. QC sebelum kirim
- Warna: luma/saturasi frame jadi vs asli ±5%.
- Volume: tabel per lapis, urutan musik < efek < suara; total -14 LUFS, puncak ≤ -1 dBTP.
- Brand: logo posisi/ukuran, huruf, palet, subtitle, penutup sesuai §1C.
- Area aman: `panduan-visual-terpadu/scripts/cek_area_aman.py <video> --tiap 3`.
- Sinkron: transkrip ulang video jadi; kata besar muncul ≤ 2 frame dari ucapannya.
- Wajah: mata dan mulut tidak tertutup teks/grafis.
- Teknis: durasi gambar = suara, tanda warna bt709, ukuran ≤ 30 MB.
- Klaim klinis ditandai "perlu cek dokter". Produksi ≠ izin unggah.

## 5. Prompt pemicu untuk Dir
Dir cukup mengirim video referensi dan footage, lalu menulis:

> Adaptasi gaya video ini ke footage [nama/folder footage] untuk [UPG Hertasning / UPG Antang / Ruma], tujuan [organik / iklan]. Ambil gaya editingnya saja. Warna footage, urutan volume, dan aturan brand jangan diubah. Bedah dulu, kirim blueprint, jangan render sebelum saya setujui.

Bila ada pengecualian, tambahkan di akhir, mis. "pakai musik pelan" atau "boleh warna merah untuk kata negatif".
