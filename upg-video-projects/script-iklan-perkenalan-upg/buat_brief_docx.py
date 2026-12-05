"""Brief Iklan Perkenalan UPG Dental Care (45 detik) dalam format & gaya dokumen
'Brief Konten GrowWith 1-3 (pola Rocketindo)' (permintaan Dwi, 5 Des 2026).
Gaya diambil langsung dari template-brief-growwith.docx (heading, tabel, kutipan, daftar).
Pakai: python3 buat_brief_docx.py  ->  Brief_Iklan_Perkenalan_UPG_Dental_Care_45_detik.docx"""
import copy
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Twips

doc = Document('template-brief-growwith.docx')
body = doc.element.body
for el in list(body):
    if el.tag != qn('w:sectPr'):
        body.remove(el)

# numbering: numId 2 di template = bullet; bikin numId baru per daftar bernomor (abstract 1 = desimal)
numbering = doc.part.numbering_part.element
abs_ids = {}
for n in numbering.findall(qn('w:num')):
    abs_ids[n.get(qn('w:numId'))] = n.find(qn('w:abstractNumId')).get(qn('w:val'))
BULLET = '2'
_next = [max(int(k) for k in abs_ids) + 1]

def new_numbered():
    nid = str(_next[0]); _next[0] += 1
    num = OxmlElement('w:num'); num.set(qn('w:numId'), nid)
    a = OxmlElement('w:abstractNumId'); a.set(qn('w:val'), '1'); num.append(a)
    ov = OxmlElement('w:lvlOverride'); ov.set(qn('w:ilvl'), '0')
    so = OxmlElement('w:startOverride'); so.set(qn('w:val'), '1'); ov.append(so); num.append(ov)
    numbering.append(num)
    return nid

def runs(p, text):
    """**tebal** didukung."""
    parts = text.split('**')
    for i, t in enumerate(parts):
        if t:
            r = p.add_run(t)
            if i % 2: r.bold = True
    return p

def para(text='', style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    return runs(p, text)

def label(text): return para(f'**{text}**')

def lst(items, numbered=False):
    nid = new_numbered() if numbered else BULLET
    for it in items:
        p = para(it, 'List Paragraph')
        pPr = p._p.get_or_add_pPr()
        numPr = OxmlElement('w:numPr')
        il = OxmlElement('w:ilvl'); il.set(qn('w:val'), '0'); numPr.append(il)
        ni = OxmlElement('w:numId'); ni.set(qn('w:val'), nid); numPr.append(ni)
        pPr.append(numPr)

def table(head, rows, widths):
    t = doc.add_table(rows=1 + len(rows), cols=len(head))
    t.style = doc.styles['Table Grid']
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    for ri, row in enumerate([head] + rows):
        tr = t.rows[ri]
        if ri == 0:
            trPr = tr._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); trPr.append(h)
        for ci, val in enumerate(row):
            c = tr.cells[ci]; c.width = Twips(widths[ci])
            lines = val if isinstance(val, list) else [val]
            c.paragraphs[0].text = ''
            runs(c.paragraphs[0], lines[0])
            for ln in lines[1:]:
                runs(c.add_paragraph(), ln)
            if ri == 0:
                shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), 'F2F2F2')
                c._tc.get_or_add_tcPr().append(shd)
    for i, w in enumerate(widths):
        t.columns[i].width = Twips(w)


# ---------------- isi ----------------
para('Brief Iklan Perkenalan UPG Dental Care (45 detik)', 'Heading 1')
para('Dec 5, 2026')
para('Satu video iklan ±45 detik (maksimal 60 detik) yang mengajak penonton mengikuti perjalanan pasien di UPG Dental Care, '
     'dari datang sampai ditangani dokter gigi. Konsepnya **More Than Just Dental Care**: yang ditonjolkan adalah sambutan, '
     'fasilitas, dan pelayanan yang ramah. Tujuannya brand awareness, bukan promo harga.')

table(['No', 'Scene', 'Isi', 'Detik'], [
    ['1', 'The Arrival', 'Pasien datang ke klinik', '0–6'],
    ['2', 'Welcome & Registration', 'Disambut, lalu daftar di Front Office', '6–12'],
    ['3', 'Waiting Room & Facilities', 'Ruang tunggu dan fasilitas', '12–21'],
    ['4', 'Personal Assistance', 'Diantar ARM ke lounge lantai dua', '21–27'],
    ['5', 'Dental Facilities', 'Tiga dental unit', '27–32'],
    ['6', 'Professional Dental Care', 'Ditangani dokter gigi', '32–39'],
    ['7', 'Closing & CTA', 'Penutup dan ajakan berkunjung', '39–45'],
], [780, 3200, 3836, 1542])

para('Pemeran: pasien (talent), Front Office, Admin Rekam Medis (ARM), dokter gigi, dan staf klinik. Format 9:16 untuk '
     'Instagram Reels, Story, dan Feed. Tiga hal masih menunggu Dir sebelum video tayang: lokasi syuting beserta kontak di '
     'penutup, penyebutan camilan, dan wajah dokter (rinciannya di bagian akhir).')

para('Standar teknis (berlaku untuk seluruh video)', 'Heading 2')
para('Satu alur, satu rasa: kamera mengikuti pasien dari pintu masuk sampai kursi dokter, hangat dan tidak terburu-buru.')
label('Rekam')
lst(['Kamera atau HP vertikal 9:16, 1080p, 30 fps. Lap lensa dulu.',
     'Rekam alur pasien berurutan, dari luar gedung sampai ruang perawatan, supaya ceritanya terasa natural.',
     'Gerak kamera: tracking shot mengikuti pasien, slow pan untuk fasilitas, detail shot untuk alat dan ruangan.',
     'Fasilitas direkam dalam keadaan rapi, bersih, siap dipakai, dengan lampu ruangan menyala.',
     'Tiap shot direkam 4–5 detik walau yang dipakai hanya 1,5–2,5 detik, untuk ruang potong.',
     'Utamakan ekspresi dan interaksi staf yang hangat dan natural, bukan pose kaku.',
     'Jangan sampai masuk frame: layar komputer, formulir, atau dokumen rekam medis yang terbaca; alat atau layar rontgen. '
     'Wajah pasien hanya tampil bila pasien sudah memberi izin.',
     'Kirim semua take utuh (jangan dipotong di HP) ke folder Drive footage.'])
label('Tampilan')
lst(['Teks layar memakai Nunito, warna brand UPG: oranye #FA7209, gelap #2A2A2A, krem #FFF7EF.',
     'Logo UPG oranye di kiri atas sepanjang video. Di penutup, logo putih.',
     'Teks layar Bahasa Inggris sesuai naskah, maksimal 2–3 baris per layar.',
     'Subtitle narasi: satu kalimat utuh, putih tebal bergaris tepi gelap, 1–2 kata kunci oranye.',
     'Ganti shot tiap ±1,5–2,5 detik, satu shot terkuat per bagian. Transisi halus; match cut atau whip pan seperlunya.',
     'Color grading warm neutral dan lembut, sama di semua scene.',
     'Area aman 1080×1920: teks penting di antara y 250–1520, 120 px kanan dikosongkan (tombol IG).'])
label('Suara')
lst(['Voice over hangat, ramah, dan profesional. Narasi 99 kata, dibacakan tanpa terburu-buru.',
     'Musik instrumental lembut, dari Dir dan berlisensi jelas. Voice over harus tetap terdengar jelas di atas musik.',
     'Efek suara hanya di perpindahan besar, jarak minimal ±8 detik antar-bunyi.',
     'Loudness akhir sekitar −14 LUFS.'])
label('Caption')
lst(['Pendek, satu atau dua kalimat, nada hangat. Baris pertama menggambarkan perjalanan pasien.',
     'Tanpa harga dan promo: iklan ini perkenalan klinik.',
     'Ajakan berkunjung atau chat WA cabang yang direkam, setelah Dir mengonfirmasi kontaknya.',
     'Cover: judul maksimal 6 kata, wajah staf atau pasien yang sudah memberi izin terlihat jelas.'])

para('Naskah per scene', 'Heading 2')
para('Narasi dibacakan persis seperti tertulis. Teks layar muncul di video dan tidak dibacakan.')

SC = [
 ('Scene 1: The Arrival', '0–6 detik', 'Penonton diajak masuk ke klinik bersama pasien.',
  'Perjalanan menuju senyum yang lebih sehat dimulai dari pengalaman yang menyenangkan. Selamat datang di UPG Dental Care.',
  'WELCOME TO UPG DENTAL CARE',
  ['Establishing shot gedung dari luar (±2 detik).', 'Kamera bergerak mendekati pintu masuk.', 'Staf membukakan pintu untuk pasien.'], None),
 ('Scene 2: Welcome & Registration', '6–12 detik', 'Kesan pertama: disambut, bukan dibiarkan mencari sendiri.',
  'Kamu disambut dengan hangat, lalu dibantu tim Front Office untuk proses pendaftaran.',
  'A WARM WELCOME / Easy & Friendly Registration',
  ['Staf menyambut pasien dan mengarahkan memakai sandal (±2 detik).', 'Pasien di meja Front Office, staf membantu pendaftaran.',
   'Interaksi ramah; layar komputer dan formulir tidak terbaca.'], None),
 ('Scene 3: Waiting Room & Facilities', '12–21 detik', 'Menunjukkan bahwa menunggu pun nyaman.',
  'Sambil menunggu, ada ruang tunggu yang nyaman, camilan dan minuman gratis, buku bacaan, mushola, serta toilet yang bersih.',
  'COMFORTABLE WAITING AREA / Snacks, Drinks & Books / Thoughtful Facilities',
  ['Montase cepat, ±1,5 detik per shot.', 'Urutan: kursi tunggu, camilan dan minuman, pasien membaca buku, mushola (slow pan), toilet bersih.'],
  'Penyebutan camilan menunggu persetujuan Dir (lihat bagian akhir).'),
 ('Scene 4: Personal Assistance', '21–27 detik', 'Pasien tidak dibiarkan sendiri.',
  'Admin Rekam Medis kami akan menemanimu menuju lounge lantai dua yang lebih tenang.',
  'PERSONALIZED PATIENT ASSISTANCE',
  ['ARM menghampiri dan mengantar pasien naik ke lantai dua (tracking shot).', 'Pasien duduk di sofa lounge, ARM menemani.'], None),
 ('Scene 5: Dental Facilities', '27–32 detik', 'Fasilitas yang membuat pelayanan berjalan lancar.',
  'Dengan tiga dental unit, penanganan bisa berjalan lebih lancar.',
  '3 DENTAL UNITS / Efficient Patient Flow',
  ['ARM mengantar pasien ke ruang dental.', 'Wide shot ketiga dental unit.', 'Detail kursi dental dan peralatan.'],
  'Tiga dental unit menjelaskan fasilitas yang mendukung kelancaran alur pelayanan, bukan janji tanpa antre.'),
 ('Scene 6: Professional Dental Care', '32–39 detik', 'Inti cerita: pasien ditangani langsung oleh dokter gigi.',
  'Di ruang perawatan, dokter gigi kami menanganimu langsung, didukung peralatan yang memadai dan komunikasi yang ramah.',
  'PROFESSIONAL DENTAL CARE / Friendly & Communicative Team',
  ['Dokter menyambut pasien dan berkonsultasi.', 'Footage pemeriksaan atau perawatan (±2 detik).', 'Detail peralatan medis.', 'Ekspresi dokter yang ramah.'],
  'Wajah dokter menunggu persetujuan Dir. Kalau tidak disetujui: rekam dokter dari belakang atau samping, fokus ke tangan dan interaksi.'),
 ('Scene 7: Closing & CTA', '39–45 detik', 'Menutup dengan pesan utama dan ajakan berkunjung.',
  'Karena bagi kami, ini lebih dari sekadar perawatan gigi. Yuk, kunjungi UPG Dental Care.',
  'YOUR SMILE, OUR PRIORITY. / More than just dental care. / See You at UPG Dental Care!',
  ['Dokter dan staf tersenyum ke kamera (±2 detik).', 'Logo UPG Dental Care putih, kontak, dan alamat cabang (±3 detik). Dua detik terakhir tanpa narasi.'],
  'Kontak dan alamat mengikuti cabang lokasi syuting, menunggu konfirmasi Dir.'),
]
for judul, dur, tujuan, vo, teks, arahan, cat in SC:
    para(judul, 'Heading 3')
    para(f'{tujuan} Durasi {dur}.')
    label('Narasi (VO):')
    para(f'“{vo}”', 'Quote')
    para(f'**Teks layar:** {teks}')
    label('Arahan footage')
    lst(arahan, numbered=True)
    if cat: para(f'**Catatan:** {cat}')

para('Saat edit dan caption', 'Heading 2')
para('**Saat edit:** pakai shot yang paling rapi dan paling hangat untuk tiap bagian. Buang shot yang memperlihatkan layar '
     'komputer, formulir, atau rekam medis. Semua fasilitas yang disebut harus sesuai kondisi klinik saat ini.')
para('**Caption IG (draf):** Datang, disambut, diantar, lalu ditangani langsung oleh dokter gigi. Begini rasanya jadi pasien '
     'di UPG Dental Care. Yuk, mampir ke klinik kami. #upgdentalcare #klinikgigimakassar #makassar')
para('**Cover (draf):** “Begini rasanya jadi pasien UPG”')

para('Catatan kesesuaian aturan brand UPG', 'Heading 2')
para('Dicocokkan dengan aturan resmi UPG Dental Care. Keputusan Dwi dicatat; butir bertanda **perlu persetujuan Dir** '
     'diselesaikan sebelum video tayang.')
table(['Butir', 'Catatan'], [
    ['Cabang dan kontak (Scene 7)',
     'Untuk brand UPG Dental Care (keterangan Dwi, 5 Des 2026). Lokasi syuting (gedung, lounge lantai dua, mushola) dan kontak di '
     'penutup mengikuti satu cabang yang direkam, tidak dicampur dengan cabang lain atau Ruma Dental. Data resmi: Hertasning, '
     'Jl. Letjen Hertasning No. 50, WA 0896-7341-5806; Antang, Lt. 2 Apotek Wahdah Antang, WA 0895-1013-2102. '
     '**Perlu konfirmasi Dir:** cabang mana yang dipakai.'],
    ['Camilan (Scene 3)',
     'Tetap dipakai: menurut Dwi tidak masalah karena ini iklan. Aturan resmi UPG saat ini: camilan tidak disebut di iklan. '
     '**Perlu persetujuan Dir.**'],
    ['Tiga dental unit (Scene 5)',
     'Tetap disebut (keterangan Dwi). Kalimat “tidak perlu menunggu terlalu lama” diperhalus menjadi “penanganan bisa berjalan '
     'lebih lancar”, supaya tidak terbaca sebagai janji tanpa antre.'],
    ['Wajah dokter (Scene 6 dan 7)',
     'Tetap dipakai: menurut Dwi wajah dokter boleh terlihat. Aturan resmi UPG saat ini: iklan tanpa wajah dokter sampai Dir '
     'menyatakan lain. **Perlu persetujuan Dir.** Cadangan: dokter dari belakang atau samping.'],
    ['Musik', 'Boleh di iklan, dari Dir dan berlisensi jelas.'],
    ['Pasien', 'Wajah pasien tampil hanya dengan izin. Layar komputer dan dokumen rekam medis tidak boleh terbaca.'],
], [2600, 6758])

para('Perubahan dari versi 90 detik', 'Heading 2')
lst(['Durasi: dari ±90 detik menjadi ±45 detik (maksimal 60).',
     'Scene: dari 9 menjadi 7. Welcome dan Registration digabung; Waiting Room dan More Facilities digabung jadi satu montase.',
     'Narasi: pesan utama tiap bagian tetap, kalimat dipadatkan. Penutup dipersingkat menjadi satu ajakan.',
     'Teks layar: tetap Bahasa Inggris dari versi 90 detik, dikurangi supaya tiap layar maksimal 2–3 baris.',
     'Kalau butuh versi 60 detik: perpanjang Scene 3 dan Scene 6 (masing-masing 5–7 detik) dengan narasi lengkap dari versi 90 detik.'])

doc.core_properties.title = 'Brief Iklan Perkenalan UPG Dental Care (45 detik)'
doc.core_properties.author = 'Marketing Team UPG Dental Care'
doc.save('Brief_Iklan_Perkenalan_UPG_Dental_Care_45_detik.docx')
print('ok')
