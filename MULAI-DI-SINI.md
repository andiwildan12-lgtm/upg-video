# Mulai di Sini (tim marketing)

Repo ini dipakai Dir dan staf marketing untuk membuat konten UPG Dental Care / Ruma Dental bersama Claude.

## Cara mulai
1. Terima undangan **collaborator** GitHub dari Dir (untuk repo `upg-video` dan `ruma-video`).
2. Buka **Claude Code** (claude.ai/code atau aplikasi Claude) dengan akun Anda sendiri, pilih repo ini.
3. Di pesan pertama, sebutkan **nama Anda** (contoh: "Saya Rina, staf marketing"). Claude menyapa Anda dengan nama.
4. Kirim permintaan seperti biasa, misalnya: *"Ini link Drive footage drg. Ainun, UPG Hertasning, pasien sudah izin. Bisa jadi konten apa?"* Tidak perlu menyebut nama skill; Claude memilih sendiri.

## Supaya sedikit revisi: sebutkan di permintaan pertama
Brand & cabang · organik atau iklan · platform (IG/TikTok/feed/carousel) · pesan inti 1 kalimat · dokter yang tampil (ejaan nama) · izin pasien · data promo bila ada · link footage. Yang tidak disebut akan diasumsikan Claude dan ditulis di rancangan; cek asumsinya sebelum ACC. Detail: `.claude/skills/panduan-visual-terpadu/references/gerbang-mutu.md`.

## Alur satu konten
Footage → Claude menawarkan paket (TikTok, IG Reels, carousel, before-after bila ada izin) → pilih → rancangan + papan gambar → Anda balas **acc / gas / ok / setuju** → video dibuat & dicek 2× → video dikirim di chat → thumbnail → **Anda unggah manual**. Setelah 7 hari, kirim angkanya ke Claude untuk dicatat.

## Baru: gaya video UPG (keputusan Dir, 1 Des 2026)
Semua video **UPG** sekarang otomatis memakai gaya baku ini (tidak perlu diminta, juga tidak boleh diganti tanpa izin Dir):
- **Hook footage**: dibuka dengan footage asli penuh layar + judul hook.
- **Label kertas**: penanda langkah di atas kepala berupa kertas sobek berselotip, tulisan mesin ketik berstabilo oranye (tanpa emoji).
- **Subtitle**: satu kalimat utuh tampil diam, putih bergaris tepi, 1–2 kata kunci oranye. Tidak ada label "dokter/pasien" saat orang bicara; nama dokter hanya muncul saat perkenalan dokter.
- **Logo UPG oranye** di kiri atas sepanjang video.

Gaya video ke-5 **"Halaman Kertas Perkenalan Dokter"**: hook footage → dokter diperkenalkan di halaman kolase kertas (foto guntingan + label "drg. Nama") → footage organik → penutup. Cara minta: *"Pakai gaya video 5 (halaman kertas perkenalan dokter) untuk footage drg. … UPG …"*.

**Alat tambahan visual** (gigi 2.5D + garis penunjuk, lingkaran merah, sorotan dokter + zoom kamera, judul tiga lapis, panel kertas): tidak perlu diminta khusus; Claude akan **menyarankan** yang cocok dengan footage-mu, menjelaskan alasannya, dan menampilkannya di **papan gambar** sebelum kamu ACC.
Contoh hasil: proyek `upg-video-projects/trial-kertas-arham-full` (drg. Arham, "Habis scaling kok gigi terasa bercelah?").

**Desain feed Instagram (2 Des 2026):** 6 jenis siap pakai (lihat gambar `.claude/skills/desain-grafis-upg/galeri-template.jpg`): **Promo**, **Fakta gigi**, **Tebak 3 clue**, **Kamu tim mana?**, **Carousel**, **Before-after**. Semua latar putih, ukuran 3:4. Contoh minta: *"Bikin feed tebak 3 clue tentang benang gigi"*, *"Bikin carousel 5 slide tentang gigi sensitif"*, *"Bikin before-after dari 2 foto ini, sudah izin pasien, perawatannya tambal gigi depan"*. Before-after butuh izin tertulis pasien; promo hanya data resmi; isi klinis dicek Dir.

## Yang tidak bisa diubah staf
Harga, promo, nomor WA, alamat, klaim klinis; warna/font/logo/gaya brand; aturan privasi pasien; pilar & gaya hook; aturan ACC; skill. Kalau perlu perubahan, minta Claude menulisnya sebagai **usulan** (cabang `usulan/<nama>-<topik>`), lalu klik **Create PR** agar Dir meninjau. Nama dokter baru boleh langsung dipakai di konten.

## Mau menambah sound effect, efek, gaya konten, atau gaya carousel?
Tambahan seperti ini mengubah skill, jadi harus lewat **usulan** dan baru berlaku setelah Dir merge. Ketik ke Claude kalimat ini, isi bagian dalam kurung:

> Saya **[nama]**, staf. Buat **usulan** untuk **[UPG / Ruma / dua brand]**: tambahkan **[sound effect / efek / gaya konten / gaya carousel]** berupa **[jelaskan singkat]**. Alasannya **[kenapa perlu]**, contohnya ada di proyek **[nama proyek, tanggal]**. Simpan di cabang `usulan/[nama]-[topik]`, lalu beri tahu saya kalau sudah siap untuk Create PR.

Setelah Claude selesai:
1. Buka GitHub repo tersebut, klik **Compare & pull request**, lalu **Create pull request**.
2. Kirim kabar ke Dir: "Pak Dir, ada usulan [topik] dari saya." Dir yang meninjau dan merge.

Catatan:
- Lampirkan file yang mau ditambahkan (file suara, contoh desain, tautan sumber). Sound effect wajib **berlisensi bebas pakai**; sebut sumbernya.
- Sebelum usulan disetujui, gaya atau efek baru boleh dicoba di proyek Anda sendiri, tapi belum jadi standar tim.
- Kalau Claude bilang push ditolak (akun Anda belum jadi kolaborator), salin usulan yang ditulis Claude di obrolan dan kirim ke Dir.

## Penting
- Sebut **brand dan cabang** dengan jelas; UPG dan Ruma, Antang dan Hertasning tidak boleh tertukar.
- Wajah/data pasien hanya dengan izin; Claude menyamarkan otomatis.
- Claude tidak mengunggah apa pun ke media sosial.

## Hasil kerja langsung tersimpan untuk tim (13 Des 2026)
Rancangan, caption, thumbnail, dan desain yang Anda buat langsung disimpan Claude ke `main`, jadi teman satu tim dan Dir bisa melihat dan melanjutkannya. Tidak perlu membuat cabang atau pull request untuk hasil kerja. Yang tetap lewat usulan ke Dir hanya perubahan aturan, data resmi, dan skill. Video final tetap disimpan di Google Drive.
