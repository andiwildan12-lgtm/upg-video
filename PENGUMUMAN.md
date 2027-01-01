# Pengumuman untuk tim marketing (repo UPG)

Aturan tampil: lihat CLAUDE.md, "Pengumuman aktif". Pengumuman berstatus **AKTIF** ditampilkan Claude ke staf satu kali per sesi, tepat sebelum mengerjakan permintaan konten pertama. Dir mengubah status jadi **SELESAI** bila tidak perlu ditampilkan lagi.

---

## [AKTIF] Gaya video dan desain terbaru, berlaku mulai 1 Jan 2027 (keputusan Dir)

Claude otomatis memakai gaya ini, tidak perlu diminta. Konten lama tidak perlu diulang.

**Video UPG**
1. Buka dengan kalimat dokter yang paling bikin penasaran, sejak detik 0.
2. Subtitle di kotak gelap, kata kunci oranye. Label kecil krem di kiri atas. Huruf Poppins.
3. Tanpa musik dan tanpa bunyi perpindahan. Wajah dokter jangan di-zoom dekat.
4. Penutup buram berisi pertanyaan untuk penonton dan tombol komentar.

**Video Ruma:** judul di dada, kartu ilustrasi gigi, penutup berisi pertanyaan. Alamat yang benar **Jl. Rusa No. 65A**.

**Untuk keduanya:** sekitar 50 detik sampai 1 menit lebih, satu video satu pesan satu dokter, ucapan dokter jangan terpotong.

**Desain UPG:** latar foto klinik yang dipudarkan, judul Poppins berstabilo oranye, semua kotak lurus. Kertas sobek dan selotip tidak dipakai lagi.

**GrowWith:** foto ruangan klinik, kotak hijau lalu oranye, logo di tengah atas.

**Merekam dengan iPhone:** matikan Video HDR (Pengaturan, Kamera, Rekam Video) supaya warna tidak berubah saat diedit.

---

## [AKTIF] Kalian bebas menambah & mengubah gaya, 14 Des 2026 (keputusan Dir)

1. **Boleh langsung, tanpa menunggu Dir:** menambah atau mengubah sound effect, efek visual/body effect, transisi, **style editing, style video**, gaya konten, gaya hook, thumbnail, carousel, template, bahkan **gaya baku**, dan **menambah pilar konten baru**. Syarat: setiap konten masuk salah satu pilar. Ketik ke Claude: "Tambahkan/Ubah ... untuk UPG/Ruma: ...". Claude langsung menyimpannya ke `main` (bahan baru di `pustaka-tim/`).
2. Syarat: bahan **gratis/open source/bebas hak cipta** (sebut sumber); **warna, huruf, dan logo resmi tidak diubah**; **wajah/data pasien hanya bila pasien sudah setuju** (mis. iklan); setiap perubahan gaya baku dicatat Claude.
3. Yang tetap lewat usulan: harga, promo, WA, alamat, klaim klinis, warna/font/logo, gerbang ACC, menghapus pilar, alur kerja, memasang/menghapus skill.
4. File hasil (render PNG/JPG, PDF, video) **tidak disimpan di repo**; kirim lewat grup/Drive.

## [AKTIF] Repo dirapikan & hasil kerja langsung tersimpan, 13 Des 2026 (keputusan Dir)

1. **Hasil kerja kalian sekarang langsung masuk `main`** (rancangan, papan, caption, thumbnail, desain). Tidak perlu cabang atau pull request lagi, dan teman satu tim bisa langsung melihat dan melanjutkan. Claude menyimpannya otomatis setiap selesai satu tahap.
2. Yang **tetap lewat usulan ke Dir**: perubahan aturan brand, data resmi (harga, promo, WA, alamat, klaim klinis), dan skill.
3. Hasil kerja lama yang tercecer di cabang (GrowWith, veneer, crown, jembatan 3D, behel cicilan, happy hour scaling, tambal keluarga, dll.) sudah dipindah ke `main`.

---

## [AKTIF] Alat edit video baru: HyperFrames + ghost-editor, 13 Des 2026 (keputusan Dir)

Claude sekarang bisa mengedit rekaman bicara ke kamera dengan lebih lengkap: memilih take terbaik, memotong jeda, menaruh subtitle dan kartu nama, zoom ke wajah saat orangnya menjawab, emoji animasi, transisi kilat, sampai render MP4. Contoh cara minta:
- *"Edit 8 klip wawancara ini jadi satu Reels, kasih zoom ke muka waktu jawab"*
- *"Tambah emoji dan efek suara di jawaban yang lucu"*
- *"Jawaban terakhir dibikin zoom sombong"*

Aturan tetap: gaya video ikut gaya baku akun, bukan gaya contoh; teks dan emoji tidak menutupi wajah; efek suara hanya yang berlisensi (tanpa sound meme dari YouTube); tidak ada unggah otomatis. Detail: `.claude/skills/panduan-visual-terpadu/references/alat-edit-hyperframes-ghost.md`.

---

## [AKTIF] Skill Instagram baru, 9 Des 2026 (keputusan Dir)

Claude sekarang punya 13 skill khusus Instagram, dipakai otomatis (tidak perlu sebut namanya). Contoh cara minta:
- *"Bikin Reels dari ide: gigi sensitif habis minum es"*: dapat beberapa pilihan hook + skor, naskah, teks layar, urutan detik.
- *"Bikinkan caption untuk video ini"*, *"Susun story hari ini untuk promo scaling"*, *"Rencanakan posting minggu depan"*.
- *"Ini 10 postingan terakhir + angkanya, mana yang berhasil?"* (tempel data insight), *"Nilai profil IG kita"*.
- *"Balas komentar-komentar ini"*, *"Tulis DM untuk follow up pasien yang tanya harga behel"*.

Aturan tetap: desain ikut gaya baku brand (UPG 3:4 1080x1440), data harga/WA hanya dari data resmi, **komentar/DM/posting dikirim sendiri oleh staf** (tidak ada yang otomatis).

---

## [AKTIF] Pembaruan 8 Des 2026: pelafalan UPG, wajah dokter di iklan behel, alat edit baru (keputusan Dir)

1. **Narasi AI menyebut UPG "Uupe-ge".** Di naskah suara (ElevenLabs) tulis **Uupe-ge**, bukan "UPG"/"U-pege"/"Uu-pe-ge". Teks di layar tetap **UPG**. Contoh suara: `upg-video-projects/iklan-behel-reels-hertasning/audio/uji-klinik-gigi-7-Uupe-ge.mp3`. Claude menerapkannya otomatis.
2. **Wajah dokter, khusus iklan behel:** tidak boleh terlihat dari depan, dari samping yang masih bisa dikenali juga tidak. Dari belakang, bahu ke bawah, tangan saat tindakan, dan alat boleh. **Jangan pakai blur**; pilih bingkai/footage lain. Video iklan lain tetap seperti aturan 5 Des (dokter boleh tampil bermasker).
3. **Alat edit baru** (dipakai otomatis oleh Claude): `ffmpeg-skill` (potong, warna HDR iPhone, volume, cek ukuran per platform), `herk-edit-kit` (buang jeda & salah ucap di rekaman dokter/staf bicara ke kamera), `bang-motion` (grafik bergerak).
4. **Contoh acuan iklan Reels:** `upg-video-projects/iklan-behel-reels-hertasning` versi **V5** (label kertas bergerak, 4 kasus pasien di akhir, ajakan WA). Videonya tidak ada di repo (file besar); minta Claude merender ulang dari proyek itu bila perlu.
5. **Tugas tim untuk iklan behel V5** (daftar lengkap di `catatan-produksi.md` proyek itu): pastikan izin tertulis 4 pasien sebelum tayang, buat sampul Reels/TikTok, teks iklan Meta 2–3 versi, caption + hashtag IG & TikTok. ACC oleh staf pembuatnya; tidak diunggah oleh Claude.

---

## [SELESAI] Gaya video UPG terbaru, berlaku mulai 1 Des 2026 (keputusan Dir)

**Semua video UPG sekarang otomatis memakai gaya ini** (tidak perlu diminta, tidak boleh diganti tanpa izin Dir):
1. **Pembuka pakai footage asli**: footage klinik penuh layar + judul pertanyaan.
2. **Label langkah gaya kertas**: kertas sobek berselotip, tulisan mesin ketik berstabilo oranye, tanpa emoji (contoh: *LANGKAH 1 · Ditanya dulu*).
3. **Subtitle kalimat utuh**: tampil diam, putih, 1–2 kata kunci oranye. Tanpa tulisan "dokter/pasien" saat orang bicara; nama dokter hanya saat perkenalan dokter.
4. **Logo UPG oranye di kiri atas** sepanjang video.

**Gaya video ke-5: Halaman Kertas Perkenalan Dokter** → hook footage → dokter diperkenalkan di halaman kolase kertas (foto dokter + label "drg. Nama") → footage organik → penutup.
Cara minta: *"Pakai gaya video 5 (halaman kertas perkenalan dokter) untuk footage drg. [nama], UPG [cabang]…"*

**Alat tambahan visual** (baru): gigi 2.5D + garis penunjuk, lingkaran merah, sorotan dokter + zoom kamera, judul tiga lapis, panel kertas penjelas. Bukan gaya terpisah: Claude akan **menyarankan** alat yang cocok untuk footage-mu, menjelaskan, dan menampilkannya di **papan gambar** sebelum kamu ACC.

Contoh hasil gaya 5: proyek `upg-video-projects/trial-kertas-arham-full` (drg. Arham, "Habis scaling kok gigi terasa bercelah?").
Berlaku untuk UPG saja; Ruma Dental belum berubah. Usulan perubahan gaya → sampaikan ke Claude sebagai **usulan** untuk Dir.

---

## [SELESAI] Desain feed Instagram UPG, berlaku mulai 2 Des 2026 (keputusan Dir)

Semua **feed, carousel, before-after, dan promo** UPG sekarang dibuat Claude dengan gaya baku (tidak perlu diminta):
- **Latar putih**, ukuran **3:4 (1080×1440)**, judul besar maks. ±6 kata dengan stabilo oranye, kertas sobek + selotip, foto asli berbingkai, logo kiri atas.
- **Before-after cukup feed** (story hanya kalau diminta), tanpa nama dokter, tanpa tulisan "sudah izin", selalu ada "Hasil tiap orang berbeda-beda." Lingkaran penanda hanya untuk kasus cabut gigi. **Izin tertulis pasien tetap wajib** (sampaikan ke Claude bahwa sudah ada izin).
- **Promo** hanya memakai data resmi (harga, jadwal, WA).
- **Isi edukasi** (carousel, fakta gigi) diambil dari ucapan dokter UPG yang dicocokkan dengan jurnal/buku, atau langsung dari jurnal/riset; sumbernya ditulis di slide terakhir.
- Pola posting yang disarankan: **2 Reels + 1 feed** per baris grid.

Jenis yang tersedia (gambar contoh: `.claude/skills/desain-grafis-upg/galeri-template.jpg`): Promo, Fakta gigi, Tebak 3 clue, Kamu tim mana?, Carousel, Before-after. **Semua desain wajib tetap di gaya baku ini** (putih, kertas krem, stabilo oranye, Nunito, logo kiri atas), termasuk nanti story info jam layanan dan ucapan hari besar. Tidak pakai warna, huruf, atau ornamen tema lain. **Postingan iklan/promo: wajah dokter tidak boleh tampak** (kode etik); cukup tangan dokter saat tindakan, alat, atau hasil.

Cara minta: *"Bikin feed promo scaling"*, *"Bikin feed tebak 3 clue tentang benang gigi"*, *"Bikin carousel: gigi sensitif habis bleaching"*, *"Bikin before-after dari 2 foto ini (sudah izin pasien), perawatannya tambal gigi depan"*.

