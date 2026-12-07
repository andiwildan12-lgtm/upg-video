---
name: herk-edit-kit
description: Kit edit video Nate Herk (MIT, berbasis HyperFrames + GSAP) untuk mengedit rekaman asli talking-head dokter/staf menjadi Reels, Shorts, atau iklan pendek - potong jeda (cut-silences), buang salah ucap (cut-mistakes), alur edit lengkap (short-form-edit, edit-video), dan grafik bergerak HyperFrames. Pakai saat ada rekaman orang bicara ke kamera yang perlu dipotong rapi, atau saat butuh referensi teknik edit reels. Identitas brand UPG/Ruma, gerbang ACC, dan larangan unggah tetap menang.
---

# Herk Edit Kit (pintu masuk)

Kit ini dipasang utuh di folder skill ini (keputusan Dir 7 Des 2026; sumber `nateherkai/herk-edit-kit`, lisensi MIT + `licenses/PIPELINE-USE-PERMISSION.txt` yang mengizinkan video komersial). **Folder skill ini = akar kit**: semua path di skill kit seperti `scripts/...`, `docs/...`, `style-library/...` dibaca relatif ke folder ini. Video contoh dan proyek kit (examples/, video-projects/) tidak ikut disalin.

## Pilih sub-skill (baca SKILL.md-nya di `kit-skills/`)
| Kebutuhan | Baca |
|---|---|
| Hapus jeda/dead air dari rekaman bicara | `kit-skills/cut-silences/SKILL.md` |
| Buang ucapan salah, gagap, kalimat diulang | `kit-skills/cut-mistakes/SKILL.md` |
| Rekaman jadi Reels/Shorts/iklan pendek lengkap | `kit-skills/short-form-edit/SKILL.md` (+ `docs/EDITING-PLAYBOOK.md`) |
| Video panjang | `kit-skills/edit-video/SKILL.md` |
| Komposisi/animasi HyperFrames, GSAP | `kit-skills/hyperframes/SKILL.md`, `kit-skills/gsap/SKILL.md`, `kit-skills/hyperframes-cli/SKILL.md` |

## Aturan pakai di repo UPG/Ruma
- **Teknik saja.** Gaya tampilan (logo, warna, huruf, subtitle, label kertas, penutup) tetap dari skill brand: UPG `upg-video/references/aturan-berlaku.md` + `gaya-baku.md`; Ruma `ruma-dental-video/references/aturan-berlaku.md`. Gaya, musik, dan template bawaan Nate (`style-library/`, `style-templates/`) **tidak** dipakai menggantikan identitas brand.
- Musik: organik tanpa musik (UPG & Ruma); iklan hanya musik berlisensi dari Dir.
- Gerbang ACC, privasi pasien (mosaik/blur, rontgen), dan larangan unggah otomatis tetap berlaku. Proyek disimpan di folder proyek repo (`upg-video-projects/<slug>/`, dst.), bukan `video-projects/` kit.
- Transkripsi kit memakai ElevenLabs (`scripts/transcribe-elevenlabs.mjs`, memakai kredit); boleh diganti transkripsi lokal (faster-whisper) yang sudah ada di `produksi-video-klinik`.
- Footage iPhone HDR diubah ke SDR dulu (aturan UPG 7 Des 2026).
- `KIT-CLAUDE.md`/`KIT-AGENTS.md` = instruksi asli kit, hanya rujukan; aturan repo ini yang menang.
