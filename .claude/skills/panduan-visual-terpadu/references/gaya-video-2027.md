# Gaya video 2027: aturan bersama UPG dan Ruma (1 Jan 2027)

Tampilan per akun: UPG `upg-video/references/gaya-baku.md`, Ruma `ruma-dental-video/references/aturan-berlaku.md` §2. Berkas ini berisi yang sama untuk keduanya.

## Sebelum membuat
1. Lihat 3 unggahan terakhir dan 3 video yang disematkan di akun tujuan. Patokan gaya adalah yang sedang tayang, bukan contoh lama di repo.
2. Pilih **kalimat dokter yang paling memancing pertanyaan**. Kalimat itu jadi detik 0 dan judul. Contoh yang ramai di TikTok UPG: "Kenapa mau dicabut kalau giginya tidak sakit?". Gaya yang sama dengan pembuka lemah tetap sepi.
3. Papan gambar dulu: semua adegan dalam satu gambar, naskah di bawah tiap gambar. Render setelah ACC.

## Isi
- Satu video, satu pesan, satu dokter. Pesannya jelas, misalnya "Habis cabut gigi, jangan lakukan 4 hal ini", dengan poin bernomor dan rangkuman.
- ±50 dtk sampai 1 menit lebih sedikit. Versi 20 sampai 30 detik terasa seperti iklan.
- Alur: pembuka, sapaan, diperiksa, dijelaskan, dikerjakan, pesan.
- Pembahasan selesai sampai jawabannya. Jangan mengangkat kasus yang membuat klinik terlihat buruk.
- TikTok dan Instagram dibuat berbeda, bukan unggahan kembar.

## Memotong ucapan
- Kalimat dokter selesai dulu, baru pindah adegan. Cek kata sesudah titik potong, potong di jeda.
- Tanpa adegan diam atau berulang sebelum penutup; rangkuman tampil di atas ucapan terakhir.
- Setelah render, transkrip ulang video jadi dan cocokkan dengan subtitle.

## Warna dan suara
- **Warna rekaman tetap asli**: tanpa koreksi warna, filter, saturasi, atau pertajam. Rekaman iPhone HDR harus jadi warna standar sebelum ditempel teks dan logo, dengan alat Apple, bukan FFmpeg biasa (hasilnya pucat): di Mac `avconvert --preset Preset1920x1080 --source A.MOV --output A-sdr.mov` (pakai `Preset3840x2160` bila akan di-zoom). Di sesi cloud yang tidak punya `avconvert`, minta rekaman versi standar: iPhone, Pengaturan, Kamera, Rekam Video, matikan Video HDR.
- Urutan volume dari paling pelan: musik, efek, suara orang. Jangan mengulang potongan suara ruangan pendek.
- Aksi di rekaman yang memicu bunyi atau gerak: bunyi jatuh tepat di frame aksi dimulai, grafis berhenti saat aksi berhenti.

## Gaya pilihan: papan tulis dokter
Dipakai bila ada rekaman dokter menjelaskan langsung ke kamera. Bukan gaya wajib.
- Dokter di bagian bawah, papan putih seperti aplikasi gambar di iPad di bagian atas: bilah alat, kursor kecil, tulisan muncul seperti diketik, warna isi polos.
- Gambar di papan mengikuti ucapan. Tanpa spidol atau penghapus animasi (terasa buatan AI).
- Penutup papan layar penuh: "kirim ke temanmu", tanpa nama klinik dan WA. Bunyi ketikan hanya di penutup.
- Gerakan mematikan kamera selalu dipotong. Logat asli dokter dibiarkan.
