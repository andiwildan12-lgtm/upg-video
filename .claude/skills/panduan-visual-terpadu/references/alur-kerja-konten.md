# Alur Kerja Konten Organik per Platform (UPG & Ruma): template tim

Keputusan Dir, 29 Nov 2026. Berlaku untuk semua orang yang memakai repo `upg-video` dan `ruma-video` (Dir dan tim marketing). Identitas brand (warna, font, logo, data, format per pilar) tetap dari skill brand: UPG → `upg-video` + cabang; Ruma → `ruma-dental-video` / `desain-grafis-ruma`. @dalamgigi punya formatnya sendiri dan **tidak** ikut alur ini.

## 1. Empat akun, empat gaya
Konten lama boleh tetap mirroring. Konten baru dibuat **khusus per platform**: satu footage → beberapa aset; bagian tengah (ucapan asli dokter/pasien) boleh sama, yang beda **hook, pacing, penutup**.

| Akun | Yang dicari penonton | Hook 0–3 dtk (dari footage) | Teks layar hook | Isi & pacing | Penutup |
|---|---|---|---|---|---|
| **UPG IG** (Reels) | konten rapi, layak disimpan & dibagikan | H3 tindakan / H1 pertanyaan pasien / H6 hasil | **jawaban langsung dari dokter**: "Habis PSA boleh langsung scaling, asal tambalannya sudah tetap." (isi dicek dokter; hindari formula "...? Ini jawabannya") | urut, jelas, kartu ringkasan | Simpan untuk nanti / Tanya lewat DM |
| **UPG TikTok** | watch time + diskusi | **H2 kalimat dokter paling tegas, cold open** / H4 reaksi / H1 | **sentilan kebiasaan/mitos (tingkat 2)**: "Kirain habis PSA harus nunggu lama?" | jeda dipangkas, potongan 2–4 dtk, zoom bergantian, **min. 40 dtk** | kartu pertanyaan pilihan (A/B/C atau "tim mana?") + tombol **Komen** |
| **Ruma IG** | penjelasan tenang & premium | H3 detail tenang / H1 | **kalem, menjelaskan**: "Kenapa gigi dicek dulu sebelum ditambal" | lambat, bersih, blur (bukan mosaik), pilar Ruma §10e | Simpan untuk nanti / Tanyakan langsung |
| **Ruma TikTok** | relatable, tetap premium | H1 / H2 versi halus | **pertanyaan relatable (tingkat 1–2)**: "Pernah ditambal tapi ngilu lagi?" | sedikit lebih cepat dari IG, tetap tenang | pertanyaan terbuka: "Kamu pernah ngalamin?" |

### Bank jenis hook (dicari saat analisis footage)
H1 pertanyaan asli pasien · H2 kalimat dokter paling tegas/mengejutkan · H3 aksi tindakan menarik (sinar biru, monitor, rubber dam) · H4 reaksi pasien (cermin, ngilu, senyum; izin) · H5 POV staf/suasana (MOFU) · H6 hasil/before-after (izin tertulis, BOFU).

### Tingkat ketajaman hook
1 halus (bertanya) · **2 menyentil kebiasaan/mitos, bukan orangnya** · 3 menyindir orangnya. **UPG maks. tingkat 2, Ruma maks. tingkat 1–2.** Tidak menakut-nakuti; fakta hanya dari ucapan dokter atau validasi Dir. Hook harus dijawab oleh isi dan mewakili seluruh isi.

## 2. Alur kerja (template, wajib diikuti setiap konten)
1. **Footage masuk** → analisis (`analisis-footage-konten`): berapa konten layak, momen hook H1–H6 tiap konten.
2. **Tawarkan paket aset** ke pemberi tugas, satu pertanyaan sekaligus, contoh:
   > "Footage ini bisa jadi: (a) Reels **TikTok**, (b) Reels **IG**, (c) **Carousel IG**, (d) **Before-after** (bila ada izin tertulis & foto sebelum/sesudah). Mau dibuat yang mana, dan mulai dari TikTok atau IG?"
   Sertakan di tawaran: beda hook IG vs TikTok untuk topik itu (1 baris masing-masing). Kalau video satu platform sudah ada untuk footage yang sama, cukup buat versi platform lainnya.
3. **Sebelum rancangan pertama:** isi brief 9 hal dan jalankan cek Brand/Bukan-AI/Data (`gerbang-mutu.md`).
4. **Kerjakan satu-satu** (urutan sesuai pilihan; TikTok dulu atau IG dulu sama-sama boleh). Per aset:
   rancangan singkat (cerita inti + storyboard) → **papan gambar** → **ACC** → render final → audit 2× (ucapan↔teks, privasi per 0,5 dtk) → kirim video → setelah OK, **thumbnail/sampul** platform itu (aturan thumbnail brand; video yang dijelaskan dokter → foto dokter).
5. **Aset berikutnya** dari paket (platform lain → carousel → before-after), tiap aset lewat gerbang ACC sendiri.
6. **Catat di README** satu baris per aset (nama proyek per platform, mis. `<slug>-tiktok`, `<slug>-carousel`).
7. **Ukur 7 hari setelah tayang** (angka diisi tim/Dir): IG → simpan, bagikan, jangkauan · TikTok → rata-rata durasi tonton, % sampai habis, komentar. Masukkan ke catatan pembelajaran brand (UPG `upg-video/references/catatan-pembelajaran.md`, Ruma `ruma-dental-video/references/catatan-pembelajaran.md`); pola yang menang jadi kiblat konten berikutnya.

## 3. Carousel & before-after (IG)
- **Carousel**: 5–7 slide, **UPG 3:4 (1080×1440, `desain-grafis-upg`)**, Ruma 4:5 (1080×1350, `desain-grafis-ruma`): sampul pertanyaan → 1 poin per slide (frame footage/3D + teks pendek) → slide ringkasan → slide "Simpan". Palet/font brand; skill teknik `carousel-writer` + panduan brand.
- **Rumus 5 slide untuk carousel edukasi.** *Usulan dari Tika, belum disetujui Dir* (14 Des 2026). Alasan: urutan ini memberi slide "masalah" sebelum solusi dan slide "contoh nyata" yang membuat orang menyimpan postingan. Sumber: panduan "Rumus Carousel Viral Pake Claude" (@ruangsepri); yang diambil hanya caranya, teksnya tidak disalin.
  1. **Hook**: judul 2–3 baris; pakai angka, hasil, atau sentil kebiasaan/mitos. Buat 5 pilihan dulu, lalu pilih satu. Ketajaman tetap mengikuti tabel hook di atas (UPG maks. tingkat 2, Ruma 1–2, tidak menakut-nakuti).
  2. **Masalah dan penyebabnya**: 2–4 kalimat dari situasi sehari-hari pasien, bukan teori.
  3. **Solusi**: satu jalan keluar yang bisa langsung dicoba; satu slide, satu ide.
  4. **Pendalaman**: contoh nyata, perbandingan, atau angka. Fakta klinis hanya dari ucapan dokter/data resmi; before-after hanya dengan izin tertulis pasien.
  5. **Ajakan**: satu ajakan saja (mis. simpan, atau CTA brand; GrowWith hanya follow). Tanpa ajakan "komen kata kunci, nanti dikirim ke DM".
  - Batas: maks. ±40 kata per slide. Caption maks. ±80 kata, kalimat pertama membuat orang membuka carousel, ajakannya sama dengan slide terakhir.
  - Nada bahasa tetap per brand (UPG ramah, Ruma kalem), tidak memakai "lu/gua". Boleh ditambah slide ringkasan bila isi perlu 6–7 slide.
  - Cek sebelum ACC: judul slide 1 terbaca di thumbnail feed, slide 2 menyebut masalah nyata audiens, tiap slide satu ide, ada minimal satu contoh nyata, satu ajakan, caption nyambung.
- **Before-after**: hanya dengan **izin tertulis pasien**, sudut & cahaya sama, tanpa edit hasil, sertakan konteks (perawatan apa, berapa kunjungan) dan "hasil tiap orang bisa berbeda". Wajah disamarkan kecuali izin wajah.

## 4. Untuk anggota tim baru
- Kirim link folder Drive footage + sebut **brand & cabang**, dokter, dan izin pasien.
- Sebutkan nama Anda di awal sesi (sapaan "Dir" hanya untuk owner).
- Jawab tawaran paket aset (langkah 2), lalu ACC di tiap papan gambar dengan kata jelas: **acc / gas / ok / setuju**. **ACC konten staf diberikan staf pembuatnya** (tercatat dengan nama); Dir memantau dan membimbing. Perubahan aturan/data/skill dari staf = **usulan** di cabang `usulan/<nama>-<topik>` (CLAUDE.md, Peran pengguna).
- Tidak ada yang diunggah otomatis; video dikirim di chat, unggah manual.
