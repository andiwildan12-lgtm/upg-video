# ID card karyawan UPG Dental Care

**Keputusan Dir 13 Des 2026, diusulkan Tika (Sri Sartika Dewi, Creative Officer).** Template resmi ID card karyawan.
Tanggal: 9 Desember 2026. Pasangannya untuk Ruma ada di repo `ruma-video`, folder `ruma-dental-video/idcard-karyawan/`, cabang yang sama.

## Alasan
Karyawan belum punya ID card yang seragam. Tika meminta satu desain per brand, dengan konsep yang berbeda dari Ruma, yang bisa dipakai semua karyawan UPG. Pratinjau desain ada di kanvas Design "Usulan ID Card UPG dan Ruma", halaman "2 desain per brand".

## Desain: "Papan kerja"
- Kartu mendatar 85,6 x 54 mm (ukuran kartu ID standar).
- Depan:
  - Logo UPG di kiri atas, pojok kanan atas kosong.
  - Nama dengan stabilo oranye, seperti dokumen penting yang ditandai.
  - Jabatan di sobekan kertas krem.
  - Foto asli dicetak seperti foto lembaran, ditempel selotip.
- Belakang: logo UPG di atas kertas krem sobek, sama untuk semua karyawan.
- Mengikuti gaya baku `desain-grafis-upg`:
  - Latar putih, kertas krem #FFF7EF, stabilo oranye.
  - Nunito, teks #2A2A2A.
  - Bayangan dan selotip memakai nilai dari `upg.css`.
- Brief menyebut "Slate Grey". Warna itu tidak ada di panduan UPG, jadi diganti dengan warna teks resmi #2A2A2A.
- Foto: foto asli apa adanya, tidak diolah. Fotonya hanya dipotong tegak di dalam bingkai.

## Cara pakai
1. Simpan foto setiap karyawan di folder `foto/`. Fotonya harus tegak, setengah badan, orang di tengah, latar polos terang. Satu sesi foto bisa dipakai untuk kartu UPG dan Ruma.
2. Isi `karyawan.csv` dengan kolom `nama,jabatan,foto`, satu baris per orang. Nama dan jabatan otomatis ditulis kapital.
3. Jalankan `python3 buat.py`. Untuk daftar lain: `python3 buat.py daftar.csv`.
4. Hasilnya ada di `hasil/`:
   - `<nama>-depan.png` (1712 x 1080 piksel) dan `<nama>-depan.pdf` (ukuran kartu), untuk tiap karyawan.
   - `belakang.png` dan `belakang.pdf`.
   Folder `hasil/` tidak ikut disimpan di git.

Kebutuhan:
- Python 3.
- Node dengan `playwright` (sudah tersedia di sesi cloud).

## Yang perlu diputuskan Dir
- Desain ini boleh dipakai sebagai ID card resmi UPG atau tidak, untuk semua cabang atau tidak.
- Perlu tambahan data di kartu atau tidak (misalnya cabang atau nomor karyawan). Saat ini kartu hanya berisi logo, foto, nama, dan jabatan, sesuai brief.
