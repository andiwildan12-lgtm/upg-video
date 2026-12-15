# Resep teknis (dari testimoni Tika V15, 15 Des 2026)

Proyek contoh: testimoni bleaching Tika (UPG, V15). Skrip dan footage-nya tersimpan di Mac Dir, tidak di repo: skrip gambar `render_v15.py` dan skrip suara `suara_v15.py`. Bila perlu, minta Dir mengirim keduanya. Tanpa skrip itu, resep di bawah sudah cukup untuk membuat ulang.

## Lingkungan
- Python per proyek (venv) dengan opencv-python, mediapipe, Pillow, numpy (gambar) serta soundfile dan demucs (audio).
- Model masker orang: `selfie_multiclass_256x256.tflite` dari MediaPipe. masks[0] = latar, jadi orang = 1 - masks[0]; masks[3] = wajah.
- Transkrip: skrip `transcribe.py` milik skill `ghost-editor` (Whisper lokal, `--lang id`).
- Pemisahan suara referensi: `python -m demucs -n htdemucs`, lalu ukur tiap bagian dengan filter `ebur128` ffmpeg.
- Efek suara: pustaka `ghost-editor` (unduh dengan `--licensed-only`). Yang sudah terbukti cocok (Mixkit): whoosh-3, cinematic-rumble-riser, cinematic-heartbeat, typing-1.
- Footage DJI: ambil `-map 0:v:0` (stream kedua adalah proxy kosong). Sumber sudah SDR bt709.

## Teknik gambar
- Kamera digital: crop lewat `cv2.warpAffine` dengan pusat wajah. Wajah diletakkan di ±42% tinggi frame supaya ada ruang di atas kepala.
- Kata di belakang kepala: gambar blok ke lapisan "belakang", lalu tempel orang (masker) di atasnya. Posisi blok dihitung sekali per blok dari puncak kepala, supaya tidak bergoyang.
- Hitam-putih hanya latar: simpan `warna = img` sebelum diabu-abukan, lalu orang ditempel dari `warna`.
- Efek takut: vignette gelap dari tepi yang berdenyut mengikuti waktu detak jantung, dan kata bergetar ±4 px. Kamera tetap diam.
- Zoom kilat 0,3 dtk dengan blur gerak 5 sampel. Whip: blur horizontal + geser 0,12 dtk.
- Penutup organik UPG: sapuan oranye 0,4 dtk terakhir isi, lalu kartu 3 dtk (logo putih 640 px di y 560, kalimat di y 840, tombol putih di y 1110).

## Teknik audio
- Ducking musik: deteksi bicara dari RMS 50 ms suara (> -38 dBFS). Musik turun 6 dB saat bicara dan naik pelan saat jeda.
- Musik berhenti 1,2 dtk sebelum titik balik, diisi riser lembut, lalu masuk lagi.
- Whoosh: buang awalan panjang (mulai 0,25 dtk sebelum puncak) supaya tidak menimpa ucapan.
- Gabung: `aresample=async=1:first_pts=0`. Penandaan bt709: `-bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`.
- File ≤ 30 MB: `libx264 -b:v 6M -maxrate 7M -bufsize 12M -preset slow`.

## Kesalahan yang pernah terjadi (jangan diulang)
- Grading meniru referensi menggelapkan wajah (V8-V9).
- Blueprint disusun tanpa membaca aturan brand, sehingga logo, subtitle, kilatan putih, dan jarak bunyi salah (V8).
- Satu kata subtitle putih + bayangan (gaya referensi) bertentangan dengan S1 UPG.
- Bunyi di setiap kata atau setiap zoom terasa mengganggu (V4).
- Goyang kamera dinilai "annoying" (V4-V5).
- Ketikan diatur dari puncak sehingga lebih pelan dari musik (V14).
