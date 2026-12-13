# Alat edit video: HyperFrames, ghost-editor, ffmpeg-skill (dipasang 13 Des 2026, keputusan Dir)

Ketiga skill ini sudah diuji Dir di Mac pada video GrowWith "Hari pertama kerja, apa yang bikin panik?" (V1–V4), lalu Dir minta dipasang di repo UPG dan Ruma supaya tim marketing bisa memakainya. **Yang dipasang adalah alatnya, bukan gaya video uji itu.** Gaya baku tiap akun (skill brand, `alur-kerja-konten.md`, panduan visual) tetap menang atas gaya bawaan skill ini.

## Fungsi masing-masing

| Skill | Dipakai untuk | Catatan |
|---|---|---|
| `hyperframes` (+ `hyperframes-cli`, `hyperframes-registry`, `media-use`, `figma`, `slideshow`, `style-sampling`, `reverse-any-video`, `remotion-to-hyperframes`) | Merakit video dari HTML + GSAP: subtitle, kartu nama, zoom ke wajah (punch-in), emoji animasi, kilatan transisi, kartu penutup; render ke MP4 | Jalankan `npx hyperframes <perintah>` lewat `node .claude/skills/hyperframes/scripts/plugin-cli.mjs <perintah>`. Perlu Node 22+, FFmpeg, dan Chrome. `check` wajib bersih sebelum render; pemeriksaannya termasuk teks yang menutupi wajah (`text_over_face`). |
| `ghost-editor` | Rekaman bicara ke kamera: transkrip per kata, pilih take terbaik, potong jeda, deteksi wajah (titik zoom), pustaka efek suara & emoji berlisensi | Skrip Python. Di Mac Apple: `--backend mlx --mlx-model mlx-community/whisper-large-v3-turbo`. Di sesi cloud (Linux) tidak ada mlx: pakai backend faster-whisper. Pustaka diunduh dengan `python3 .claude/skills/ghost-editor/scripts/sfx_fetch.py --licensed-only` dan `emoji_fetch.py`. |
| `ffmpeg-skill` (diperbarui ke 4.40.16) | Potong, gabung, HDR iPhone ke SDR, loudness −14 LUFS (`loudness.py`), cek spesifikasi platform | Sudah ada sejak 7 Des; ini pembaruan versi. |

## Larangan (berlaku untuk semua staf)

1. **Tanpa kunci Gemini/ElevenLabs di ghost-editor.** Fitur B-roll/QA Gemini mengirim frame video ke Google; frame pasien tidak boleh keluar. Abaikan peringatan `GEMINI_API_KEY` dari `doctor.sh`.
2. **Tanpa klip meme hasil rip YouTube** (vine boom, musik "sigma", dll.) di konten yang diunggah. Pustaka selalu diunduh `--licensed-only`. Pengganti dentuman: `cc0-deep-boom` / `cinematic-deep-boom`.
3. **Tanpa unggah otomatis** (Zernio tidak dipasang). Staf yang mengunggah.
4. Aturan musik organik tiap akun tetap berlaku (UPG organik: tanpa musik, suara transisi jarang).
5. Teks dan emoji tidak boleh menutupi wajah; teks di area aman brand (`cek_area_aman.py`).

## Pelajaran dari uji 13 Des 2026 (wajib diterapkan)

- **Zoom "sombong"** (jawaban percaya diri): zoom bertahap 1,25× lalu 1,7× ke wajah, masing-masing dengan satu dentuman, getar ±14 px selama 0,2 dtk, momen hitam-putih + vignette, emoji 😎 di samping kepala. Titik zoom diambil dari deteksi wajah, bukan ditebak.
- **Jangan tutup ucapan.** Dentuman maksimal 0,45–0,7 dtk dengan fade, dan dikecilkan bila jatuh di kata. Musik efek baru masuk setelah kalimat selesai. Ukur dari MP4 jadi: suara orang harus ±10 dB di atas efek/musik, seperti di bagian lain video.
- **Banyak file efek suara diawali hening** (vine boom ±0,15 dtk). Ukur onset-nya lalu isi `data-media-start`, supaya dentuman jatuh tepat di zoom.
- **Potongan klip dibulatkan ke kelipatan frame** (30 fps = 1/30 dtk). Kalau tidak, suara bergeser ±17 ms di klip berikutnya.
- **Blok registry HyperFrames banyak yang dibuat 1920×1080.** Untuk Reels ubah ukurannya ke 1080×1920 (kilatan sempat hanya menutup setengah layar).
- **Adegan jawaban terakhir dibiarkan panjang** sampai reaksi/pose di ujung rekaman (catatan Dir: "biar ada feel-nya").
- Audit dua kali dari MP4 jadi: sinkron (korelasi silang terhadap potongan dasar = 0 ms), loudness −14 LUFS / TP −1, aliran mulai di 0, lembar area aman, dan lembar frame fps 2.

Lisensi: HyperFrames Apache-2.0, ghost-editor MIT (efek suara bawaan CC0, pustaka Mixkit = lisensi gratis Mixkit, emoji Fluent MIT), ffmpeg-skill MIT. Teks lisensi di `.claude/lisensi-skill-eksternal/`.
