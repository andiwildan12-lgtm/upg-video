# Usulan dari Tika, belum disetujui Dir: pakai "Brand style guide terbaru"

- **Diusulkan:** Tika (Sri Sartika Dewi), 27 Des 2026, di sesi Claude.
- **Sumber:** PDF "Brand_style_guide_terbaru.pdf" (29 halaman, deck "Panduan Visual Terpadu" versi baru) yang dikirim Tika. PDF tidak disimpan di repo; minta file aslinya ke Tika bila perlu.
- **Alasan:** Tika meminta panduan ini "dipelajari dan mulai dipakai". Isinya mengubah warna, huruf, dan ukuran resmi UPG serta GrowWith. Staf tidak boleh mengubah hal itu sendiri, jadi perubahannya ditulis di sini untuk keputusan Dir.
- **Status sampai Dir memutuskan:** aturan lama di `SKILL.md`, `desain-grafis-upg`, dan `upg-video` tetap berlaku. Isi file ini **belum dipakai** untuk produksi.

## 1. Yang berubah: UPG Dental Care

| Hal | Aturan berlaku sekarang | Di style guide terbaru |
|---|---|---|
| Oranye utama | #FA7209 | **#FE7406** |
| Oranye tua / judul besar di atas krem | Oranye Tua #CF6515 | **Bright Orange #DF6308** |
| Teks gelap | #2A2A2A | **#33302D** |
| Kuning gradasi logo | Kuning-Amber #F8C000 | **#FEC516** |
| Krem latar | #FFF7EF | #FFF7EF (sama) |
| Video Gaya 3 | Krem #FFF1D0 + #7A3608 | sama |
| Huruf grafis | Nunito ExtraBold (judul) + Nunito (isi) | **Poppins Bold** (judul, kalimat promosi, subjudul, kategori, info penting) + **Inter Reguler** (deskripsi, edukasi, keterangan). Halaman 17 juga menyebut **Montserrat SemiBold** untuk subjudul/kategori, yang tidak sejalan dengan halaman 3 ("maksimal 2 keluarga font") |
| Huruf video | Nunito | **Poppins** (+ Inter di halaman 20); Gaya 3 tetap Alfa Slab One + Caveat + Courier Prime |
| Ukuran feed & carousel | 3:4, 1080×1440 (`desain-grafis-upg`, keputusan Dir 1–2 Des 2026) | **1080×1350 (4:5)** |
| Layout feed (contoh hlm 18–19) | latar putih, kertas sobek + selotip + stabilo, logo kiri atas, pojok kanan atas kosong | latar putih/krem, logo di tengah atas dalam kotak, judul Poppins di tengah, tombol pill oranye "Geser →" dengan teks gelap, blok harga oranye |
| Video (hlm 9, 15, 20) | gaya baku 1 Des 2026: subtitle kalimat utuh diam, label kertas, tanpa caption per kata, pill, dan stiker emoji | caption per kata 1–3 kata, kata kunci pill oranye #FE7406 teks gelap, stiker emoji, kartu ilustrasi, transisi white flash, SFX pop/whoosh/ding, area aman kanan 120 px |
| Foto & grading (hlm 14) | footage asli apa adanya, tanpa koreksi warna (keputusan Dir 14 Des 2026) | "warm natural, sedikit glow" |

## 2. Yang berubah: GrowWith

| Hal | Aturan berlaku sekarang | Di style guide terbaru |
|---|---|---|
| Hijau | #01AB7A | **Hijau kebiruan #3CB09C** |
| Orange | #F28621 | **#F77A18** |
| Teks isi | Hitam #020202 | **Dark brown #33302D** |
| Soft White | #F3F4F7 | sama |
| Kontras di atas hijau | hitam 7,0:1 | deep teal / dark brown 7,0:1 |

## 3. Yang tidak berubah: Ruma Dental

Palet (Turquoise #28CDBD, Mint White #E8F8F6, Deep Teal #354B49, Silver Grey #54665D, Soft Grey #F4F5F4), proporsi, huruf (Neue Montreal + Montserrat), ukuran 1080×1350, dan aturan teks sama dengan yang berlaku. Contoh baru di hlm 11 dan 23: subtitle putih di atas latar Deep Teal transparan 30%, sebagian kalimat judul diberi blok.

## 4. Yang sama di semua brand (tidak berubah)

Peran 3 akun, funnel, sapaan "kamu", contoh gaya bahasa, area aman story/reels (atas ±250 px, bawah ±400 px), struktur video 15–60 detik, larangan antar-akun, checklist sebelum unggah, izin tertulis pasien untuk before-after dan testimoni.

## 5. Yang perlu Dir putuskan

1. Palet UPG baru (#FE7406, #DF6308, #33302D, #FEC516) menggantikan palet sekarang?
2. Huruf UPG: Poppins + Inter menggantikan Nunito? Montserrat SemiBold dipakai juga atau tidak (aturan maksimal 2 keluarga font)?
3. Feed dan carousel UPG kembali ke 1080×1350, atau tetap 3:4 (1080×1440)?
4. Layout feed UPG ikut contoh baru (logo tengah, pill), atau tetap gaya baku kertas + stabilo?
5. Video UPG kembali ke caption per kata + pill + emoji, atau tetap gaya baku 1 Des 2026?
6. Grading "warm natural, sedikit glow", atau tetap footage apa adanya (14 Des 2026)?
7. Palet GrowWith baru (#3CB09C, #F77A18, teks #33302D)?

Bila disetujui, yang perlu diubah: `panduan-visual-terpadu/SKILL.md` §1–4, `upg-video/references/brand.md` dan `aturan-berlaku.md`, `desain-grafis-upg` (template, CSS, `desain.py`), file huruf Poppins/Inter (Google Fonts, OFL), dan aturan GrowWith di skill video.
