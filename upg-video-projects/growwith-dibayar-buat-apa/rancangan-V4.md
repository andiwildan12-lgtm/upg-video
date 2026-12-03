# Rancangan V4 · GrowWith "POV: jelasin kerjaanmu ke bocil umur 5 tahun"

Revisi dari V3 (permintaan Dwi, 3 Des 2026): **suara di video awal masih bocor, terdengar seperti suara "ngecap". Suara itu dihilangkan, fokus ke suara pertanyaannya saja.**

## Yang berubah
**Hanya audio bagian pertanyaan** (detik 0–10,25, klip awal video 44,85–55,1 dtk). Menurut Dwi, bunyi "ck" (decak mulut) terdengar dari "Halo Kak Zahra" sampai sekitar detik 9. Penanganannya:
1. **Bunyi "ck" dihapus satu per satu.** Sekitar 320 lonjakan bunyi pendek (≤ 8 ms) di frekuensi tinggi dideteksi otomatis, termasuk yang menumpuk di atas suara bicara. Di titik itu hanya bagian frekuensi tinggi yang dibuang, jadi suara vokal tidak ikut terpotong. Skripnya `hapus_ck.py`, ditambah adeclick halus.
2. **Pembersihan dasar:** desis ruangan diturunkan sedikit. Di jeda antar-kalimat yang benar-benar tanpa suara, volume diturunkan 18 dB. Skripnya `bersih_awal.py`.
3. **Ucapan tetap utuh.** Sudah dicek dengan transkrip: "Halo Kak Zahra … Bakal dijelasinnya kayak gimana?" terdengar lengkap.

Pratinjau dengar: `pratinjau-suara-awal-sebelum-sesudah.mp3`. Isinya versi lama, jeda 1 detik, lalu versi yang sudah dibersihkan.

Bagian lain sama persis dengan V3 (gambar, teks, urutan, durasi 47,4 dtk), termasuk jawaban Kak Zahra yang tetap suara asli.

## Naskah narasi
Tidak berubah dari V3 (ucapan asli, tanpa narasi).

## Storyboard
Tidak berubah dari V3.

## Cek sebelum draf
- **Brand ✔:** tidak ada perubahan tampilan
- **Bukan-AI ✔:** suara asli tetap dipakai; hanya bunyi pengganggu yang diturunkan
- **Data ✔:** tidak ada perubahan
