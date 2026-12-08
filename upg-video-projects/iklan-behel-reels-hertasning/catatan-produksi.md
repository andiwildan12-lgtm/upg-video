# Catatan produksi (di luar rancangan yang di-ACC)
- 7 Des 2026: Dir menyatakan wajah pasien boleh tampil (pasien sudah izin) → mosaik dilepas.
- 7 Des 2026: kredit ElevenLabs habis. Dir: "Lanjut coba, suara gratis open source"; "nggak ada masalah mau laki-laki perempuan". Suara pengganti: Piper TTS (MIT) suara id_ID news_tts (perempuan), kalimat persis naskah V2, tempo 1,08x. Durasi adegan disesuaikan dengan panjang suara (perbaikan teknis).
- Lisensi data suara Piper id_ID news_tts tidak tertulis jelas di kartu modelnya ("See URL"); untuk iklan berbayar, sebaiknya diganti suara ElevenLabs/rekaman sendiri saat kredit tersedia.
- Ejaan fonetis khusus input suara Piper (teks layar tetap resmi): 'U P G Dental Ker', 'Breket', 'cet wotsap' (lihat src/baris-piper.txt). Piper: length-scale 0.9, atempo 1.08.
- 7 Des 2026 (V3, ACC Dir "acc"): narasi Rocky V3 (`audio/narasi-rocky-v3.mp3`, 38,3 dtk, 698 kredit). Baris 8 hanya ±5 dtk untuk 4 kasus, jadi narasi diberi **jeda 3,2 dtk** setelah "Ini progres pasien behel kami di U-pege." (pasien 2–3 tampil tanpa suara), lalu "Gigitan terbuka pun kini lebih rapi!" jatuh tepat di kartu gigitan terbuka. Perbaikan teknis waktu, kata naskah tidak diubah.
- Teks layar adegan 9 dipecah dua kalimat bergantian (aturan subtitle S1 satu kalimat), isi sama dengan papan.
- File: `papan/overlay-v3.html`, `src/render_overlay.py`, `src/potong-v3.sh`, `src/rakit-v3.py`. Hasil `out/iklan-behel-reels-hertasning-V3.mp4` 42,2 dtk, verify LULUS (-14,25 LUFS, TP -1,43), warna bt709.
- 7 Des 2026 (V4, ACC Dir "Coba render dulu, bisa cek."): narasi Rocky direkam ulang dengan ejaan **Uu-pe-ge** (`audio/narasi-rocky-v4-uupege.mp3`, 38,2 dtk, 705 kredit). Waktu adegan disesuaikan ke stempel waktu narasi baru (potong 30,51 dtk, jeda 3,2 dtk). Adegan 3 = 3487 close-up pemeriksaan; adegan 5 = 3498 dipotong dari bahu ke bawah (crop 585x1040 di 305,880; tanpa blur, wajah/masker dokter tidak masuk bingkai, dicek tiap 0,5 dtk). Kartu adegan 9: "KLINIK GIGI UPG DENTAL". Hasil `out/iklan-behel-reels-hertasning-V4.mp4` 42,1 dtk, verify LULUS (-14,31 LUFS, TP -1,31), bt709.
- 8 Des 2026 (V5, ACC Dir "Gas"): hanya ejaan narasi diganti **Uupe-ge** (keputusan Dir 8 Des). Narasi Rocky direkam ulang satu kali (`audio/narasi-rocky-v5-uupege.mp3`, 37,96 dtk, 702 kredit). Durasi adegan digeser ke stempel waktu baru (DUR 5.68/3.61/4.63/4.98/2.39/2.54/5.86/8.49/6.03; potong 30,18 dtk, jeda 3,2 dtk); subtitle adegan 8 (2,57 / 5,95, kartu gigitan terbuka 5,78) dan 9 (2,22 / 2,26). Gambar, teks, label, crop adegan 5 sama dengan V4. Hasil `out/iklan-behel-reels-hertasning-V5.mp4` 41,8 dtk, verify LULUS (-13,86 LUFS, TP -1,37), cek bingkai: wajah dokter tidak tampil, subtitle jatuh tepat di kalimatnya.

## Sisa pekerjaan untuk tim (arahan Dir 8 Des 2026: "nanti tim yang bikin")
Video final: V5 (`out/iklan-behel-reels-hertasning-V5.mp4`, render ulang dengan `src/potong-v3.sh` + `src/render_overlay.py` + `src/rakit-v3.py`).
- [ ] Izin tertulis 4 pasien (P10, P11, P12, kasus gigitan terbuka) dipastikan sebelum tayang.
- [ ] Sampul Reels/TikTok (gaya baku UPG, `upg-video/references/thumbnail.md`).
- [ ] Teks iklan Meta (2–3 versi), caption + hashtag IG & TikTok (gaya hook per akun).
- [ ] Opsional: pembuka alternatif untuk uji A/B, carousel 4 kasus, versi UPG Antang (WA/label/suara Antang).
