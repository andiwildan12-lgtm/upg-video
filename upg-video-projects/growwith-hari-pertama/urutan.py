# V2 (revisi Dwi 14 Des 2026): tiap orang dibuka dengan host bertanya (gambar lebar), jawaban pertama zoom ke narasumber,
# "Kenapa?" zoom ke host, jawaban kedua memakai format V1 (dada ke atas + efek). q0-q1 = pertanyaan host, k = "Kenapa?",
# b = jawaban kedua mulai, hx/hy = wajah host di frame 1080x1920. Jeda diam antara pertanyaan dan jawaban dibuang.
# V3 (revisi Dwi 14 Des 2026): zoom halus (scale+crop, 0,5 dtk) + SFX whoosh tiap zoom; urutan 0619 <-> 0580 ditukar; 0615 juga dibuka host bertanya.
# ACC B (Dwi 14 Des 2026): host bertanya (gambar lebar) hanya di orang #1 (tanya=True); #2-#8 mulai dari jawaban, lebar lalu zoom ke narasumber.
# Rancangan V1 (14 Des 2026, untuk Dwi). Waktu dalam detik klip asli, dari Whisper + energi suara per 0,1 dtk.
# a/end = potongan dipakai (pertanyaan penanya dibuang, mulai dari jawaban); subs = (mulai, selesai, teks) subtitle;
# fx, fy = titik wajah penjawab di frame 1080x1920; gambar dipotong ke dada ke atas (KROP x) mengikuti wajah.
# efek = sentuhan per orang (dijalankan mulai detik 'ef' klip asli).
KROP = 1.6
URUTAN = [
 dict(f='IMG_0566.MOV', tanya=True, q0=0.80, q1=3.25, k=5.00, b=6.10, hx=327, hy=960, tempat='UPG', a=3.70, end=9.90, fx=760, fy=950, ef=8.45, efek='sorot',
      subs=[(3.70, 5.00, 'Ketemu banyak orang.'), (5.00, 6.10, 'Kenapa?'), (6.10, 8.45, 'Karena aku orangnya introvert.'), (8.45, 9.90, 'Introvert?')]),
 dict(f='IMG_0576.MOV', q0=0.20, q1=3.50, k=None, b=None, hx=230, hy=897, tempat='UPG', a=4.40, end=6.40, fx=675, fy=930, ef=None, efek=None,
      subs=[(4.40, 6.40, 'Adaptasi sama lingkungan baru.')]),
 dict(f='IMG_0561.MOV', q0=0.30, q1=2.75, k=4.15, b=5.10, hx=365, hy=834, tempat='UPG', a=3.10, end=7.10, fx=790, fy=910, ef=6.30, efek='jauh',
      subs=[(3.10, 4.15, 'Takut telat.'), (4.15, 5.10, 'Kenapa?'), (5.10, 7.10, 'Karena jauh rumahku.')]),
 dict(f='IMG_0580.MOV', q0=0.60, q1=3.55, k=5.85, b=6.80, hx=808, hy=753, tempat='UPG', a=4.40, end=9.98, fx=290, fy=710, ef=8.30, efek='panik',
      subs=[(4.40, 5.85, 'Tidak ada ji.'), (5.85, 6.80, 'Kenapa?'), (6.80, 9.98, 'Karena alatnya yang panik.')]),
 dict(f='IMG_0615.MOV', tanya=True, q0=0.20, q1=3.15, k=5.60, b=6.60, hx=306, hy=943, tempat='Ruma', a=4.10, end=8.10, fx=730, fy=915, ef=7.75, efek='dramatis',
      subs=[(4.10, 5.60, 'Bingung mau bikin apa.'), (5.60, 6.60, 'Kenapa?'), (6.60, 8.10, 'Karena saya cewek, bingung.')]),
 dict(f='IMG_0610.MOV', q0=0.70, q1=3.25, k=4.70, b=5.75, hx=715, hy=880, tempat='Ruma', a=3.60, end=8.10, fx=380, fy=890, ef=5.80, efek='enjoy',
      subs=[(3.60, 4.70, 'Tidak ada.'), (4.70, 5.75, 'Kenapa?'), (5.75, 8.10, 'Karena saya enjoy dengan pekerjaan ini.')]),
 dict(f='IMG_0619.MOV', q0=0.40, q1=3.45, k=5.30, b=6.05, hx=911, hy=865, tempat='Ruma', a=3.70, end=7.60, fx=310, fy=865, ef=6.80, efek='pusing',
      subs=[(3.70, 5.30, 'Kalau lagi banyak antrian.'), (5.30, 6.05, 'Kenapa?'), (6.05, 7.60, 'Bikin pusing.')]),
 dict(f='IMG_0597.MOV', q0=0.60, q1=3.45, k=4.70, b=5.75, hx=774, hy=964, tempat='Ruma', a=3.70, end=7.74, fx=185, fy=975, ef=5.75, efek='tidur',
      subs=[(3.70, 4.70, 'Takut telat.'), (4.70, 5.75, 'Kenapa?'), (5.75, 7.74, 'Karena saya suka tidur.')]),
]
# Tambahan durasi dari efek (gambar beku / diperlambat), detik
TAMBAH = {'sorot': 1.0, 'jauh': 0.9, 'pusing': 0.8, 'dramatis': 1.2, 'enjoy': 0.6, 'panik': 0.0, 'tidur': 2.0}
TUTUP = 2.0
def dur(o): return (o['q1'] - o['q0'] if o.get('tanya') else 0) + o['end'] - o['a'] + TAMBAH.get(o['efek'], 0)
