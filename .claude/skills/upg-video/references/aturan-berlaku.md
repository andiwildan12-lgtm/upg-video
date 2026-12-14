# Aturan Berlaku UPG: satu sumber kebenaran (dirapikan 2 Des 2026)

Ringkasan aturan UPG yang **sedang berlaku**, diambil dari keputusan Dir terbaru. **Kalau file lain di skill ini, skill cabang, atau skill bersama bertentangan dengan file ini, file ini yang menang.** Bila ada keputusan Dir yang lebih baru, perbarui file ini dulu (sesi Dir), lalu catatan pembelajaran.
Dibaca bersama `panduan-visual-terpadu/references/gerbang-mutu.md` (brief → cek sebelum draf → revisi jadi aturan).

## 1. Identitas (semua jalur, semua format)
| Hal | Aturan berlaku | Sumber |
|---|---|---|
| Palet | Oranye **#FA7209** · Oranye Tua #CF6515 · Teks Gelap **#2A2A2A** · Krem #FFF7EF · Amber #F8C000 (gradasi logo). Berlaku juga untuk **Antang** (kode lama #E8771E/#262626/#F7EEE3 tidak dipakai lagi) | Panduan Visual Terpadu (dikunci) |
| Huruf | Nunito (judul 900/800, isi). Label kertas: **Courier Prime 700** + label kecil Nunito 900 oranye. Huruf lain hanya dari **alat tambahan visual** (`alat-tambahan.md`) bila dipilih untuk video tertentu. **Pengecualian Gaya 3 (retro) edukasi:** Alfa Slab One untuk judul retro dan Caveat untuk catatan tangan, **hanya di Gaya 3** (Panduan Visual Terpadu §3; keputusan Dir 2 Des 2026, audit antislop 002 no 10). Gaya 1 dan jalur lain tetap Nunito + Courier Prime | gaya baku 1 Des 2026 |
| Logo video | `logo-upg-mendatar.png` **oranye**, lebar 270 px, **x 60 · y 160**, kiri atas, **tampil sepanjang video**, tidak disembunyikan saat label tampil. Posisi y 160 sengaja di atas area aman (pengecualian resmi). Penutup: logo putih | `gaya-baku.md` (menggantikan `visual.md`, `jalur-rekaman.md` pojok kanan, logo transparan/auto-sembunyi) |
| Logo desain | kiri atas + rubrik di sebelahnya, **pojok kanan atas kosong** | `desain-grafis-upg` |
| Kontras | Teks di atas oranye = #2A2A2A (bukan putih). **Teks kecil desain (< 48 px di kanvas 1080) = #2A2A2A**; oranye tua #CF6515 hanya untuk judul besar ≥ 48 px tebal (keputusan Dir 2 Des 2026, audit antislop 002 no 1). Turquoise tidak dipakai UPG | Panduan Visual Terpadu §4 |

## 2. Video (semua jalur UPG)
| Hal | Aturan berlaku |
|---|---|
| Gaya baku | **Hook footage · label kertas B · subtitle S1 · logo oranye kiri atas** (`gaya-baku.md`). Ini menggantikan caption per kata, pill putih + emoji, dan stiker emoji yang masih tertulis di file lama |
| Subtitle | **S1**: satu kalimat utuh tampil diam, putih tebal bergaris tepi gelap, 1–2 kata kunci oranye. **Tanpa penanda pembicara**. Nama dokter hanya di perkenalan (name tag kertas / halaman kertas) |
| Musik | **Organik: tanpa musik/backsound** (23 Nov, ditegaskan lagi 27 Nov). **Iklan/rekaman Dir: boleh** musik dari Dir yang berlisensi jelas |
| Bunyi perpindahan | **Boleh, tapi jarang** (keputusan Dir 2 Des 2026: "boleh ada bunyi perpindahan tapi jangan terlalu sering, itu mengganggu, annoying"). Hanya di perpindahan besar (hook → isi, masuk kartu/halaman kertas, penutup); **jarak minimal ±8 dtk** antar-bunyi perpindahan; satu jenis bunyi lembut (whoosh pelan); **punch-in/zoom tanpa bunyi**; tidak pernah menimpa ucapan. Bawaan `build_timeline.py` (`sfx_jarak` 8, `sfx_zoom` false). Pilihan "tanpa bunyi sama sekali" tetap ada (`alat-tambahan.md` H) |
| Kilatan putih | Tidak dipakai sebagai bawaan (ditolak 23 Nov) |
| Ilustrasi | **2,5D** (gigi 2,5D + garis penunjuk, `alat-tambahan.md`). 3D realistis ditolak; pustaka 3D lama hanya untuk jalur MOTION/SERIAL 3D |
| Penutup organik | Template standar: oranye menyapu, logo putih, **"Jangan tunggu sakit untuk ke dokter gigi."** + 1 tombol ("Simpan untuk nanti" / "Komen"). **Tanpa WA, tanpa wajah dokter, tanpa nama cabang** |
| Penutup iklan | Kartu promo + WA cabang yang benar (template rancangan: WA **hanya untuk iklan**) |
| Footage asli | **Footage asli dipakai apa adanya** (keputusan Dir 14 Des 2026): tidak ada koreksi warna, grading, filter, pertajam, atau konversi HDR→SDR otomatis. Diubah hanya bila footage aslinya jelek (gelap, buram, warna rusak) **dan** ada permintaan Dir/staf. Catatan: footage iPhone HDR tanpa konversi bisa membuat oranye logo/teks tampak kemerahan di HP (temuan 7 Des 2026); bila itu terjadi, tunjukkan ke pembuat konten dan minta izin sebelum mengubah. Skrip konversi bila diminta: `upg-video-projects/iklan-behel-reels-hertasning/src/potong.sh` |
| Area aman | 1080×1920; teks penting y 250–1520, kanan 120 px kosong. Story desain: bawah 340 px (`desain-grafis-upg`) |
| Durasi | TikTok min. 40 dtk; IG sesuai isi. Gaya hook per akun: `alur-kerja-konten.md` |

## 3. Desain grafis
- Semua feed/carousel/before-after/promo/story/ucapan UPG **Hertasning** = skill `desain-grafis-upg`: **latar putih, 3:4 (1080×1440)**, judul maks. ±6 kata berstabilo oranye, kertas sobek + selotip, foto asli berbingkai. **Tidak boleh keluar dari gaya baku ini.** Ukuran 4:5 di Panduan Visual Terpadu sudah diganti, kecuali **iklan Meta 4:5** (template `iklan.html`).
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
8. **Gaya lama terpakai**: caption per kata, pill emoji, logo kanan/transparan, musik di organik, kartu WA di organik.
9. **Thumbnail salah fokus**: harus foto dokter (bila dokter menjelaskan), satu fokus, judul ≤ 6 kata di bawah dada.
10. **Video full motion/animasi** saat footage ada. Utamakan footage asli; motion hanya untuk menjelaskan yang tidak terlihat.

## 7. Menunggu keputusan Dir
- Gaya desain grafis UPG Antang.
