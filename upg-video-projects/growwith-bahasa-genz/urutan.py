# V5: revisi Dwi 12 Des 2026: SFX transisi dihapus; efek baru #5 Izza (rekaman diputar ulang) dan #6 Meuthia (sedih -> ka-ching).
# V4: revisi Dwi 12 Des 2026 (setelah V3): transisi gelap + SFX kentut antar-video, kepala besar host di #1, gambar beku + SFX di #2-#4.
# V3: revisi Dwi 12 Des 2026 (setelah V2).
# a = mulai klip tepat saat host mulai bicara (tanpa jeda awal); k = saat host mengucapkan kata kunci (blok orange muncul);
# s1-e1 = jawaban dokter: slow motion (SLOW x) + zoom pelan ke wajah dokter (fx, fy); e1-end = tawa sampai akhir klip, kecepatan normal.
# cx = posisi label nama (mengikuti posisi drg.). Waktu dalam detik klip asli (dari Whisper + energi suara).
SLOW = 0.6   # kecepatan saat jawaban (0,6 x = lebih lambat), suara ikut diperlambat
ZOOM = 1.4   # perbesaran akhir saat jawaban
URUTAN = [
 dict(f='IMG_0720.MOV', a=0.80, k=2.40, s1=3.50, e1=5.25, end=7.92, fx=270, fy=780,  cx=225, q='"bisa diem gak"?', label='<b>drg. Firdha</b> · UPG Dental Care', sub='"Aku bius ya."'),
 dict(f='IMG_0584.MOV', a=0.45, k=2.28, s1=3.65, e1=4.80, end=5.09, fx=720, fy=1035, cx=800, q='"orang kaya"?', label='<b>drg. Nabila</b> · UPG Dental Care', sub='"Orang have"'),
 dict(f='IMG_0587.MOV', a=0.80, k=2.85, s1=3.90, e1=4.45, end=4.77, fx=810, fy=855,  cx=810, q='"relate"?', label='<b>drg. Adhila</b> · UPG Dental Care', sub='"Iya lagi"'),
 dict(f='IMG_0598.MOV', a=0.70, k=1.75, s1=2.50, e1=3.90, end=4.04, fx=285, fy=765,  cx=260, q='"keren"?', label='<b>drg. Ainun</b> · Ruma Dental', sub='"Deyymmmm"'),
 dict(f='IMG_0578.MOV', a=0.50, k=2.65, s1=3.65, e1=5.90, end=7.00, fx=780, fy=1050, cx=770, q='"bingung"?', label='<b>drg. Izza</b> · UPG Dental Care', sub='"Zuzur zanggal"'),
 dict(f='IMG_0716.MOV', a=0.50, k=1.70, s1=3.15, e1=4.05, end=9.05, fx=660, fy=990,  cx=780, q='"gak punya duit"?', label='<b>drg. Meuthia</b> · UPG Dental Care', sub='"In this economy?"'),
]
TUTUP = 2.0
XF = 0.4          # transisi gelap (fade ke hitam) antar-video
SFX = 'aset/sfx/' # efek suara buatan ElevenLabs (mirip pustaka CapCut yang disebut Dwi)
SFX_TRANSISI = None  # V5: transisi tanpa efek suara (V4: kentut.mp3)
# Efek per klip, mulai tepat saat jawaban (slow + zoom) selesai:
#  fz = lama gambar beku (puncak zoom) dalam detik; sfx = efek suara; bighead = titik wajah host (detik sejak tawa mulai, x, y) di frame 1080x1920
EFEK = {
 0: dict(fz=0, sfx='seram.mp3', bighead=[(0.0, 770, 1120), (0.3, 790, 1130), (0.6, 870, 1170), (1.2, 880, 1180), (1.8, 860, 1180), (2.1, 850, 1190), (2.4, 820, 1190), (2.7, 810, 1190)]),
 1: dict(fz=1.0, sfx='pukul.mp3'),   # "damage hitting punch"
 2: dict(fz=1.0, sfx='wow.mp3'),     # "wow (enchanted)"
 3: dict(fz=1.0, sfx='rock.mp3'),    # "Rock and roll opening jingle"
 # #5 Izza ("bingung" -> "Zuzur zanggal"): setelah jawaban slow, bunyi piringan berhenti (scratch), gambar diputar mundur cepat
 # (rewind 0,6 dtk), lalu jawaban diputar ulang kecepatan normal dengan zoom lebih dekat (2x) -- "tunggu, barusan dia bilang apa?"
 4: dict(ulang=dict(r=0.6, z=2.0), sfx='scratch.mp3', sfx2='rewind.mp3'),
 # #6 Meuthia ("gak punya duit" -> "In this economy?"): sunyi sesudah jawaban jadi hitam-putih + biola sedih,
 # lalu saat kamera turun ke meja penuh HP: warna kembali + "ka-ching" + zoom hentak ke tumpukan HP, lalu tawa normal.
 5: dict(ekonomi=dict(warna=6.35, z=1.6, zx=630, zy=1880, z_sampai=7.3), sfx='biola.mp3', sfx2='kaching.mp3'),
}
def dur(o, i=None):
    ef = EFEK.get(i, {}) if i is not None else {}
    fz = ef.get('fz', 0); ul = ef['ulang']['r'] + (o['e1'] - o['s1']) if 'ulang' in ef else 0
    return (o['s1'] - o['a']) + (o['e1'] - o['s1']) / SLOW + fz + ul + (o['end'] - o['e1'])
