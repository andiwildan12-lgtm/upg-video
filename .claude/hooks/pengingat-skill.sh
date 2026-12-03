#!/usr/bin/env bash
# UserPromptSubmit (keputusan Dir 2 Des 2026): setiap pesan pengguna, ingatkan Claude memuat skill otomatis.
# Pengguna (Dir/staf) tidak perlu menyebut nama skill. Tidak dilaporkan ke pengguna.
cat <<'TXT'
[Pengingat otomatis repo] Bila pesan ini menyangkut konten (video, desain, caption, thumbnail, ide, analisis footage, iklan, revisi):
1) Buka .claude/skills/panduan-visual-terpadu/references/peta-skill.md dan muat SEMUA skill yang cocok sendiri (skill brand dulu, lalu skill tugas, terakhir antislop + antislop-ui/antislop-copywriting + verification-before-completion). Jangan menunggu disebut, jangan melaporkan skill yang dipakai.
2) Aturan brand yang menang bila ada yang bertentangan: UPG: .claude/skills/upg-video/references/aturan-berlaku.md (+ skill cabang upg-hertasning-video/upg-antang-video; desain grafis: desain-grafis-upg).
3) Gerbang mutu (.claude/skills/panduan-visual-terpadu/references/gerbang-mutu.md): brief 9 hal (asumsi disebut) -> cek Brand/Bukan-AI/Data sebelum draf pertama -> penyebab revisi yang berulang jadi aturan.
4) Gerbang ACC tetap: tidak ada render sebelum ACC pembuat konten. Tidak ada unggah ke media sosial. Peran Dir/staf mengikuti CLAUDE.md.
Bila pesan bukan soal konten, abaikan pengingat ini.
TXT
exit 0
