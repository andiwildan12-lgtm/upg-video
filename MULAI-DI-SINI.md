# Mulai di Sini (tim marketing)

> **Kalimat siap salin untuk semua tugas (bikin konten, ACC, revisi, tambah/ubah gaya, usulan):** buka **`PANDUAN-TIM.md`**.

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

## Gaya video UPG (diperbarui 1 Jan 2027)
Semua video **UPG** sekarang otomatis memakai gaya baku ini (tidak perlu diminta; sejak 14 Des 2026 staf boleh mengubahnya langsung, lihat `PANDUAN-TIM.md` bagian 4):
- **Hook footage**: dibuka dengan kalimat dokter yang paling bikin penasaran sejak detik 0, sekaligus jadi judul di dada.
- **Label kecil krem** di kiri atas untuk tahap ("Diperiksa dulu"). Huruf Poppins.
- **Subtitle**: potongan pendek di kotak gelap, kata kunci oranye. Nama dokter muncul sekali.
- **Logo UPG putih** di kiri atas sepanjang video.
- **Penutup** buram berisi pertanyaan untuk penonton dan tombol komentar.
- Tanpa musik dan tanpa bunyi perpindahan.

Gaya video ke-5 **"Halaman Kertas Perkenalan Dokter"**: hook footage → dokter diperkenalkan di halaman kolase kertas (foto guntingan + label "drg. Nama") → footage organik → penutup. Cara minta: *"Pakai gaya video 5 (halaman kertas perkenalan dokter) untuk footage drg. … UPG …"*.

**Alat tambahan visual** (gigi 2.5D + garis penunjuk, lingkaran merah, sorotan dokter + zoom kamera, judul tiga lapis, panel kertas): tidak perlu diminta khusus; Claude akan **menyarankan** yang cocok dengan footage-mu, menjelaskan alasannya, dan menampilkannya di **papan gambar** sebelum kamu ACC.
Contoh hasil: proyek `upg-video-projects/trial-kertas-arham-full` (drg. Arham, "Habis scaling kok gigi terasa bercelah?").

**Desain feed Instagram (2 Des 2026):** jenis siap pakai (lihat gambar `.claude/skills/desain-grafis-upg/galeri-template.jpg`): **Promo**, **Fakta gigi**, **Tebak 3 clue**, **Kamu tim mana?**, **Carousel**, **Before-after**, **Story info**. Semua memakai latar foto klinik yang dipudarkan, ukuran feed 3:4. Contoh minta: *"Bikin feed tebak 3 clue tentang benang gigi"*, *"Bikin carousel 5 slide tentang gigi sensitif"*, *"Bikin before-after dari 2 foto ini, sudah izin pasien, perawatannya tambal gigi depan"*. Before-after butuh izin tertulis pasien; promo hanya data resmi; isi klinis dicek Dir.

## Yang tidak bisa diubah staf
Harga, promo, nomor WA, alamat, klaim klinis; warna/font/logo; aturan privasi pasien; menghapus pilar & alur kerja; aturan ACC; memasang/menghapus skill. (Gaya, efek, style editing, dan gaya baku boleh diubah langsung, lihat bagian di bawah.) Kalau perlu perubahan, minta Claude menulisnya sebagai **usulan** (cabang `usulan/<nama>-<topik>`), lalu klik **Create PR** agar Dir meninjau. Nama dokter baru boleh langsung dipakai di konten.

## Mau menambah atau mengubah sound effect, efek, style editing, style video, gaya konten, gaya carousel, gaya baku, atau pilar?
**Langsung saja, tidak perlu menunggu Dir** (keputusan Dir 14 Des 2026). Ketik ke Claude:

> Saya **[nama]**, staf. **[Tambahkan / Ubah]** **[sound effect / efek / style editing / gaya konten / gaya carousel / gaya baku]** untuk **[UPG / Ruma / dua brand]**: **[jelaskan singkat]**. Alasannya **[kenapa]**. Sumbernya **[tautan / buatan sendiri]**.

Claude langsung menyimpannya ke `main` (bahan baru di `pustaka-tim/`, perubahan gaya di skill), jadi semua tim langsung memakai versi terbaru.

Syaratnya cuma empat:
1. Bahan **gratis / open source / bebas hak cipta**, sebut sumbernya.
2. **Warna, huruf, dan logo resmi tidak diubah.**
3. **Wajah/data pasien hanya kalau pasien sudah setuju** (misalnya untuk iklan); catat izinnya di proyek.
4. Perubahan gaya baku dicatat Claude: siapa, tanggal, alasan, sebelum → sesudah.

Yang **tetap perlu usulan ke Dir** (cabang `usulan/[nama]-[topik]` lalu Create PR): harga, promo, nomor WA, alamat, klaim klinis; warna/font/logo; gerbang ACC; menghapus pilar dan mengubah alur kerja; memasang atau menghapus skill. (Pilar baru boleh langsung ditambah di `pustaka-tim/pilar-tambahan.md`; setiap konten harus masuk salah satu pilar.)

## Penting
- Sebut **brand dan cabang** dengan jelas; UPG dan Ruma, Antang dan Hertasning tidak boleh tertukar.
- Wajah/data pasien hanya dengan izin; Claude menyamarkan otomatis.
- Claude tidak mengunggah apa pun ke media sosial.

## Hasil kerja langsung tersimpan untuk tim (13 Des 2026)
Rancangan, caption, thumbnail, dan desain yang Anda buat langsung disimpan Claude ke `main`, jadi teman satu tim dan Dir bisa melihat dan melanjutkannya. Tidak perlu membuat cabang atau pull request untuk hasil kerja. Yang tetap lewat usulan ke Dir hanya perubahan aturan, data resmi, dan skill. Video final tetap disimpan di Google Drive.
