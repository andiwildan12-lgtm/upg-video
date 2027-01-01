# Jalur EDUKASI DOKTER & POV STAF (Gaya 1 / Gaya 3): konten organik UPG dari rekaman asli

> **Pembaruan 1 Jan 2027:** tampilan video mengikuti `gaya-baku.md` versi baru (judul di dada, subtitle kotak gelap, label krem, penutup buram, tanpa bunyi perpindahan). Sebutan "label kertas B", "subtitle S1", "logo oranye", dan "penutup oranye" di bawah adalah riwayat.

Dibuat atas permintaan Dir (20 Nov 2026): *"jadikan skill untuk konten khusus edukasi UPG"*. Proyek pertama: `edukasi-cabut-firdha`.
Pakai jalur ini saat Dir mengirim **rekaman dokter yang berbicara ke kamera** (biasanya banyak take dari DJI Mimo/HP) dan
ingin dijadikan **Reels edukasi bergaya "Gaya 1"**. Untuk iklan promo dengan kartu harga, tetap pakai EDIT REKAMAN.

> **Gaya baku sejak 1 Des 2026 (keputusan Dir, semua jalur; detail `references/gaya-baku.md`):** hook footage, **label kertas B** menggantikan pill putih + emoji, **subtitle S1** (kalimat utuh diam, putih bergaris tepi + 1–2 kata kunci oranye, tanpa penanda pembicara) menggantikan caption per kata, **logo UPG oranye kiri atas** sepanjang video, name tag kertas "drg. Nama". Bila bagian lain dokumen ini masih menyebut "pill emoji" atau "caption per kata 1–3 kata", yang berlaku adalah gaya baku ini. Gaya lama hanya bila Dir minta (`"caption_mode": "per-kata"`).

## 0. Katalog format baku konten organik UPG (keputusan Dir 25 Nov 2026: "jangan sampai rasa tiap konten berbeda")
**Format "montase urut jam rekam" (dulu B, contoh Video B drg. Naya) DIHAPUS dari pilar konten UPG** (keputusan Dir 25 Nov 2026: "monetase jam buang aja, jadi pilar konten gak cocok"); jangan diusulkan lagi, termasuk ide "Berapa lama sih…?" dari skill `analisis-footage-konten`.
Setiap analisis footage WAJIB memilih salah satu format ini sebelum menulis rancangan. Jangan mengarang struktur baru; kalau tidak ada yang cocok, laporkan ke Dir.
| Format | Pilar UPG (panduan §7) | Contoh yang disetujui | Syarat bahan | Struktur |
|---|---|---|---|---|
| A. Dokter bicara ke kamera (Gaya 1) | TOFU Dokter Menjelaskan / Mitos vs Fakta | `edukasi-cabut-firdha` | dokter menjelaskan ke kamera, suara jelas | hook → caption per kata + stiker/pill → 1 kartu checklist/chat → penutup |
| C. Footage tindakan + teks penjelasan | TOFU Dokter Menjelaskan | Video A drg. Naya (edukasi PSA) | gambar tindakan jelas + 1–2 ucapan dokter | hook → `teks` kalimat utuh per tahap → penutup |
| D. Testimoni pasien | MOFU Cerita Pasien / BOFU Testimoni | Video C Kak Nabil | wawancara pasien + izin tertulis | pill pertanyaan → jawaban pasien → selingan footage → penutup MOFU |
| E. Interaksi duduk sampai pulang | MOFU Sehari di Klinik / Cerita Pasien | `izza-scaling-A` | obrolan dokter-pasien jelas | pill langkah → ucapan asli → penutup |
**Beda dengan Ruma** (keputusan Dir 25 Nov 2026): pilar & format Ruma ada di skill `ruma-dental-video` §10e (repo `ruma-video`); jangan memakai nama pilar, tampilan, atau nada Ruma di video UPG. Rasa UPG: ramah, hangat, jelas, ramai klinik nyata, pill emoji, caption per kata, mosaik, penutup oranye tanpa WA.
Unsur tetap semua format: hook putih bayangan, pill langkah, caption per kata hanya untuk ucapan asli, `teks` kotak putih, tanpa musik, bunyi perpindahan jarang (maks. tiap ±8 dtk, keputusan Dir 2 Des 2026), penutup standar ("Jangan tunggu sakit untuk ke dokter gigi." + CTA funnel). Rekaman 1080p: zoom maks. ±1,2×; privasi lewat pilihan shot dulu, mosaik terakhir.

## 1. Tata bahasa visual "Gaya 1" (dari referensi Dir, folder Drive `1PvuEOaWdiV6EmG_Oc9-Xi2ms2UNIFJu0`)
| Unsur | Cara di UPG | Kapan |
|---|---|---|
| **Hook judul** | Teks putih besar berbayang di atas kepala (`titles.kind:"hook"`), pop-in | 0–5 dtk pertama; boleh juga di kalimat penutup |
| **Caption per kata** | Putih tebal di dada, 1–3 kata per grup, **kata kunci = kotak oranye** (`hl`) yang memantul | Sepanjang video, otomatis dari transkrip |
| **Stiker emoji** | Lingkaran putih + emoji, pop + mengambang, label oranye opsional | Tiap 3–6 dtk, diikat ke kata yang relevan |
| **Pill** | Kapsul putih + emoji + teks; bisa **dicoret merah** (mitos/anggapan salah) | Kontras "bukan X, tapi Y" |
| **Zoom punch-in** | Wajah digeser ke sepertiga atas dan diperbesar (`zooms`), "settle" kecil di tiap pergantian take | Kata penting, kalimat inti |
| **Kartu ilustrasi** | Latar krem berpola titik, video dokter mengecil jadi **polaroid miring** di kiri bawah (tetap bicara), isi: `chat` (bubble keluhan pasien), `checklist` (langkah bercentang), `judul` (teks besar) | 1–2 kartu per video untuk bagian yang paling "abstrak" |
| **Name tag** | **Cukup "drg. Nama"**, tanpa "UPG Dental Care" (koreksi Dir papan V1) | Awal kalimat kedua |
| **SFX padat** | pop, whoosh, ding, ketik, notifikasi pesan, swish, scratch (coret), zoom, sparkle, klik | **Otomatis** dari event (lihat §4) |
| **Backsound** | Musik ringan ceria, volume rendah di bawah suara dokter | Seluruh video (keputusan Dir: dibuat dengan ElevenLabs Music) |
| **End card** | Logo resmi UPG + 1 kalimat penutup + "Bersama drg. …" | 3 dtk |

Logo kecil di kiri atas **otomatis hilang** saat judul/pill/kartu tampil (pelajaran papan V1: logo kanan atas bertabrakan dengan judul).

## 1b. Gaya 3 (retro): `"gaya": 3` di edit.json (proyek pertama: pov-nur-fo-hertasning, 20 Nov 2026)
Dari panel "Gaya 3" referensi yang sama. Unsur:
- Judul `kind:"retro"`: huruf slab krem (Alfa Slab One) bergaris cokelat-oranye tua `#7A3608` (turunan oranye UPG; sejak v3.5, sebelumnya cokelat template `#5B3216`), **diketik huruf per huruf** + SFX ketik; `sub` = pill cokelat font mesin ketik (Courier Prime). Maks. ±14 huruf per baris di ukuran 86.
- Caption: kotak putih, teks gelap; kata sorot = pill cokelat.
- `notes`: coretan tangan (Caveat) + panah melengkung yang tergambar (`arrow:[x1,y1,x2,y2]`, `bend`).
- `counter`: lencana krem "label + angka + emoji" yang bertambah di tiap jangkar `hits` (+ding+sparkle). Disembunyikan saat kartu.
- Kartu checklist dengan **kepala kartu berlabel** (`window`, mis. "pasien baru · UPG Hertasning"), item lebih rapat (maks. 5 item). Lampu jendela ala Mac **dihapus** sejak v3.5 (antislop: kostum aplikasi).
- Contoh lengkap: `edukasi/contoh-edit-gaya3.json` (POV Nur). Gaya 1: `edukasi/contoh-edit.json` (drg. Firdha).
- End card `komen:true` = tombol 💬 Komen.
Font OFL di `assets/` (GAYA3-FONTS-OFL-LICENSE), disalin otomatis oleh setup.

**Konten POV staf (bukan dokter):** pola sama; teks ucapan ditulis manual per potongan (`say` + `speech_from/to`) karena logat Makassar sering salah ditangkap Whisper ("weatmin"=WA admin, "kitansi"=kuitansi, "kiris"=QRIS). Wajah profil samping tidak terdeteksi Haar → ukur `fx,fy` manual dari frame bergrid (`drawgrid=w=120:h=120`).
**Privasi meja FO:** buang nominal tagihan, nama pasien, jawaban kesehatan pasien, nama dokter; formulir di meja diberi `blur:[[x,y,w,h]]` per potongan (koordinat rekaman, ikut zoom).


**Bawaan template sejak v3.5 (hasil audit antislop 001):** latar kartu & end card polos (pola titik hanya bila `"dots": true` dengan alasan tertulis); bayangan hanya untuk polaroid & penghitung (caption, stiker, item checklist datar/tipis); coretan tangan pakai warna gelap `"color": "#7A3608"` bila di atas dinding terang.

**Cek antislop untuk video (pelajaran audit 001 POV Nur, 20 Nov 2026; mode default "during", lihat CLAUDE.md):**
- Angka/penghitung tidak boleh menyiratkan statistik yang tidak benar (mis. judul "sehari berapa kali?" + penghitung berhenti di 7). Bingkai sebagai ajakan ("coba hitung"), bukan klaim (R-17, R-36).
- Coretan/teks tidak boleh melebihi ucapan asli (mis. "dipantau sampai pulang" padahal hanya "hubungi WA admin") (R-36).
- Kontras teks di atas rekaman diukur, bukan dikira: coretan putih di dinding krem hanya 2,0–2,5:1 → pakai cokelat tua/garis tepi. Teks kecil ≥4,5:1, besar ≥3:1 (R-25). Ukur dengan luminans piksel frame.
- Emoji hanya bila bermakna dan cocok ekspresi (❤️ terima kasih, 🙏 salam); buang emoji hiasan di judul, coretan, end card (R-04).
- Satu fokus per layar: saat ada judul + caption + penghitung, jangan tambah stiker.
- Judul retro: jaga margin kanan ≥120 px (tombol Reels); 2 baris lebih baik dari 3.

## 1c. Alat tambahan visual (keputusan Dir 1 Des 2026)
Unsur dari uji coba "Gaya 4" (kini arsip latihan) boleh ditambahkan ke Gaya 1/3/jalur 5: lihat `references/alat-tambahan.md`. Claude menyarankan 1–3 alat yang cocok di rancangan, menjelaskan, dan menampilkannya di papan gambar. Bunyi perpindahan bawaan sekarang jarang (§2); opsi "tanpa bunyi sama sekali" ada di alat tambahan H.

## 2. Keputusan Dir untuk jalur ini
- Tujuan default: **Reels organik** (tanpa harga/promo, tanpa nomor WA di end card) kecuali Dir bilang iklan.
- **Penutup standar organik UPG** (sejak v3.11): `"end": {"sec": 3.0, "line1": "<1 kalimat penutup sesuai isi>", "cta": "Simpan untuk nanti"}`. CTA ikut funnel: TOFU "Simpan untuk nanti"/"Bagikan ke …", MOFU "Tanya lewat DM", atau `"komen": true`. Tanpa wajah dokter, tanpa nama cabang, tanpa teks nama klinik tambahan (logo mendatar putih sudah cukup).
- **Footage tanpa obrolan (b-roll + teks), terbukti Video A drg. Naya 23 Nov 2026:**
  - `cuts[].vol` = volume suara klip (0,25 untuk suara alat/ruangan; 1 untuk ucapan).
  - Ucapan asli yang gambarnya tidak layak (mis. ada rontgen/kamera goyang): potong audionya ke `public/sfx/<nama>.mp3`, pasang lewat `"sfx": [{"at": "c1@0.3", "file": "...", "vol": 1.0}]`, lalu pakai `say` + `speech_from/to` di potongan gambar pengganti.
  - Teks edukasi = `say` dengan rentang `in+0,3 … out−0,3` (caption per kata); transkrip proyek cukup `{klip: []}` agar hasil halusinasi Whisper ("terima kasih kerana menonton") tidak muncul.
  - Wajah pasien: `samarkan.py --gaya mosaik` (skill bersama, 12g) sebelum `build_timeline.py`.
- **Hasil audit Video A (23 Nov 2026), jadi bawaan:**
  - Tanpa kilatan putih antar-potongan (`flash` bawaan false); hard cut sudah cukup menandai pergantian (bunyi perpindahan jarang, lihat §2).
  - Teks penjelasan tanpa suara memakai judul `"kind": "teks"` (kalimat UTUH 1–2 baris dalam kotak putih, `*kata*` = sorot oranye, y ±1150), BUKAN `say` per kata (per kata hanya untuk ucapan asli yang terdengar; untuk ucapan pendek boleh juga `teks` dalam tanda kutip).
  - Ratakan suara ruangan per potongan: ukur LUFS tiap potongan, set `vol` agar ±−27 LUFS; potongan sangat pelan diberi gain di file klip.
  - Render final memakai loudnorm dua tahap; setelah render, audit minimal 2 kali (lembar frame tiap 0,5 dtk + profil loudness ebur128) sebelum dikirim ke Dir.
- **Jam rekam asli** (`"kind": "jam", "text": "16.42"` per potongan): badge kanan atas untuk konten "X jam dipadatkan"; jam diambil dari metadata klip (`analisis-footage-konten/inventaris.py`, WITA). Urutkan potongan sesuai jam; jangan menulis klaim urutan yang bertentangan dengan jam.
- **Cek tumpang tindih wajib sebelum render final** (permintaan Dir 23 Nov 2026): `python3 edukasi/scripts/cek_tumpang.py <proyek>` memeriksa semua kotak tulisan (judul, pill, teks, jam, name tag, logo, kartu) yang tampil bersamaan; harus "AMAN". Pola yang terbukti bertabrakan: name tag (y 1080) + kotak teks (y 1150) → taruh teks di y ≥ 1210 saat name tag tampil.
- **Kalimat penutup TETAP untuk semua konten organik UPG** (keputusan Dir, 23 Nov 2026): **"Jangan tunggu sakit untuk ke dokter gigi."** Yang berganti hanya tombol `cta` sesuai funnel (TOFU "Simpan untuk nanti", MOFU "Tanya lewat DM", atau `komen`). Bank kalimat per topik tidak dipakai lagi.
- Nama tampil: **"drg. Firdha"** (tanpa nama lengkap); ikuti pola ini untuk dokter lain, tanyakan namanya sekali.
- Pilih take/lokasi bebas, prioritas **"asal orang singgah nonton"**: hook terkuat di depan, take paling ekspresif.
- **Tanpa backsound musik untuk konten organik UPG** (keputusan Dir 23 Nov 2026: "kalau full kayak musik gitu saya enggak suka"). Pengganti: bunyi perpindahan otomatis **jarang** (keputusan Dir 2 Des 2026: "jangan terlalu sering, itu mengganggu"; jarak min. ±8 dtk, `sfx_jarak`; zoom tanpa bunyi, `sfx_zoom`) (`sfx_potongan`, bawaan aktif), "kling" (ding) saat pill langkah muncul, ding item checklist, whoosh + pop penutup. `"music": null`.
- **Emoji stiker harus cocok dengan ekspresi dokter saat itu** (koreksi Dir: dokter tersenyum tapi stiker 😰 = janggal). Emosi pasien (takut/cemas) ditampilkan lewat judul atau kartu chat, bukan stiker di samping wajah dokter yang tersenyum.
- Aturan "tanpa mata" tidak berlaku untuk dokter asli. Stiker emoji bukan karakter ilustrasi.
- Tetap: ACC sebelum produksi, papan gambar boleh setelah naskah/keputusan oke, klaim medis aman.

## 3. Alur kerja
1. **Ambil klip dari Drive** (folder per dokter, mis. "Cabut Gigi / dr. firdha / Video Edukasi"). Daftar file dengan Drive `search_files parentId=…` (bisa 2 halaman; **folder sering berisi unggahan ganda dari 2 akun → buang duplikat berdasarkan nama file**). Unduh paralel:
   `xargs -P 6 … curl -sL -o <nomor>.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` ke `aset-drive/<slug>/` (gitignored).
2. **Transkrip semua take** (Whisper lokal, tidak memakai kredit): ekstrak wav 16 kHz lalu `edukasi/scripts/transkrip.py`. 54 klip / 8,7 mnt ≈ 7 mnt.
3. **Pilih take terbaik per kalimat** dari transkrip: buang hitungan "tiga, dua, satu", "sorry", take terpotong. Cek gambar (frame tengah) untuk lokasi & ekspresi. Cari titik potong presisi dengan `silencedetect` (−35 dB/0,25 s, lalu −40 dB/0,08 s) atau profil loudness per 50 ms. **Awal kata pertama dari Whisper sering terlalu dini** (kata "Ada@0.0–1.6") → percayai jeda, bukan Whisper.
4. Draf di chat: hook, urutan potongan (tabel ucapan + visual + SFX), keputusan yang perlu Dir.
5. Setelah keputusan Dir: `setup_edukasi.py` → `prep_klip.py <folder-asli> <proyek> <nomor…>` (footage asli apa adanya; `--warna upg` hanya bila footage jelek dan diminta, keputusan Dir 14 Des 2026) → salin transkrip ke `work/transkrip.json` → posisi wajah (OpenCV Haar, `opencv-python-headless==4.10.*`; versi 5 tidak punya CascadeClassifier) → tulis `edit.json` → `build_timeline.py` → `render_edukasi.py papan "t1,…" V1` → kirim papan ke Dir.
6. "**gas render**" → catat ACC → buat backsound (ElevenLabs Music) + lengkapi SFX library bila belum ada → `build_timeline.py` → `render_edukasi.py final` (loudnorm −14 otomatis + verifikasi).

## 4. `edit.json` (satu-satunya file yang diisi per proyek)
Contoh lengkap: `edukasi/contoh-edit.json` (proyek cabut gigi drg. Firdha).
- `cuts`: `{clip, in, out, fx, fy, scale, flash}`: `fx,fy` = pusat wajah di 1080×1920 (dari deteksi wajah), `scale` ±1.42 untuk rekaman duduk berjarak (wajah lalu digeser ke y≈780 tanpa tepi hitam). `flash:false` untuk potongan yang masuk ke kartu.
- `replace`: koreksi ejaan Whisper (`"engan":"enggan"`, `"pencagutan":"pencabutan"`); nilai `""` = buang token.
- `hl`: kata yang disorot oranye.
- `titles`, `stickers`, `zooms`, `cards`, `nametag`, `end`, `music`.
- **Jangkar waktu** (jangan menghitung detik manual): `"c3:tenang"` awal kata, `"c3:tenang>"` akhir kata, `"c3:tenang#2"` kemunculan ke-2, `"c3@1.5"`, `"c3@end"`, `"end"`, plus `+0.2/-0.3`. Daftar kata per potongan ditulis ke `work/kata-per-potongan.txt`.
- **SFX otomatis** (`sfx_auto` default true): pop tiap stiker, sparkle untuk burst, swish tiap judul/pill, scratch saat coret, whoosh kartu masuk/keluar + end card, ketik + notifikasi tiap bubble, ding tiap centang, zoom tiap punch-in, klik name tag. SFX manual tambahan di `sfx: [{at, file, vol}]`.

## 5. Pustaka SFX bersama (`assets/sfx/`, disalin otomatis oleh `setup_edukasi.py`)
Nama file wajib: `pop, whoosh, swish, ding, typing, message, scratch, zoom, sparkle, click` (`.mp3`). Dibuat sekali dengan ElevenLabs SFX (`creative_generate_in_flow` node `sfx`), pendek (0,3–1,5 dtk), dipangkas sunyi depan, dinormalisasi. **Sudah tersedia (20 Nov 2026, ±190 kredit):** 10 file di `assets/sfx/`, dipangkas sunyi depan + loudnorm −16 (lihat prompt di `LISENSI-MUSIK.md` proyek edukasi-cabut-firdha). Tidak perlu dibuat ulang untuk proyek berikutnya.

**Backsound per proyek:** `creative_generate_in_flow` node `music`, model `eleven_music_v2_5`, `generations_count:1` (±1.000 kredit/80 dtk). Prompt terbukti: *"Instrumental only, no vocals. Light, warm, cheerful background music for a friendly educational social media video by a dentist. Soft plucked ukulele and gentle marimba, light finger snaps, soft bass, relaxed bouncy tempo around 100 BPM… Steady and unobtrusive so speech sits clearly on top… Duration 80 seconds, ends gently."* Normalisasi −16 LUFS → `public/backsound.mp3`, `music.volume` 0,14. Pengaturan node menampilkan "Instrumental: False" walau prompt minta instrumental → Dir cek tidak ada vokal.

## 6. Pelajaran teknis (terbukti)
- Rekaman DJI Mimo: 1080×1920 29,97 fps + stream data/thumbnail → `prep_klip.py` memetakan hanya `0:v:0` & `0:a:0`, 30 fps, loudnorm −14 per klip.
- faster-whisper di lingkungan ini: kirim audio sebagai **array numpy** (PyAV terpasang tidak menerima argumen `metadata_errors`).
- Papan gambar 10 frame ±30 dtk. Render final ±3–5 mnt untuk ±80 dtk video.
- Kartu chat: maks. 3 bubble pendek (≤45 karakter) agar tidak tertimpa polaroid.
- Durasi hasil ≈ jumlah potongan + 3 dtk end card; monolog dokter ±8–10 kalimat ≈ 80 dtk.

## 7. Daftar periksa sebelum kirim papan / final
**Audit papan (pelajaran V2→V3, diminta Dir "audit dlu papan gambarnya"):** render juga frame di momen transisi (stiker muncul, coret, centang, burst) + 1 still resolusi penuh, lalu cek:
- Efek burst/kilau **tidak boleh jatuh di wajah** → taruh di sekitar pill/judul.
- Emoji yang tampil jelek/gelap di Noto (mis. 🗣️ jadi kepala biru) → ganti (💬).
- Kutipan pasien di kartu chat = karangan → wajib label kecil **"ilustrasi"** (`note`).
- Teks kartu harus sama dengan ucapan dokter (mis. "selama pencabutan", bukan "perawatan").
- Kalimat yang sama jangan tampil 3x (judul + caption + end card): pakai `nocap:true` di judul, end card diisi ajakan komentar.
- Zoom dasar **±1,3×** (1,42× terlihat lembut di resolusi penuh).
- Wajah tidak tertutup judul/pill/stiker; stiker di kiri/kanan kepala (x≈220 / 860).
- Teks di area aman (y 250–1520, tidak di kanan ±120 px).
- Ejaan istilah & nama dokter benar; tidak ada klaim "pasti tidak sakit".
- Claude tidak bisa mendengar: Dir cek salah ucap, potongan kata, dan keseimbangan musik/SFX.

## 8. Jalur 5: HALAMAN KERTAS PERKENALAN DOKTER (keputusan Dir 1 Des 2026)
Asal: trial `upg-video-projects/trial-kertas-arham-full` (V1–V5). Dir: "halaman kertas perkenalan dokter itu jadi gaya video yang lain … gaya video yang 5".
- **Urutan:** hook footage (c0, ±3 dtk, `titles.kind:"hook"`) → **halaman kertas** (c1, footage dokter saat pertama tampil/bertanya, ±3–4 dtk, suara asli) → footage organik jalur 4 (label kertas B per langkah, subtitle S1) → kartu checklist (opsional) → penutup standar.
- **Halaman kertas** dibuat skrip `edukasi/scripts/halaman_kertas.py` (bukan Remotion): latar kertas bertekstur, foto guntingan berbingkai putih + 2 selotip yang videonya tetap berjalan, label nama kertas sobek "drg. Nama" berstabilo, subtitle kalimat gelap + kata kunci oranye di bawah foto, logo oranye kiri atas. **Tanpa goyang/stop-motion** (koreksi Dir: tidak cocok dengan footage organik). 0,65 dtk terakhir foto membesar halus menjadi footage penuh; potongan berikutnya = klip yang sama lanjut dari `out`, jadi sambungannya tidak terlihat.
- **Bukan hook, hanya sekali:** halaman kertas tidak dijadikan hook (koreksi Dir V2) dan tidak disebar di banyak titik video (koreksi Dir trial 9,8 dtk).
- **edit.json:** `"kertas": {"cut": 1, "nama": "drg. Arham", "crop": [100, 420, 900, 1100]}` (crop = area wajah+badan dokter di frame 1080×1920; hindari mosaik besar). Potongan c1 tanpa pill/judul, `caption: true`. Name tag `nametag` tidak dipakai (nama sudah di kertas). Subtitle rapi: isi `"kalimat": [...]` (kalimat utuh bertanda baca, urut, jumlah kata sama dengan transkrip; token `+kata` = kata terucap yang tidak ada di transkrip).
- **Produksi:** `build_timeline.py` → `render_edukasi.py papan` (ACC) → `render_edukasi.py final` → `halaman_kertas.py <proyek> buat` (cek `work/kertas-cek.jpg`) → `halaman_kertas.py <proyek> gabung out/<slug>-V{n}.mp4` → kirim `out/<slug>-V{n}-kertas.mp4` (loudnorm −14). Audit 2× seperti biasa, termasuk sambungan detik masuk/keluar halaman kertas (lembar 4 fps).
- **Motion** bila diperlukan di gaya ini: **2,5D, bukan 3D** (arahan Dir).

