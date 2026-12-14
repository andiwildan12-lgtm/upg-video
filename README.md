# upg-video

Konten UPG Dental Care (Hertasning & Antang) dan GrowWith: Reels, TikTok, iklan Meta, desain feed/carousel. Dikerjakan bersama Claude Code; skill dipilih otomatis oleh Claude.

## Cara memakai
1. Buka Claude → **Code** → repo **upg-video**. Sebut nama Anda (Dir atau nama staf).
2. Ketik apa yang mau dibuat, mis. *"Ini footage drg. Arham di Drive, bisa jadi konten apa?"*, *"Bikin carousel PSA Hertasning"*, *"Bikin TikTok dari footage ini"*.
3. Brief → rancangan / papan gambar → **ACC** → video/desain jadi → thumbnail. Tidak ada render sebelum ACC. Tidak ada unggah otomatis.

## Tiga prinsip kerja (keputusan Dir 2 Des 2026)
Tidak terasa buatan AI · sedikit revisi · sesuai brief & style guide. Caranya ada di `.claude/skills/panduan-visual-terpadu/references/gerbang-mutu.md` (brief 9 hal, cek Brand/Bukan-AI/Data sebelum draf pertama, revisi berulang jadi aturan).

## File penting
| File | Isi |
|---|---|
| `.claude/skills/upg-video/references/aturan-berlaku.md` | **Satu sumber kebenaran UPG** (palet, logo, gaya baku, musik, privasi, data, 10 penyebab revisi tersering). Menang bila ada file lain yang bertentangan |
| `.claude/skills/upg-video/` | Skill video UPG: 5 jalur, gerbang ACC, template, skrip, catatan pembelajaran (riwayat) |
| `.claude/skills/desain-grafis-upg/` | Desain grafis UPG Hertasning (feed 3:4 putih, carousel, before-after, promo, iklan Meta, ucapan) |
| `.claude/skills/upg-hertasning-video/`, `upg-antang-video/` | Data resmi per cabang (WA, alamat, harga, footage) |
| `.claude/skills/panduan-visual-terpadu/` | Panduan visual terkunci UPG · Ruma · GrowWith, peta skill, alur kerja tim, gerbang mutu |
| `upg-video-projects/<proyek>/` | Satu folder per konten: rancangan, ACC, edit.json, papan gambar, thumbnail. Video final tidak disimpan di repo (arsip di Drive) |
| `PENGUMUMAN.md`, `MULAI-DI-SINI.md`, `PANDUAN-KOLABORATOR.md` | Pengumuman Dir, panduan staf baru, panduan Dir untuk tim |
| `dist/` | Paket unduh skill (`bash .claude/scripts/skill-bersama.sh zip`) |

Repo dipisah: UPG + GrowWith di sini; Ruma + @dalamgigi di `ruma-video`. Skill bersama (daftar `.claude/skill-bersama.txt`) identik di kedua repo, disamakan dengan `bash .claude/scripts/skill-bersama.sh kirim`.

## Folder proyek
| Folder | Isi |
|---|---|
| `upg-video-projects/<slug>/` | Semua proyek UPG (Antang, Hertasning) dan GrowWith: rancangan, papan, acc.json, caption, thumbnail |
| `kalender-konten/` | Kalender & rencana posting |
| `anti-slop/` | Laporan audit antislop (`audit-NNN-tanggal.md`) |
| `usulan/` | Lampiran usulan staf yang sudah diputuskan Dir (riwayat); usulan baru lewat cabang `usulan/<nama>-<topik>` |
| `docs/` | Audit panduan Canva |
| `aset-drive/` | Salinan footage dari Drive untuk dikerjakan, tidak masuk repo |

**Simpan hasil kerja (13 Des 2026):** hasil kerja Dir dan staf langsung disimpan ke `main` supaya seluruh tim bisa melihatnya; perubahan aturan, data resmi, dan skill tetap lewat usulan ke Dir. Video final (.mp4) disimpan di Google Drive, bukan di repo.
