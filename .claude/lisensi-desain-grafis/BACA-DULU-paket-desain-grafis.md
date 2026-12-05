# Paket Skill Desain Grafis (24 skill)

## Cara pasang
1. Ekstrak zip ini di **folder utama repo** Anda (sejajar dengan README.md repo).
   Folder `.claude/skills/` akan berisi 24 skill.
2. Commit & push folder `.claude/skills/` ke GitHub.
3. Buka sesi Claude Code baru di repo itu — skill terbaca otomatis.
   Panggil dengan menyebut kebutuhannya (mis. "buatkan poster promo bleaching Ruma"), atau `/nama-skill`.

Catatan: folder `.claude` diawali titik sehingga bisa tersembunyi di File Manager/Finder. Aktifkan "tampilkan file tersembunyi" bila tidak terlihat.

## Isi paket

### A. Desain grafis & visual (Anthropic, lisensi Apache 2.0)
| Skill | Fungsi |
|---|---|
| canvas-design | Poster, karya visual, desain statis dalam PNG/PDF (termasuk font) |
| theme-factory | 10 tema warna & font siap pakai untuk slide, dokumen, halaman web |
| frontend-design | Arah visual halaman web/aplikasi agar tidak terlihat template |
| algorithmic-art | Seni generatif dengan kode (p5.js) |
| paint | Ilustrasi gaya cat air lewat kode |

### B. Alur kerja desain (plugin Design Anthropic)
| Skill | Fungsi |
|---|---|
| design-critique | Kritik desain: hierarki, konsistensi, keterbacaan |
| design-system | Menyusun/merapikan sistem desain (warna, tipografi, komponen) |
| design-handoff | Spesifikasi desain untuk diserahkan ke developer |
| accessibility-review | Cek kontras, ukuran teks, keterbacaan (WCAG) |
| ux-copy | Teks tombol, pesan, label pada tampilan |

### C. Desain konten media sosial (social-media-skills, lisensi MIT)
| Skill | Fungsi |
|---|---|
| brand-profile | **Pakai pertama** — profil brand (UPG / Ruma) yang dibaca skill lain |
| design-and-templates | Brand kit + template ulang-pakai untuk tim non-desainer |
| canva | Produksi grafis on-brand di Canva (feed, carousel, quote card, thumbnail) |
| image-prompt | Brief gambar & prompt AI lintas model |
| nano-banana / flux / ideogram | Prompt khusus model gambar AI tersebut |
| ai-image-editing | Hapus latar, hapus objek, upscale, restorasi foto |
| quote-cards-and-text-graphics | Kartu kutipan, grafis teks & angka |
| infographic-and-data-viz | Infografis dan grafik yang jujur & mudah dibaca |
| carousel-writer | Isi & alur slide carousel Instagram/LinkedIn/TikTok |
| thumbnail-design | Thumbnail YouTube |
| pinterest-pin-design | Desain pin Pinterest |
| before-after-and-transformation | Konten before–after yang kredibel dan etis (relevan untuk hasil perawatan gigi) |

## Yang sengaja tidak disertakan
- brand-guidelines (Anthropic): isinya warna & font brand Anthropic, tidak cocok untuk UPG/Ruma.
- Skill non-desain (copywriting, jadwal posting, analitik). Beberapa skill di bagian C menyebut skill
  seperti hook-writer, caption-writer, atau scheduling-and-queue sebagai langkah lanjutan; tanpa skill itu, bagian tersebut dilewati.

## Lisensi
- Bagian A: Apache 2.0 — salinan di `LISENSI/anthropic-skills-Apache-2.0.txt` dan di tiap folder skill.
- Bagian C: MIT (Frank Heijdenrijk) — `LISENSI/social-media-skills-MIT.txt`.
- Bagian B: berasal dari plugin Design milik Anthropic; file lisensi tidak ikut terpasang di sesi ini. Cek lisensi repo asalnya sebelum repo Anda dibuat publik.
Simpan repo sebagai private bila ragu.
