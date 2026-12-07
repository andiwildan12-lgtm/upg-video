# Catatan produksi (di luar rancangan yang di-ACC)
- 7 Des 2026: Dir menyatakan wajah pasien boleh tampil (pasien sudah izin) → mosaik dilepas.
- 7 Des 2026: kredit ElevenLabs habis. Dir: "Lanjut coba, suara gratis open source"; "nggak ada masalah mau laki-laki perempuan". Suara pengganti: Piper TTS (MIT) suara id_ID news_tts (perempuan), kalimat persis naskah V2, tempo 1,08x. Durasi adegan disesuaikan dengan panjang suara (perbaikan teknis).
- Lisensi data suara Piper id_ID news_tts tidak tertulis jelas di kartu modelnya ("See URL"); untuk iklan berbayar, sebaiknya diganti suara ElevenLabs/rekaman sendiri saat kredit tersedia.
- Ejaan fonetis khusus input suara Piper (teks layar tetap resmi): 'U P G Dental Ker', 'Breket', 'cet wotsap' (lihat src/baris-piper.txt). Piper: length-scale 0.9, atempo 1.08.
- 7 Des 2026 (V3, ACC Dir "acc"): narasi Rocky V3 (`audio/narasi-rocky-v3.mp3`, 38,3 dtk, 698 kredit). Baris 8 hanya ±5 dtk untuk 4 kasus, jadi narasi diberi **jeda 3,2 dtk** setelah "Ini progres pasien behel kami di U-pege." (pasien 2–3 tampil tanpa suara), lalu "Gigitan terbuka pun kini lebih rapi!" jatuh tepat di kartu gigitan terbuka. Perbaikan teknis waktu, kata naskah tidak diubah.
- Teks layar adegan 9 dipecah dua kalimat bergantian (aturan subtitle S1 satu kalimat), isi sama dengan papan.
- File: `papan/overlay-v3.html`, `src/render_overlay.py`, `src/potong-v3.sh`, `src/rakit-v3.py`. Hasil `out/iklan-behel-reels-hertasning-V3.mp4` 42,2 dtk, verify LULUS (-14,25 LUFS, TP -1,43), warna bt709.
