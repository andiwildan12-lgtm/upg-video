# Rancangan V4 · GrowWith "POV: jelasin kerjaanmu ke bocil umur 5 tahun"

Revisi dari V3 (permintaan Dwi, 3 Des 2026): **suara di video awal masih bocor, terdengar seperti suara "ngecap". Suara itu dihilangkan, fokus ke suara pertanyaannya saja.**

## Yang berubah
**Hanya audio bagian pertanyaan** (detik 0–10,25, klip awal video 44,85–55,1 dtk). Menurut Dwi, bunyi "ck" (decak mulut) terdengar dari "Halo Kak Zahra" sampai sekitar detik 9, paling jelas di detik 6–8. Permintaannya: bunyi selain kata atau kalimat dihilangkan. Penanganannya:
1. **Pembersihan dasar** (`bersih_awal.py`): desis ruangan diturunkan, dan jeda tanpa suara diturunkan 18 dB.
2. **Bunyi "ck" dihapus per klik, dua kali** (`hapus_ck.py`, kepekaan tinggi, ±1.200 klik), ditambah adeclick.
3. **Frekuensi tinggi di atas ±4,2 kHz dipotong**, karena di situ bunyi "ck" paling tajam. Akibatnya suara sedikit lebih "lembut", tapi kata tetap jelas. Frekuensi 2,5 kHz dinaikkan sedikit supaya ucapan tetap terang.
4. **Hanya ucapan yang disisakan** (`hanya_ucapan.py`): bagian tanpa kata dibisukan.
5. **Ucapan tetap utuh.** Sudah dicek dengan transkrip: "Halo Kak Zahra … Bakal dijelasinnya kayak gimana?" lengkap.

Pratinjau dengar: `pratinjau-suara-pertanyaan-bersih.mp3`. Isinya hanya versi yang sudah dibersihkan, tanpa versi lama.

Bagian lain sama persis dengan V3 (gambar, teks, urutan, durasi 47,4 dtk), termasuk jawaban Kak Zahra yang tetap suara asli.

## Naskah narasi
Tidak berubah dari V3 (ucapan asli, tanpa narasi).

## Storyboard
Tidak berubah dari V3.

## Cek sebelum draf
- **Brand ✔:** tidak ada perubahan tampilan
- **Bukan-AI ✔:** suara asli tetap dipakai; hanya bunyi pengganggu yang diturunkan
- **Data ✔:** tidak ada perubahan
