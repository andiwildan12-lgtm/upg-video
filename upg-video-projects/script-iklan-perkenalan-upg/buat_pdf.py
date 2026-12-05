"""Dokumen brief produksi: Script Iklan Perkenalan UPG Dental Care (permintaan Dwi, 5 Des 2026). ReportLab, A4 portrait.
Pakai: python3 buat_pdf.py  ->  Script_Iklan_Perkenalan_UPG_Dental_Care.pdf"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as cv

pdfmetrics.registerFont(TTFont('S', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('SB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('S', normal='S', bold='SB', italic='S', boldItalic='SB')

INK = colors.HexColor('#111111'); GREY = colors.HexColor('#6B6B6B'); LINE = colors.HexColor('#9A9A9A')
HEAD = colors.HexColor('#E6E6E6'); SOFT = colors.HexColor('#F5F5F5')
W, H = A4; M = 18 * mm; CW = W - 2 * M

st = lambda n, **k: ParagraphStyle(n, fontName=k.pop('f', 'S'), textColor=k.pop('c', INK), **k)
TITLE = st('t', f='SB', fontSize=19, leading=24)
SUBT = st('st', fontSize=11.5, leading=15, c=GREY)
H2 = st('h2', f='SB', fontSize=12, leading=16, spaceBefore=4, spaceAfter=6)
BODY = st('b', fontSize=9, leading=13)
SMALL = st('s', fontSize=8.3, leading=11.6)
SMALLB = st('sb', f='SB', fontSize=8.3, leading=11.6)
TH = st('th', f='SB', fontSize=8.6, leading=11.5)
NOTE = st('n', fontSize=7.8, leading=10.8, c=GREY)

def P(t, s=SMALL): return Paragraph(t, s)
def bullets(items, s=SMALL): return Paragraph('<br/>'.join('•&nbsp;&nbsp;' + i for i in items), s)
GRID = [('GRID', (0, 0), (-1, -1), 0.5, LINE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]

def section(title): return [Spacer(1, 7 * mm), Paragraph(title, H2)]
def blok(title, *f): return [Spacer(1, 7 * mm), KeepTogether([Paragraph(title, H2), *f])]

story = []
story += [Paragraph('SCRIPT IKLAN PERKENALAN UPG DENTAL CARE', TITLE), Spacer(1, 2),
          Paragraph('Brand Introduction &amp; Patient Journey', SUBT), Spacer(1, 4 * mm)]
rule = Table([['']], colWidths=[CW], rowHeights=[2]); rule.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, -1), 1.4, INK)]))
story += [rule, Spacer(1, 2 * mm),
          P('Dokumen brief produksi · Disusun 5 Desember 2026 · Versi 2 (draf untuk tim Marketing)', NOTE)]

# A. Informasi umum
story += section('A. INFORMASI UMUM')
info = [('Nama Brand', 'UPG Dental Care'),
        ('Tujuan', 'Brand Awareness dan memperkenalkan fasilitas, layanan, serta pengalaman pasien.'),
        ('Konsep', '<b>More Than Just Dental Care</b> – Patient Journey'),
        ('Format Video', '9:16 (Instagram Reels, Story, dan Feed)'),
        ('Estimasi Durasi', '±90 detik'),
        ('Jenis Naskah', 'Promotional / Brand Introduction dengan Voice Over'),
        ('Talent', 'Pasien, Front Office, Admin Rekam Medis (ARM), dokter gigi, dan staf klinik'),
        ('Creator &amp; Editor', 'Marketing Team')]
t = Table([[P(a, SMALLB), P(b)] for a, b in info], colWidths=[42 * mm, CW - 42 * mm])
t.setStyle(TableStyle(GRID + [('BACKGROUND', (0, 0), (0, -1), HEAD)])); story.append(t)

# B. Keterangan dokumen
story += section('B. KETERANGAN DOKUMEN')
story.append(P('Storyboard pada bagian C memakai empat komponen utama berikut.', BODY)); story.append(Spacer(1, 3 * mm))
ket = [('1. Scene / Durasi', 'Urutan adegan dan estimasi waktu.'),
       ('2. Narasi (VO)', 'Kalimat yang dibacakan oleh voice over.'),
       ('3. Teks Layar', 'Tulisan yang muncul dalam video dan tidak dibacakan.'),
       ('4. Visual / Arahan Footage', 'Detail adegan dan instruksi pengambilan gambar untuk videografer.')]
t = Table([[P('Komponen', TH), P('Keterangan', TH)]] + [[P(a, SMALLB), P(b)] for a, b in ket], colWidths=[52 * mm, CW - 52 * mm])
t.setStyle(TableStyle(GRID + [('BACKGROUND', (0, 0), (-1, 0), HEAD)])); story.append(t)

# C. Storyboard
story += section('C. STORYBOARD DAN SCRIPT VIDEO')
S = [
 ('SCENE 1', 'THE ARRIVAL', '0–7 detik',
  '“Perjalanan menuju senyum yang lebih sehat, dimulai dari pengalaman yang menyenangkan. Selamat datang di UPG Dental Care.”',
  ['WELCOME TO UPG DENTAL CARE'],
  ['Establishing shot gedung UPG Dental Care dari luar.', 'Kamera bergerak mendekati pintu masuk.', 'Staf membukakan pintu untuk pasien.'], None),
 ('SCENE 2', 'A WARM WELCOME', '7–14 detik',
  '“Sejak pertama kali melangkah masuk, kamu akan disambut dengan hangat dan dibantu oleh tim kami untuk memulai kunjunganmu.”',
  ['A WARM WELCOME, EVERY TIME'],
  ['Pasien masuk dan disambut staf.', 'Staf mengarahkan pasien untuk menggunakan sandal yang disediakan.', 'Interaksi ramah antara staf dan pasien.'], None),
 ('SCENE 3', 'REGISTRATION', '14–21 detik',
  '“Tim Front Office kami siap membantu proses pendaftaran dan memastikan setiap kebutuhan administrasimu terlayani dengan baik.”',
  ['EASY &amp; FRIENDLY REGISTRATION'],
  ['Pasien menuju Front Office.', 'Staf membantu proses pendaftaran.', 'Tampilkan interaksi dan proses administrasi.'], None),
 ('SCENE 4', 'COMFORTABLE WAITING ROOM', '21–35 detik',
  '“Sambil menunggu giliran, kamu bisa menikmati ruang tunggu yang nyaman dan menenangkan. Tersedia juga camilan dan minuman gratis, serta berbagai pilihan buku yang bisa menemani waktu menunggumu.”',
  ['COMFORTABLE WAITING AREA', 'Complimentary Snacks &amp; Drinks', 'Books to Enjoy'],
  ['Pasien diarahkan ke ruang tunggu.', 'Detail kursi tunggu yang nyaman.', 'Footage camilan dan minuman.', 'Pengunjung mengambil buku dan membacanya.'], None),
 ('SCENE 5', 'MORE FACILITIES', '35–42 detik',
  '“Untuk menunjang kenyamanan selama berkunjung, kami juga menyediakan mushola yang nyaman dan fasilitas toilet yang bersih.”',
  ['THOUGHTFUL FACILITIES FOR YOU'],
  ['Panning area mushola.', 'Detail perlengkapan ibadah.', 'Footage toilet yang bersih dan tertata.'], None),
 ('SCENE 6', 'PERSONAL ASSISTANCE', '42–53 detik',
  '“Setelah itu, Admin Rekam Medis kami akan mengarahkan dan menemanimu menuju lantai dua. Di sini, kamu bisa menunggu dengan lebih nyaman di area lounge yang tenang, ditemani oleh tim kami.”',
  ['PERSONALIZED PATIENT ASSISTANCE'],
  ['ARM menghampiri pasien.', 'ARM mengarahkan dan mengantar pasien menuju lantai dua.', 'Pasien duduk di sofa ruang tunggu lantai dua.', 'Tampilkan ARM menemani pasien.'], None),
 ('SCENE 7', 'DENTAL FACILITIES', '53–63 detik',
  '“UPG Dental Care memiliki tiga dental unit untuk mendukung alur pelayanan yang lebih efisien, sehingga kamu bisa mendapatkan penanganan dengan lebih lancar.”',
  ['3 DENTAL UNITS', 'Efficient Patient Flow'],
  ['ARM mengantar pasien menuju ruang dental.', 'Wide shot ketiga dental unit.', 'Detail kursi dental dan peralatan medis.'],
  'Catatan: Penyebutan tiga dental unit menjelaskan fasilitas yang mendukung efisiensi alur pelayanan, bukan jaminan bahwa pasien tidak akan mengantre.'),
 ('SCENE 8', 'PROFESSIONAL DENTAL CARE', '63–78 detik',
  '“Di ruang perawatan, kamu akan mendapatkan konsultasi dan penanganan langsung dari dokter gigi kami. Didukung peralatan medis yang memadai, fasilitas yang lengkap, serta komunikasi yang ramah, kami berupaya memberikan pengalaman perawatan yang nyaman di setiap kunjungan.”',
  ['PROFESSIONAL DENTAL CARE', 'Modern Dental Equipment', 'Friendly &amp; Communicative Team'],
  ['Dokter menyambut pasien.', 'Dokter melakukan konsultasi.', 'Footage proses pemeriksaan dan perawatan.', 'Detail peralatan medis.', 'Interaksi dokter yang komunikatif dan ramah.'], None),
 ('SCENE 9', 'CLOSING &amp; CTA', '78–90 detik',
  '“Karena bagi kami, kunjunganmu bukan sekadar tentang perawatan gigi, tetapi tentang pengalaman dan kenyamanan yang ingin selalu kami hadirkan. Jadi, tunggu apa lagi? Yuk, kunjungi UPG Dental Care. Kami siap menyambutmu hari ini dan di kunjungan-kunjungan berikutnya.”',
  ['YOUR SMILE, OUR PRIORITY.', 'More than just dental care.', 'See You at UPG Dental Care!'],
  ['Montage singkat seluruh fasilitas dan pelayanan.', 'Dokter dan staf tersenyum ke kamera.', 'Akhiri dengan logo UPG Dental Care.', 'Tampilkan informasi kontak dan alamat klinik.'], None)]
cw = [27 * mm, 50 * mm, 40 * mm]; cw.append(CW - sum(cw))
rows = [[P('Scene / Durasi', TH), P('Narasi (VO)', TH), P('Teks Layar', TH), P('Visual / Arahan Footage', TH)]]
for no, nm, dur, vo, txt, vis, note in S:
    sc = Paragraph(f'<b>{no}</b><br/>{nm}<br/><font color="#6B6B6B">{dur}</font>', SMALL)
    tx = Paragraph('<br/>'.join(f'<b>{x}</b>' if i == 0 else x for i, x in enumerate(txt)), SMALL)
    vi = [bullets(vis)]
    if note: vi = Table([[bullets(vis)], [P(note, NOTE)]], colWidths=[cw[3] - 12],
                         style=[('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                                ('TOPPADDING', (0, 1), (-1, 1), 5), ('LINEABOVE', (0, 1), (-1, 1), 0.4, LINE)])
    else: vi = bullets(vis)
    rows.append([sc, P(vo), tx, vi])
t = Table(rows, colWidths=cw, repeatRows=1, splitByRow=1)
t.setStyle(TableStyle(GRID + [('BACKGROUND', (0, 0), (-1, 0), HEAD)] +
                      [('BACKGROUND', (0, r), (0, r), SOFT) for r in range(1, len(rows))]))
story.append(t)

# D. Kebutuhan produksi
keb = [('1. Talent', 'Pasien, Front Office, ARM, dokter gigi, dan staf klinik. Tampilkan interaksi natural dan ramah.'),
       ('2. Voice Over', 'Narasi sesuai script dengan suara hangat, ramah, dan profesional.'),
       ('3. Sound', 'Soft instrumental dan sound effect seperlunya. Musik modern, warm, dan uplifting.'),
       ('4. Footage', 'Eksterior, area penerimaan, ruang tunggu, fasilitas, mushola, toilet, lantai dua, dental unit, serta proses konsultasi dan perawatan.')]
t = Table([[P('Kategori', TH), P('Kebutuhan', TH)]] + [[P(a, SMALLB), P(b)] for a, b in keb], colWidths=[40 * mm, CW - 40 * mm], repeatRows=1)
t.setStyle(TableStyle(GRID + [('BACKGROUND', (0, 0), (-1, 0), HEAD)])); story += blok('D. KEBUTUHAN PRODUKSI', t)

# E. Arahan editing
ed = [('Visual', 'Cinematic, clean, warm, dan premium.'),
      ('Camera movement', 'Tracking shot mengikuti perjalanan pasien, slow pan untuk fasilitas, serta detail shot.'),
      ('Transisi', 'Smooth transition, match cut, dan whip pan seperlunya.'),
      ('Color grading', 'Warm neutral, soft, konsisten dengan identitas visual UPG Dental Care.'),
      ('Subtitle', 'Tampilkan narasi dalam frasa pendek agar mudah dibaca.'),
      ('Audio', 'Voice over harus terdengar jelas di atas musik latar.')]
t = Table([[P('Aspek', TH), P('Arahan', TH)]] + [[P(a, SMALLB), P(b)] for a, b in ed], colWidths=[40 * mm, CW - 40 * mm], repeatRows=1)
t.setStyle(TableStyle(GRID + [('BACKGROUND', (0, 0), (-1, 0), HEAD)])); story += blok('E. ARAHAN EDITING', t)

# F. Catatan produksi
cat = ['Pastikan alur perjalanan pasien direkam secara berurutan agar cerita terasa natural.',
       'Ambil footage fasilitas dalam kondisi rapi, bersih, dan siap digunakan.',
       'Utamakan ekspresi serta interaksi staf yang hangat dan natural.',
       'Pastikan pasien/talent telah memberikan persetujuan untuk pengambilan dan penggunaan gambar.',
       'Hindari menampilkan informasi pribadi pasien pada layar komputer, formulir, atau dokumen rekam medis.',
       'Pastikan seluruh klaim fasilitas sesuai kondisi operasional klinik.']
t = Table([[bullets(cat, BODY)]], colWidths=[CW]); t.setStyle(TableStyle(GRID + [('LEFTPADDING', (0, 0), (-1, -1), 9), ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 9)]))
story += blok('F. CATATAN PRODUKSI', t)

# G. Catatan kepatuhan brand
story += section('G. CATATAN KESESUAIAN ATURAN BRAND UPG (perlu dicek sebelum syuting)')
story.append(P('Butir berikut dicocokkan dengan aturan resmi UPG Dental Care. Keputusan tim Marketing dicatat; butir bertanda “perlu persetujuan/konfirmasi Dir” diselesaikan sebelum video tayang.', BODY))
story.append(Spacer(1, 3 * mm))
kp = [('Cabang', 'Untuk brand <b>UPG Dental Care</b> (keterangan Dwi, 5 Des 2026). Lokasi syuting (gedung, lounge lantai dua, mushola) dan kontak di penutup mengikuti satu lokasi yang direkam; WA dan alamat diambil dari data resmi cabang tersebut, tidak dicampur dengan Ruma Dental. <b>Perlu konfirmasi Dir</b>: lokasi syuting dan kontak yang ditampilkan.'),
      ('Scene 4 · Camilan', 'Tetap dipakai: video ini iklan, dan menurut Dwi penyebutan camilan tidak masalah. Aturan resmi UPG saat ini: camilan <b>tidak disebut di iklan</b>, jadi <b>perlu persetujuan Dir</b> sebelum tayang.'),
      ('Scene 7 · 3 dental unit', 'Tiga dental unit tetap disebut (keterangan Dwi, 5 Des 2026). Kalimat “tidak perlu menunggu terlalu lama” diperhalus menjadi “sehingga kamu bisa mendapatkan penanganan dengan lebih lancar”, agar tidak terbaca sebagai janji tanpa antre.'),
      ('Scene 8–9 · Wajah dokter', 'Tetap dipakai: wajah dokter boleh terlihat (keterangan Dwi). Aturan resmi UPG saat ini: iklan/promo <b>tanpa wajah dokter</b> sampai Dir menyatakan lain, jadi <b>perlu persetujuan Dir</b>. Bila tidak disetujui: dokter dari belakang/samping, fokus tangan dan interaksi.'),
      ('Musik', 'Iklan boleh memakai musik, tetapi musik dari Dir dan berlisensi jelas.'),
      ('Pasien', 'Wajah pasien tampil hanya dengan izin; layar komputer dan dokumen rekam medis tidak boleh terbaca.')]

t = Table([[P('Butir', TH), P('Catatan', TH)]] + [[P(a, SMALLB), P(b)] for a, b in kp], colWidths=[40 * mm, CW - 40 * mm], repeatRows=1)
t.setStyle(TableStyle(GRID + [('BACKGROUND', (0, 0), (-1, 0), HEAD)])); story.append(t)

class NumCanvas(cv.Canvas):
    def __init__(s, *a, **k): super().__init__(*a, **k); s._pg = []
    def showPage(s): s._pg.append(dict(s.__dict__)); s._startPage()
    def save(s):
        n = len(s._pg)
        for d in s._pg: s.__dict__.update(d); s.foot(n); super().showPage()
        super().save()
    def foot(s, n):
        s.setStrokeColor(LINE); s.setLineWidth(0.5); s.line(M, 13 * mm, W - M, 13 * mm)
        s.setFont('SB', 7.5); s.setFillColor(INK); s.drawString(M, 9 * mm, 'UPG Dental Care')
        s.setFont('S', 7.5); s.setFillColor(GREY); s.drawString(M + 24 * mm, 9 * mm, '·  Script Iklan Perkenalan – Brand Introduction & Patient Journey')
        s.drawRightString(W - M, 9 * mm, f'Halaman {s._pageNumber} dari {n}')

doc = BaseDocTemplate('Script_Iklan_Perkenalan_UPG_Dental_Care.pdf', pagesize=A4, leftMargin=M, rightMargin=M, topMargin=16 * mm, bottomMargin=20 * mm,
                      title='Script Iklan Perkenalan UPG Dental Care', author='Marketing Team UPG Dental Care', subject='Brand Introduction & Patient Journey')
doc.addPageTemplates([PageTemplate('p', [Frame(M, 20 * mm, CW, H - 36 * mm, id='f', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)])])
doc.build(story, canvasmaker=NumCanvas)
print('ok')
