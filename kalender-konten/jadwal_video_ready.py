"""Kalender KHUSUS video ready (folder Drive UPG & Ruma, dicek 2 Des 2026) + ide baru GrowWith. Usulan Dwi.
Urut per pasien, satu video satu platform, caption dari caption.py. Pakai: python3 jadwal_video_ready.py <out.xlsx>"""
import sys, datetime as dt
sys.path.insert(0,'.')
from caption import C
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
src=load_workbook('jadwal-siap-upload-des-jan.xlsx').active
info={}
for i,r in enumerate(src.iter_rows(min_row=2,values_only=True),2):
    if r[3]=='Video siap upload': info[r[5]]=dict(blok=r[4],funnel=r[6],video=r[10],cover=r[11],cat=r[12] or '',cap=C[i])
UPG=['POV: pertama kali ke UPG','Mau bleaching, tapi ada gigi berlubang?','Lubangnya dalam, harus rawat saraf?','Pertama scaling, gusi berdarah?',
 'Kunjungan terakhir PSA, ngapain aja?','Habis PSA, boleh langsung scaling?','Habis scaling kok gigi terasa bercelah?',
 'Gigi dirawat saraf, sebenarnya diapain?','Berapa lama sih perawatan saraf?','Kemarin goyang, sekarang?','Gigi ngilu sekali, tanda apa?',
 'Gigi berlubang, kapan langsung ditambal?','Gigi kuning karena kopi?','Testimoni: takut bleaching? Cerita Kak Tika','Takut cabut gigi?']
RUMA=['Karang gigi tebal sebelah? Ini sebabnya','Nyut-nyut sampai kepala? Gigi bungsu?','Tambal sementara, jangan berhenti',
 'Saat menambal gigi, dokter pakai apa saja?','Sebelum ditambal, kamu berhak tahu','Kok tambalannya bisa lepas lagi?',
 'Masih bisa ditambal, atau dicabut?','Nyut-nyut sampai kepala? Akhirnya dicabut','Habis cabut gigi, jangan lakukan ini']
EXTRA={'Gigi kuning karena kopi?':'CEK 2 Des: file video tidak ada lagi di folder Drive (hanya cover). Unggah setelah video dikembalikan.'}
# caption versi platform baru (9 video pindah platform dibanding jadwal 1 Des)
OV={
'Lubangnya dalam, harus rawat saraf?':"""Lubangnya ternyata dalam. Harus rawat saraf? 🦷
drg. Adhila jelaskan pilihan perawatannya, risikonya, lalu kenapa satu gigi diobati dulu.

Simpan untuk nanti, atau tanya lewat DM kalau kamu sedang mengalami hal yang sama.
#UPGDentalCare #DokterGigiMakassar #RawatSaraf #GigiBerlubang""",
'Saat menambal gigi, dokter pakai apa saja?':"""Saat menambal gigi, dokter memakai apa saja?

Kacamata pembesar, foto rontgen, pembuka mulut, penyedot, hingga sinar biru. Setiap alat punya fungsi agar tambalan dikerjakan dengan teliti.

Detail kecil, kami perhatikan.
Simpan untuk nanti.
#RumaDental #KlinikGigiMakassar #TambalGigi #DiBalikKlinik""",
'Kok tambalannya bisa lepas lagi?':"""Tambalan yang lepas lagi sering membuat pasien bertanya-tanya.

drg. Ainun menjelaskan penyebabnya lewat foto rontgen, dan apa yang perlu dilakukan agar tambalan bertahan.

Simpan untuk nanti, atau tanyakan langsung pada kami.
#RumaDental #KlinikGigiMakassar #TambalGigi #TambalanLepas""",
'Masih bisa ditambal, atau dicabut?':"""Masih bisa ditambal, atau harus dicabut? drg. Ainun cek akarnya dulu.
Kamu pernah dihadapkan pada pilihan ini?
#RumaDental #KlinikGigiMakassar #TambalAtauCabut""",
'Gigi dirawat saraf, sebenarnya diapain?':"""Gigi dirawat saraf, sebenarnya diapain sih? drg. Naya tunjukkan tahapnya.
Kamu sudah pernah rawat saraf? Pernah / Belum 👇
#UPGDentalCare #DokterGigiMakassar #RawatSaraf #PSA""",
'Nyut-nyut sampai kepala? Akhirnya dicabut':"""Nyut-nyut sampai kepala, dan akhirnya diputuskan untuk dicabut.

drg. Akbar menanyakan riwayat keluhan, menjelaskan mengapa gigi ini sering bermasalah, lalu menanganinya hingga selesai.

Simpan untuk nanti.
#RumaDental #KlinikGigiMakassar #GigiBungsu #CabutGigi""",
'Berapa lama sih perawatan saraf?':"""Berapa lama sih perawatan saraf? ⏱️
Ikuti satu sesi perawatan saraf pasien drg. Naya dari awal sampai selesai.

Simpan untuk nanti, atau tanya lewat DM kalau kamu sedang menjalani perawatan saraf.
#UPGDentalCare #DokterGigiMakassar #RawatSaraf #PSA""",
'Habis cabut gigi, jangan lakukan ini':"""Habis cabut gigi, hindari empat hal ini.
Mana yang paling sering kamu lakukan?
#RumaDental #KlinikGigiMakassar #CabutGigi #PantanganCabutGigi""",
'Takut cabut gigi?':"""Takut cabut gigi? Kamu nggak sendirian 🤝
Di video ini dibahas apa yang sering dirasakan pasien sebelum cabut gigi, dan apa saja yang dokter lakukan sebelum mencabut.

Simpan dan kirim ke teman yang masih takut ke dokter gigi.
#UPGDentalCare #DokterGigiMakassar #CabutGigi #TakutDokterGigi""",
}
HARI=['Sen','Sel','Rab','Kam','Jum','Sab','Min']
start=dt.date(2026,12,7)
def slots(plan,n):
    out=[];w=0
    while len(out)<n:
        for dd,a in plan:
            if len(out)<n: out.append((start+dt.timedelta(weeks=w,days=dd),a))
        w+=1
    return out
rows=[]
for titles,plan in [(UPG,[(0,'UPG · Instagram'),(1,'UPG · TikTok'),(3,'UPG · Instagram'),(4,'UPG · TikTok')]),
                    (RUMA,[(0,'Ruma · TikTok'),(1,'Ruma · Instagram'),(3,'Ruma · TikTok'),(4,'Ruma · Instagram')])]:
    for (d,a),t in zip(slots(plan,len(titles)),titles):
        x=info[t]; cap=OV.get(t,x['cap'])
        rows.append([d,a,'Video ready',x['blok'],t,cap,x['funnel'],x['video'],x['cover'],(x['cat']+' '+EXTRA.get(t,'')).strip(),'Siap upload' if t not in EXTRA else 'Ide',None])
GW=[
 ('Ekspektasi vs realita kerja di klinik gigi','Hook: "Ekspektasi kerja di klinik gigi:" (adegan rapi & tenang) · Realita: potongan nyata yang lucu (alat dicari, jam sibuk, makan siang telat) · Penutup: follow',
  "Ekspektasi kerja di klinik gigi: rapi, tenang, wangi.\nRealita: ya… lihat sendiri 😂\nKamu kerja di bidang apa? Ekspektasi vs realitanya gimana?\n#GrowWith #UPGDentalCare #RumaDental #EkspektasiVsRealita"),
 ('Satu kata buat rekan kerjamu','Aturan: tiap staf menyebut satu kata untuk rekan di sebelahnya · Reaksi asli · Penutup: follow',
  "Kami minta tim UPG & Ruma kasih satu kata buat rekan kerjanya. Ada yang manis, ada yang… jujur banget 🤭\nKalau kamu, satu kata buat teman kerjamu apa?\n#GrowWith #UPGDentalCare #RumaDental #TimKlinik"),
 ('Tim UPG vs Tim Ruma: lomba bungkus kado','Momen libur akhir tahun · Aturan: bungkus kotak kado paling rapi dalam 60 detik · Juri: pasien/tamu (izin) · Penutup: follow',
  "Libur akhir tahun, kami adu skill bungkus kado: Tim UPG vs Tim Ruma 🎁\nSiapa yang paling rapi? Tebak dulu sebelum hasilnya keluar!\n#GrowWith #UPGDentalCare #RumaDental #LiburAkhirTahun"),
 ('Kamus klinik versi tim','Istilah yang sering dipakai di klinik (scaling, tambal sementara, rontgen) dijelaskan staf dengan bahasa sehari-hari, gaya kuis cepat · Penutup: follow',
  "Kamus klinik versi tim kami: istilah yang sering kamu dengar di dokter gigi, dijelasin pakai bahasa sehari-hari 📖\nIstilah apa yang pengen kamu tahu artinya? Komen ya.\n#GrowWith #UPGDentalCare #RumaDental #KamusKlinik"),
 ('Reaksi tim lihat foto masa kecil sendiri','Staf ditunjukkan foto masa kecilnya (dikumpulkan diam-diam, izin) · Reaksi spontan · Penutup: follow',
  "Kami kumpulin foto masa kecil tim diam-diam, terus kami tunjukin ke orangnya. Reaksinya nggak ada yang siap 😆\nKamu bisa tebak yang mana dokternya?\n#GrowWith #UPGDentalCare #RumaDental #FotoMasaKecil"),
 ('POV: pasien nanya "Dok, sakit nggak?"','POV dokter dengan pertanyaan paling sering ditanya · Jawaban jujur dan menenangkan (dari dokter) · Penutup: follow',
  "POV: pasien duduk, pegang tangan sendiri, terus nanya \"Dok, sakit nggak?\" 🥲\nIni jawaban jujur dari dokter kami.\nKamu juga pernah nanya ini?\n#GrowWith #UPGDentalCare #RumaDental #POVDokterGigi"),
 ('Isi tas staf: barang yang selalu dibawa','Satu per satu staf membuka tasnya · Barang paling unik · Penutup: follow',
  "Isi tas tim UPG & Ruma: dari yang rapi banget sampai yang isinya kayak toko kelontong 👜😂\nBarang yang selalu ada di tas kamu apa?\n#GrowWith #UPGDentalCare #RumaDental #IsiTas"),
 ('Tebak siapa: kebiasaan unik rekan kerja','Kebiasaan unik dibacakan, tim menebak pemiliknya · Penutup: follow',
  "Ada yang selalu bawa camilan, ada yang hafal semua lagu di playlist klinik. Tim kami saling tebak kebiasaan unik masing-masing 🤭\nKebiasaan unik kamu di kantor apa?\n#GrowWith #UPGDentalCare #RumaDental #TebakSiapa"),
 ('Sehari jadi admin online','Real storytelling admin online: pagi buka chat, jam sibuk, jawab pertanyaan berulang dengan sabar, tutup hari · Layar chat diblur · Penutup: follow',
  "Sehari jadi admin online klinik gigi: chat masuk dari pagi, pertanyaan yang sama berulang, tapi tetap dijawab satu-satu 💬\nRespect buat semua admin di luar sana!\n#GrowWith #UPGDentalCare #RumaDental #SehariJadi"),
 ('Throwback: hari pertama kerja','Staf bercerita singkat hari pertamanya + foto/klip lama bila ada · Penutup: follow',
  "Hari pertama kerja, ada yang nyasar, ada yang salah seragam, ada yang terlalu pagi datangnya 😅\nKamu masih ingat hari pertama kerjamu?\n#GrowWith #UPGDentalCare #RumaDental #HariPertamaKerja"),
 ('Tahun baru: satu hal yang mau dipelajari tim di 2027','Staf menyebut satu hal yang ingin dipelajari di 2027 · Potongan cepat · Penutup: follow',
  "2027, tim kami punya target belajar masing-masing. Ada yang serius, ada yang random banget 🤣\nKamu mau belajar apa tahun ini?\n#GrowWith #UPGDentalCare #RumaDental #Target2027"),
 ('Pesan untuk diri sendiri tahun lalu','Staf menulis/membacakan pesan untuk dirinya di awal 2026 · Hangat, jujur · Penutup: follow',
  "Kalau bisa ngomong ke diri sendiri setahun lalu, tim kami bakal bilang ini 🥹\nKamu mau bilang apa ke dirimu tahun lalu?\n#GrowWith #UPGDentalCare #RumaDental #CeritaTim")]
gws=slots([(0,'GrowWith · Instagram'),(2,'GrowWith · Instagram'),(5,'GrowWith · Instagram')],len(GW))
for (d,a),g in zip(gws,GW):
    rows.append([d,a,'Ide baru GrowWith','GrowWith',g[0],g[2],'TOFU',None,None,'Plot: '+g[1]+'. Wajib izin tampil staf; tanpa promo/harga/WA.','Ide',None])
rows.sort(key=lambda r:(r[0],['UPG','Rum','Gro'].index(r[1][:3])))
wb=Workbook(); ws=wb.active; ws.title='Jadwal Video Ready'
ws.append(['Tanggal','Hari','Akun','Jenis','Kelompok pasien / blok','Judul konten','Caption','Funnel','Link video (Drive)','Link cover (Drive)','Catatan / cek','Status','PIC'])
for r in rows: ws.append([r[0],HARI[r[0].weekday()]]+r[1:])
FILL={'UPG':'FFE9D6','Rum':'D6F4F1','Gro':'D7F2E5'}
for c in ws[1]: c.font=Font(bold=True); c.fill=PatternFill('solid',fgColor='EFEFEF'); c.alignment=Alignment(vertical='top',wrap_text=True)
for r in ws.iter_rows(min_row=2):
    r[0].number_format='d mmm yyyy'; r[2].fill=PatternFill('solid',fgColor=FILL[r[2].value[:3]])
    for c in r: c.alignment=Alignment(vertical='top',wrap_text=True)
for k,v in {'A':13,'B':6,'C':20,'D':16,'E':30,'F':36,'G':55,'H':9,'I':30,'J':30,'K':40,'L':13,'M':10}.items(): ws.column_dimensions[k].width=v
ws.freeze_panes='B2'; wb.save(sys.argv[1])
print(len(rows)); [print(r[0],r[1][:10],'|',r[4],'|',r[3][:22]) for r in rows]
