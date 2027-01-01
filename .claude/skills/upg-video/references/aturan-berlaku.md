# Aturan Berlaku UPG: satu sumber kebenaran (diperbarui 1 Jan 2027)

Ringkasan aturan UPG yang **sedang berlaku**, diambil dari keputusan Dir terbaru. **Kalau file lain di skill ini, skill cabang, atau skill bersama bertentangan dengan file ini, file ini yang menang.** Bila ada keputusan Dir yang lebih baru, perbarui file ini dulu (sesi Dir), lalu catatan pembelajaran.
Dibaca bersama `panduan-visual-terpadu/references/gerbang-mutu.md` (brief → cek sebelum draf → revisi jadi aturan).

## 1. Identitas (semua jalur, semua format)
| Hal | Aturan berlaku | Sumber |
|---|---|---|
| Palet | Oranye **#FA7209** · Oranye Tua #CF6515 · Teks Gelap **#2A2A2A** · Krem #FFF7EF · Amber #F8C000 (gradasi logo). Berlaku juga untuk **Antang** (kode lama #E8771E/#262626/#F7EEE3 tidak dipakai lagi) | Panduan Visual Terpadu (dikunci) |
| Huruf | **Poppins** untuk semua video dan desain UPG (600 isi dan subtitle, 700 dan 800 judul), menggantikan Nunito (keputusan Dir 16 Des 2026). Poppins lebih lebar: cek ulang teks panjang. Pengecualian Gaya 3 (retro): Alfa Slab One, Caveat, Courier Prime. Berkas Nunito masih disimpan hanya untuk membuka proyek lama | keputusan Dir 16 Des 2026 |
| Logo video | `logo-upg-mendatar-putih.png` **putih**, lebar 290 px, **x 64, y 170**, kiri atas, tampil sepanjang video, bayangan tipis. Penutup: logo tegak oranye `logo-upg-resmi.png` | `gaya-baku.md`, 1 Jan 2027 |
| Logo desain | kiri atas + rubrik di sebelahnya, **pojok kanan atas kosong** | `desain-grafis-upg` |
| Kontras | Teks di atas oranye = #2A2A2A (bukan putih). **Teks kecil desain (< 48 px di kanvas 1080) = #2A2A2A**; oranye tua #CF6515 hanya untuk judul besar ≥ 48 px tebal (keputusan Dir 2 Des 2026, audit antislop 002 no 1). Turquoise tidak dipakai UPG | Panduan Visual Terpadu §4 |

## 2. Video (semua jalur UPG)
| Hal | Aturan berlaku |
|---|---|
| Gaya baku | **Kalimat dokter di detik 0 jadi judul di dada, subtitle kotak gelap, label krem kecil kiri atas, logo putih, penutup buram dengan pertanyaan** (`gaya-baku.md`). Menggantikan label kertas sobek, subtitle bergaris tepi, dan penutup oranye |
| Subtitle | Potongan pendek sesuai ucapan (maks. ±5 kata), Poppins 600 50 px putih di kotak gelap transparan, kata kunci oranye muda #FF9A4D, ujung bawah y 1520. Suara pasien diawali "Pasien:". Nama dokter cukup sekali di label nama |
| Musik | **Organik: tanpa musik.** Iklan/rekaman Dir boleh, musik berlisensi dari Dir. Urutan volume: musik paling pelan, lalu efek, lalu suara orang (musik ±27 dB di bawah suara saat bicara, ±22 dB saat jeda) |
| Bunyi perpindahan | **Video organik UPG: tanpa bunyi perpindahan, pop, atau ding** (koreksi Dir 31 Des 2026: "mengganggu"). `sfx_auto` bawaan `false`. Hanya dipakai bila Dir/staf meminta untuk video tertentu, maks. satu bunyi lembut tiap ±8 dtk |
| Kilatan putih | Tidak dipakai sebagai bawaan (ditolak 23 Nov) |
| Ilustrasi | Kartu krem kecil berisi ilustrasi gigi, hanya bila menjelaskan hal yang tidak terlihat di rekaman. 3D realistis ditolak; pustaka 3D lama hanya untuk jalur MOTION/SERIAL 3D |
| Penutup organik | 4 dtk: gambar terakhir diburamkan dan digelapkan, logo oranye, garis, **pertanyaan untuk penonton** (baris kedua bergaris bawah oranye), tombol "Tulis di komentar". **Tanpa WA, harga, dan nama cabang** |
| Penutup iklan | Kartu promo + WA cabang yang benar (template rancangan: WA **hanya untuk iklan**) |
| Footage asli | **Warna rekaman tetap asli**: tanpa koreksi warna, filter, saturasi, atau pertajam. Rekaman iPhone HDR harus jadi warna standar sebelum ditempel teks dan logo, dengan alat Apple, bukan FFmpeg biasa (hasilnya pucat): di Mac `avconvert --preset Preset1920x1080 --source A.MOV --output A-sdr.mov` (pakai `Preset3840x2160` bila akan di-zoom). Di sesi cloud yang tidak punya `avconvert`, minta rekaman versi standar: iPhone, Pengaturan, Kamera, Rekam Video, matikan Video HDR. Jangan memakai rekaman berlatar **dinding hijau** (klinik UPG lama); cek sampai pinggir gambar |
| Area aman | 1080×1920; teks penting y 250–1520, kanan 120 px kosong. Story desain: bawah 340 px (`desain-grafis-upg`) |
| Durasi dan isi | Organik **±50 dtk sampai 1 menit lebih sedikit**. Satu video, satu pesan, satu dokter. Ucapan dokter tidak boleh terpotong dan pembahasan selesai sampai jawabannya. Wajah dokter **tidak di-zoom dekat**: pakai lebar rekaman asli. Gaya hook per akun: `alur-kerja-konten.md` dan `gaya-video-2027.md` |

## 3. Desain grafis
- Semua feed/carousel/before-after/promo/story/ucapan UPG **Hertasning** = skill `desain-grafis-upg`: **3:4 (1080×1440), foto klinik dipudarkan jadi latar krem, judul Poppins maks. ±6 kata berstabilo oranye, kotak dan foto lurus** (versi 1 Jan 2027, menggantikan latar putih + kertas sobek + selotip). **Tidak boleh keluar dari gaya baku ini.** Ukuran 4:5 di Panduan Visual Terpadu sudah diganti, kecuali **iklan Meta 4:5** (template `iklan.html`).
- **Antang:** belum punya gaya desain. **Tanya Dir dulu** sebelum membuat desain Antang (poster gradasi lama di `upg-antang-video` bukan acuan).
- Isi klinis desain: ucapan dokter UPG yang dicocokkan dengan jurnal/buku, atau langsung dari sumber; sumber dicatat.
- Foto dari internet hanya yang bebas hak cipta, sumber dicatat di `FOTO.md`.

## 4. Orang, privasi, klaim
| Hal | Aturan berlaku |
|---|---|
| Wajah dokter | **Edukasi/organik: boleh** (thumbnail video yang dijelaskan dokter = foto dokter). **Desain iklan/promo (statis): tanpa wajah dokter**; tangan saat tindakan, alat, dan hasil boleh (kode etik, 2 Des). **Video iklan: dokter boleh tampil bermasker** (keputusan Dir 5 Des 2026, diusulkan Bayu; pertama di iklan PSA Hertasning); syarat: dokter yang tampil setuju dipakai untuk iklan, pasien tidak dikenali atau ada izin tertulis. **Khusus iklan behel** (keputusan Dir 7–8 Des 2026, iklan Reels behel Hertasning V4/V5): wajah dokter jangan terlihat dari depan, dari samping yang masih bisa dikenali juga tidak; dari belakang, bahu ke bawah, tangan, dan alat boleh; **jangan diblur** (Dir: "jelek"), cari bingkai lain atau ganti adegan. Iklan lain tetap ikut aturan 5 Des (dokter boleh tampil bermasker) |
| Pasien | Organik: mosaik **hanya bila wajah pasien jelas terlihat** (cek tiap 0,5 dtk); pasien dari belakang/tertutup tangan dokter = tanpa mosaik. Nama pasien yang terucap di suara asli boleh tetap terdengar, tetapi tidak ditulis di subtitle/teks layar (keputusan Dir 11 Des 2026). Wajah tampil hanya dengan izin. Pasien di bawah umur: izin tertulis orang tua. Before-after: izin tertulis |
| Rontgen | Alat rontgen dan layar foto rontgen **tidak boleh terlihat** di video mana pun (23 Nov). Video Antang lama yang memuat rontgen **tidak dipakai ulang** tanpa dipotong |
| Asisten | 1 asisten per tindakan; footage 2 asisten tidak dinarasikan sebagai standar |
| Camilan/es krim | **Tidak disebut di iklan**; di konten organik boleh bila memang terlihat di footage |
| Pelafalan | **Semua narasi AI UPG: tulis fonetik "Uupe-ge"** di naskah TTS (keputusan Dir 8 Des 2026 setelah uji Uupe-g / Uu-pe-ge / Uupe-ge dengan suara Rocky: Dir memilih "Uupe-ge"; menggantikan "Uu-pe-ge" 7 Des, "U-pege", dan "UPG apa adanya"; contoh suara `upg-video-projects/iklan-behel-reels-hertasning/audio/uji-klinik-gigi-7-Uupe-ge.mp3`); teks layar tetap "UPG" |
| Data | WA: **Hertasning 0896-7341-5806 · Antang 0895-1013-2102**. Harga, promo, alamat hanya dari skill cabang; yang tidak tertulis → "perlu konfirmasi Dir" |

## 5. ACC
Kata sah untuk ACC produksi: **acc / gas / ok / setuju** sebagai jawaban atas pertanyaan "ACC produksi Rancangan V{n}?". Pujian ("bagus", "keren") atau "lanjut bahas" **bukan** ACC. ACC diberikan pembuat konten (Dir atau staf pembuatnya), dicatat dengan `acc_gate.py --by`.

## 6. Penyebab revisi tersering (cegah dari draf pertama)
Disusun dari catatan pembelajaran 15 Nov–2 Des 2026. **Cek daftar ini sebelum menunjukkan papan gambar.**
1. **Isi tidak sampai / terasa asal jadi.** Pesan inti tidak jelas, atau ucapan dokter hanya laporan kasus. Uji dulu: penonton pulang tahu apa?
2. **Hook tidak mewakili seluruh isi**, atau hook dibuka pelan. Kalimat/gambar terkuat harus ada di detik 0–1.
3. **Bahasa terlalu teknis atau memakai istilah alat** (mis. "kamera IO"). Pakai bahasa pasien.
4. **Ucapan terpotong** di tengah kata/kalimat, atau ada ucapan pasien yang tidak diberi teks. Potong di jeda dan cek transkrip.
5. **Efek suara menimpa ucapan**, atau bunyi perpindahan terlalu sering ("annoying, template").
6. **Privasi terlewat**: mosaik bergeser, mata/wajah pasien sempat terlihat, monitor atau rontgen terlihat.
7. **Unsur dekoratif tidak cocok**: stiker/emoji tidak sesuai ekspresi, label lebih banyak dari ucapan, gaya ramai tanpa fungsi.
8. **Gaya lama terpakai**: kertas sobek, selotip, subtitle bergaris tepi, caption per kata, pill emoji, musik atau bunyi perpindahan di organik, kartu WA di organik.
9. **Thumbnail salah fokus**: harus foto dokter (bila dokter menjelaskan), satu fokus, judul ≤ 6 kata di bawah dada.
10. **Video full motion/animasi** saat footage ada. Utamakan footage asli; motion hanya untuk menjelaskan yang tidak terlihat.

## 7. Menunggu keputusan Dir
- Gaya desain grafis UPG Antang.
