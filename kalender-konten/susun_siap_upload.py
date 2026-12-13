"""Jadwal siap upload UPG + Ruma (per pasien) + ide GrowWith pertumbuhan audiens. Usulan Dwi, 1 Des 2026.
Pakai: python3 susun_siap_upload.py <kal.json dari kalender ide> <out.xlsx>"""
import json, sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
KAL=json.load(open(sys.argv[1])); OUT=sys.argv[2]
V=lambda i:f'https://drive.google.com/file/d/{i}/view'
AKN={'UPGIG':'UPG · Instagram','UPGTT':'UPG · TikTok','RUMAIG':'Ruma · Instagram','RUMATT':'Ruma · TikTok','GW':'GrowWith · Instagram'}
# ---------- konten siap upload (dari folder Drive), dikelompokkan per pasien ----------
# (blok, judul, funnel, jenis, plot, poin, link video, link cover, catatan)
UPG=[
 ('U1 · Kak Nur FO (pasien pertama kali datang)',[
  ('POV: pertama kali ke UPG','MOFU','Video siap upload','Kak Nur (FO) memandu pasien yang pertama kali datang: apa saja yang dicek sebelum ke dokter, sampai pasien siap masuk ruang periksa.','Hook: "POV pertama kali ke UPG" · isi: daftar yang dicek FO · penutup: Kak Nur terima kasih',V('1JgH4-ELA9MipxYZvL2L4knN-tqSebzmO'),'(tanpa cover di folder)','Folder bertanda "done ✅": pastikan belum pernah tayang.'),
  ('Carousel: pertama kali ke UPG? Ini alurnya','MOFU','Carousel baru','Rangkuman alur kunjungan pertama dari video Kak Nur: datang, daftar, cek riwayat, ke dokter, pulang. Untuk calon pasien yang ragu.','Sampul: "Pertama kali ke UPG?" · slide 2–5: daftar → riwayat kesehatan → periksa → penjelasan biaya sebelum tindakan (cek SOP UPG) · slide 6: ringkasan · slide 7: simpan / tanya lewat DM','(desain baru)','','Pakai frame dari video Kak Nur.')]),
 ('U2 · drg. Adhila · pasien ingin bleaching → lubang dalam',[
  ('Mau bleaching, tapi ada gigi berlubang?','MOFU','Video siap upload','Pasien datang ingin bleaching, drg. Adhila menemukan gigi berlubang dan menjelaskan kenapa harus ditangani dulu sebelum bleaching.','Hook: pertanyaan di cover · isi: "kenapa ditambal dulu?" · penutup UPG',V('1_5F5yj0CWW_NcZ3y54qwuveRAxzuYW6Z'),V('199QfImmmAGzOsGEa9_NUEthlBym73nh7'),'Dua video ini tampak pasien yang sama (perkiraan dari footage): cek ke editor.'),
  ('Lubangnya dalam, harus rawat saraf?','TOFU','Video siap upload','Lanjutan pasien yang sama: lubang ternyata dalam, drg. Adhila menjelaskan pilihan perawatan dan risikonya, lalu satu gigi diobati dulu.','Hook: cover · isi: ada pilihan → risiko dijelaskan → diobati satu gigi dulu · penutup UPG',V('1xGUP_qKBY81FFkJqgzYX13PGTdg4dwEn'),V('1fQ91Y2BRYCxUAgiU_q7DL3UFm-8EFXzF'),''),
  ('Carousel: mau bleaching? Ini yang dicek dulu','MOFU','Carousel baru','Rangkuman kasus: sebelum bleaching gigi diperiksa dulu, lubang ditangani dulu, baru bleaching. Menjawab "kenapa nggak langsung bleaching?".','Sampul: "Mau bleaching? Ini yang dicek dulu" · slide: pemeriksaan → lubang/karang ditangani → baru bleaching · ringkasan · simpan','(desain baru)','','Isi dicek drg. Adhila.')]),
 ('U3 · drg. Adhila · pasien pertama kali scaling',[
  ('Pertama scaling, gusi berdarah?','TOFU','Video siap upload','Pasien laki-laki yang belum pernah scaling: ditanya dulu kebiasaannya, diperiksa, scaling, lalu dijelaskan kenapa gusi bisa berdarah.','Hook: cover · isi: ditanya dulu → diperiksa → scaling → setelah scaling · penutup UPG',V('1vzuobvQFV9CAaPSts_MTq4RA3kh9OJi1'),V('1WHBC70Y8itT1HtUWlXwDYezOj7c8hFx2'),'')]),
 ('U4 · drg. Arham · pasien PSA sampai scaling',[
  ('Kunjungan terakhir PSA, ngapain aja?','TOFU','Video siap upload','Kunjungan terakhir perawatan saluran akar: tahap penutupan saluran akar dan pemeriksaan akhir, dijelaskan drg. Arham.','Hook: cover · isi: tahap penutupan (kartu ilustrasi akar) · penutup UPG',V('1jDSwpbx85NPfJJaMK03LvsZ4yMLyX5z8'),V('1w8k-JG-XuQv3qaQ9bWQXRwd4lXDJIKEx'),'Tiga video drg. Arham tampak satu alur pasien (perkiraan): cek ke editor.'),
  ('Habis PSA, boleh langsung scaling?','TOFU','Video siap upload','Pasien yang baru selesai PSA bertanya bolehkah langsung scaling; drg. Arham menjawab dan menjelaskan alasannya.','Hook: cover · isi: jawaban + alasan · penutup UPG',V('1ol1ehxEf27pnhLWozd8KjTny6A0eLFz1'),V('1A2Hb95pTdhrnxvBBmsQICkX6gCHVXvy7'),''),
  ('Habis scaling kok gigi terasa bercelah?','TOFU','Video siap upload','Setelah scaling, pasien merasa giginya bercelah; drg. Arham menjelaskan penyebabnya dan kapan perlu scaling lagi.','Hook: cover · isi: ditanya → diperiksa → dibersihkan → kenapa terasa bercelah · penutup UPG',V('1JB9pZtoCEIjGpC3YzZ-gkJOU9y8cl6EK'),V('1uyNfZEqlDFQylKyPSJnGcq_w-iH95QTa'),''),
  ('Carousel: perjalanan PSA sampai scaling','TOFU','Carousel baru','Merangkum tiga video drg. Arham dalam satu alur: PSA beberapa kunjungan → kunjungan terakhir → scaling → rasa bercelah yang wajar.','Sampul: "Dari PSA sampai scaling" · slide per tahap · ringkasan · simpan','(desain baru)','','Frame dari 3 video; isi dicek drg. Arham.')]),
 ('U5 · drg. Naya · pasien rawat saraf (23 Nov)',[
  ('Gigi dirawat saraf, sebenarnya diapain?','TOFU','Video siap upload','drg. Naya menjelaskan tahap perawatan saraf pada pasien: buka tambalan sementara, bersihkan dan bilas saluran akar, lalu kenapa harus bolak-balik.','Hook: cover · isi: tahap per tahap · penutup UPG',V('1eVrgt4PSP6tKo2RpAFN32SaFkcinW9M7'),V('1R_sLQKiuvHbADZCHAwUwEjn3DJ0P0N-1'),''),
  ('Berapa lama sih perawatan saraf?','TOFU','Video siap upload','Pasien yang sama: montase satu sesi perawatan saraf dengan jam rekam.','Hook: cover · isi: montase sesi · penutup UPG',V('1eKQVMh5Rc-eUAS7uIgRElictkcl4eLlH'),V('1zPJF5HQkR6aYn8WwVdIlJvqj54hYK8cD'),'CEK KE DIR: format montase jam rekam dihapus dari pilar UPG (keputusan Dir 25 Nov); video ini dibuat 23 Nov.'),
  ('Carousel: rawat saraf, 4 pertanyaan yang paling sering ditanya','TOFU','Carousel baru','Menjawab pertanyaan umum tentang rawat saraf memakai frame video drg. Naya: diapain, sakit atau tidak, berapa kali datang, setelahnya bagaimana.','Sampul: "Mau rawat saraf? Baca ini dulu" · 4 slide pertanyaan · ringkasan · simpan','(desain baru)','','Jawaban dari drg. Naya.')]),
 ('U6 · drg. Firdha · pasien gigi goyang',[
  ('Kemarin goyang, sekarang?','MOFU','Video siap upload','Kontrol pasien yang sebelumnya giginya goyang: drg. Firdha memeriksa dan meminta pasien mencoba mengunyah.','Hook: cover · isi: kontrol → dicek → coba mengunyah · penutup UPG',V('1nUA0SrxPBC4X4uDvEQUrH8t_7x_uuNir'),V('1LnW9OyngNh-YQL-YXoDFFep4Oc72Xa-K'),'')]),
 ('U7 · drg. Firdha · pasien gigi ngilu',[
  ('Gigi ngilu sekali, tanda apa?','TOFU','Video siap upload','Pasien mengeluh ngilu sekali; drg. Firdha menanyakan keluhan, memeriksa, dan menjelaskan kenapa ngilu.','Hook: cover · isi: keluhan → periksa → penjelasan → tindakan · penutup UPG',V('1nQmhQid7RojAWwbakLNs7QqRdI0S1YgL'),V('1-N5xymV_pIi4pfX6tO6oPicszTEOCGOX'),'')]),
 ('U8 · drg. Ainun (UPG) · pasien gigi berlubang',[
  ('Gigi berlubang, kapan langsung ditambal?','TOFU','Video siap upload','Dokter menunjukkan lubang di layar intraoral, menjelaskan sedalam apa lubangnya, dan kapan bisa langsung ditambal (kartu: gigi berlubang, langkahnya).','Hook: cover · isi: layar intraoral → kartu kedalaman lubang → checklist · penutup UPG',V('1Ghx-7TBmuqnRCi006DrRk7kXjA1ctEh9'),V('1Ing97OjZMDX9Wekl3SuHF6s2kIn1rfCJ'),'Cek nama dokter: ada drg. Ainun juga di Ruma; video ini bertanda UPG.')]),
 ('U9 · Gigi kuning & bleaching (drg. Firdha + Kak Tika)',[
  ('Gigi kuning karena kopi?','TOFU','Video siap upload','drg. Firdha menjelaskan kenapa kopi bisa membuat gigi menguning dan solusinya, dengan cuplikan proses bleaching.','Hook: cover · isi: penyebab → solusi · penutup UPG',V('1nmcALqtxPmfnfZJKuxnuyCWVSmkHr0wu'),V('1YeX5ttivvc0DMVeGyNUrpbIcP3tVbcSt'),''),
  ('Testimoni: takut bleaching? Cerita Kak Tika','BOFU','Video siap upload','Kak Tika bercerita awalnya takut bleaching, prosesnya, dan perasaannya setelah itu.','Hook: "Takut bleaching?" · isi: cerita pasien · penutup: konsultasi bleaching (WA di video)',V('1XrEZsEUQ8orifjsmb3et3l_wSjT5e63x'),V('1O1_mEIVWTdLzfGDP0f2GpK63-2Bh6OJY'),'Pastikan izin tertulis Kak Tika sudah ada.')]),
 ('U10 · drg. Firdha · takut cabut gigi',[
  ('Takut cabut gigi?','TOFU','Video siap upload','Membahas rasa takut cabut gigi dan apa yang dilakukan dokter sebelum mencabut (kartu checklist "Sebelum cabut gigi, dokter: …").','Hook: cover · isi: yang sering dirasakan pasien → checklist dokter · penutup: "Jangan takut ke dokter gigi"',V('1zNqBBFEoDb8IBoppo-CYYV9o59_YY8zA'),'(tanpa cover di folder)','Cover belum ada: perlu dibuat.')])]
RUMA=[
 ('R1 · drg. Ainun · pasien sakit gigi sebulan (25 Nov)',[
  ('Karang gigi tebal sebelah? Ini sebabnya','TOFU','Video siap upload','drg. Ainun menjelaskan kenapa karang gigi lebih tebal di sisi yang jarang dipakai mengunyah, lalu pesan untuk rutin pakai benang gigi.','Hook: cover · isi: penjelasan + scaling · penutup standar Ruma',V('1HDGQw4TZB89yi-Hxtx1zhae7Gr6qul1u'),V('1GE5g9gyirN3Qhtpwyzdse3QWAs58k29o'),'Topik sama dengan video "Sakit gigi sebulan" buatan Dwi: pakai salah satu saja.'),
  ('Nyut-nyut sampai kepala? Gigi bungsu?','TOFU','Video siap upload','Keluhan nyut-nyut sampai kepala; drg. Ainun menjelaskan obat hanya meredakan, kemungkinan gigi bungsu tumbuh miring (impaksi), dan penanganannya.','Hook: cover · isi: keluhan → obat cuma meredakan → kenapa bermasalah → ditangani · penutup standar',V('1vbJHqWLNxmVjOHBjMFYkV37TIZK7ZIHd'),V('119Lv9Bbp0AM4F60toUUTupCk5djYVhoO'),'Pasien sama dengan R1 (perkiraan, sesi konsultasi 25 Nov): cek ke editor.'),
  ('Tambal sementara, jangan berhenti','TOFU','Video siap upload','Pesan drg. Ainun: kalau sudah tidak sakit setelah tambal sementara, jangan berhenti; lanjutkan sampai tambal permanen.','Hook: cover · isi: keluhan → diperiksa → pesan dokter · penutup standar',V('1kByCT51sXEyZLT0wP9bkMWSvildwqTsw'),V('1DHfTv32JEfvrRG-Jy7hX3ssocKNhaQif'),''),
  ('Sela gigi yang tidak terjangkau sikat','TOFU','Video baru (footage ada)','Edukasi benang gigi drg. Ainun dari sesi pasien yang sama: sela gigi tidak terjangkau sikat, peragaan benang gigi di model gigi.','Hook: ucapan drg. Ainun soal sela gigi · isi: peragaan · pesan: rutin pakai benang gigi · penutup standar','Footage 25 Nov (Drive scaling drg. Ainun)','','Perlu rancangan + ACC sebelum edit.'),
  ('Carousel: sakit gigi sebulan, dari keluhan sampai perawatan','TOFU','Carousel baru','Kalau Ditunda versi carousel: keluhan sebulan diredam obat → karang menebal di sisi yang dihindari → perawatan → pesan lanjut sampai tambal permanen.','Sampul: "Sakit gigi sebulan, sampai minum obat" · 4 slide alur · ringkasan · simpan','(desain baru)','','Frame dari video R1.')]),
 ('R2 · drg. Ainun · pasien tambal (21 Nov)',[
  ('Saat menambal gigi, dokter pakai apa saja?','MOFU','Video siap upload','Disiapkan untukmu: alat yang dipakai saat menambal (kacamata pembesar, foto rontgen, pembuka mulut, penyedot, sinar biru) beserta fungsinya.','Hook: cover · isi: 5 alat n/5 · penutup standar',V('1IZFrZcVXFMALE5JW9MzeMXERwmbqVwbi'),V('1xbPeQgfq-gdlpK2ZVEM8l-sYTrVTFBbA'),''),
  ('Sebelum ditambal, kamu berhak tahu','MOFU','Video siap upload','drg. Ainun memperlihatkan kondisi gigi ke pasien lewat cermin dan meminta izin dulu sebelum menambal.','Hook: cover · isi: lihat sendiri kondisi gigimu → diminta izin → baru ditambal · penutup standar',V('1FMNxj60lAFxtwyOc0LbnLEd5Thtq4Iou'),V('1be1ymtKycNbrmXVSxQLVFgjthi9eqI_P'),''),
  ('Carousel: hak kamu sebelum ditambal','MOFU','Carousel baru','Merangkum dua video: kamu boleh melihat kondisi gigimu, ditanya izin, tahu alat yang dipakai, dan biaya dijelaskan sebelum tindakan (SOP resmi Ruma).','Sampul: "Sebelum ditambal, kamu berhak tahu" · 4 slide hak · ringkasan · tanyakan langsung','(desain baru)','','SOP biaya dijelaskan sebelum tindakan: data resmi Ruma.')]),
 ('R3 · drg. Ainun · pasien tambal ulang',[
  ('Kok tambalannya bisa lepas lagi?','TOFU','Video siap upload','drg. Ainun menjelaskan lewat foto rontgen kenapa tambalan lama bisa lepas dan apa yang dilakukan.','Hook: cover · isi: rontgen → penyebab → tindakan · penutup standar',V('1ksaeN62uU-k0jfNZtbdGoLdlVL8Haos0'),V('1kcpKtZpS1ngQtnFQK64UQN-5colsQon_'),'Nama pasien di layar rontgen harus sudah diblur: cek ulang.')]),
 ('R4 · drg. Ainun · ditambal atau dicabut',[
  ('Masih bisa ditambal, atau dicabut?','TOFU','Video siap upload','Konsultasi: dokter mengecek akar dulu, menjelaskan dua kemungkinan (ditambal dalam / dicabut), keputusan setelah dicek.','Hook: cover · isi: cek akar → kenapa dicek → dua kemungkinan · penutup standar',V('1jQ0tNCHnJQTkYd45JV0QbLhHRWRopYXp'),V('1jNwmypjeKQW83zLyMRs7vPkvWr8KaRtS'),''),
  ('Carousel: ditambal atau dicabut, yang menentukan apa?','TOFU','Carousel baru','Penjelasan sederhana faktor yang menentukan gigi masih bisa ditambal atau perlu dicabut, dari penjelasan drg. Ainun.','Sampul: pertanyaan · slide: kondisi akar · kedalaman lubang · keputusan setelah diperiksa · simpan','(desain baru)','','Isi dicek drg. Ainun.')]),
 ('R5 · drg. Akbar · pasien gigi bungsu dicabut',[
  ('Nyut-nyut sampai kepala? Akhirnya dicabut','TOFU','Video siap upload','drg. Akbar menanyakan riwayat, menjelaskan kenapa gigi ini sering bermasalah, lalu pencabutan dan penjelasan sesudahnya.','Hook: cover · isi: riwayat → kenapa bermasalah → dicabut → selesai · penutup standar',V('1F0ajEer9pQSOHYge9SSvFj9hUDHZDnC3'),V('1046CgMjAL_rQMnb1Tb7H3N-Vadw7nuA1'),''),
  ('Habis cabut gigi, jangan lakukan ini','TOFU','Video siap upload','Pasien yang sama: 4 pantangan setelah cabut gigi dan yang perlu dilakukan (kartu daftar bertambah).','Hook: cover · isi: 4 pantangan → yang dilakukan · penutup standar',V('1CmRdm6uUQwGy4O-9Sa5Gfjuom8-8hO_Q'),V('1T3qScED4eeye9In0NKENVhu9HQrbA9sI'),''),
  ('Carousel: setelah cabut gigi, simpan ini','TOFU','Carousel baru','Versi simpan-able dari pantangan drg. Akbar: 4 hal yang dihindari + 2 hal yang dilakukan.','Sampul: "Habis cabut gigi? Simpan ini" · 4 slide pantangan · 1 slide yang dilakukan · simpan','(desain baru)','','Teks sama persis dengan ucapan drg. Akbar.')])]
# ---------- slot & ide musiman dari kalender ide (dipatok di tanggalnya) ----------
def tgl(s):
    h,d,m=s.split(); d=int(d); mo=12 if m=='Des' else 1; return dt.date(2026 if mo==12 else 2027,mo,d),h
SLOT={'UPGIG':[0,3],'UPGTT':[1,4],'RUMATT':[0,3],'RUMAIG':[1,4],'GW':[0,2,5]}
HARI=['Sen','Sel','Rab','Kam','Jum','Sab']
start=dt.date(2026,12,7)
PIN={'UPG':{('Sen 14 Des','UPGIG'),('Sel 15 Des','UPGTT'),('Kam 17 Des','UPGIG'),('Sen 21 Des','UPGIG'),('Kam 24 Des','UPGIG'),('Jum 25 Des','UPGTT'),('Sen 28 Des','UPGIG'),('Sel 29 Des','UPGTT'),('Kam 31 Des','UPGIG'),('Sen 25 Jan','UPGIG'),('Sel 26 Jan','UPGTT'),('Kam 28 Jan','UPGIG')},
     'RUMA':{('Sen 14 Des','RUMATT'),('Sel 15 Des','RUMAIG'),('Kam 17 Des','RUMATT'),('Jum 18 Des','RUMAIG'),('Sen 21 Des','RUMATT'),('Sel 22 Des','RUMAIG'),('Kam 24 Des','RUMATT'),('Sen 28 Des','RUMATT'),('Sel 29 Des','RUMAIG'),('Jum 1 Jan','RUMAIG'),('Sen 25 Jan','RUMATT'),('Sel 26 Jan','RUMAIG'),('Kam 28 Jan','RUMATT')}}
EXTRA={'UPG':[('Sel 19 Jan','UPGTT'),('Jum 22 Jan','UPGTT')],'RUMA':[('Kam 21 Jan','RUMATT'),('Jum 22 Jan','RUMAIG'),('Sen 11 Jan','RUMATT'),('Sel 12 Jan','RUMAIG'),('Kam 14 Jan','RUMATT'),('Jum 15 Jan','RUMAIG')]}
lib={l[0]:l[1].split(' · ',1)[-1] for l in KAL['LIB']}
bank={(x[1],x[2]):x for x in KAL['D']}
def idea_row(x,blok):
    return dict(jenis='Ide baru (dari kalender ide)',blok=blok,judul=x[5],funnel=x[3],format=lib[x[4]],plot=x[6],poin=' · '.join(f'{a}: {b}' for a,b in x[7]),video='',cover='',cat=x[8])
rows=[]
for brand,blocks,accs in [('UPG',UPG,['UPGIG','UPGTT']),('RUMA',RUMA,['RUMATT','RUMAIG'])]:
    slots=[]
    for w in range(8):
        for a in accs:
            for dd in SLOT[a]:
                d=start+dt.timedelta(weeks=w,days=dd); slots.append((d,a))
    slots.sort()
    key=lambda d:f'{HARI[d.weekday()]} {d.day} {"Des" if d.month==12 else "Jan"}'
    queue=[]
    for b,items in blocks:
        for it in items:
            if it[2]=='Carousel baru' and brand=='UPG' and b.startswith(('U3','U8')): continue
            queue.append((b,it))
    extra=[bank[k] for k in EXTRA[brand]]
    for si,(d,a) in enumerate(slots):
        k=(key(d),a)
        sisa=sum(1 for dd,aa in slots[si:] if (key(dd),aa) not in PIN[brand])
        if k in PIN[brand]:
            r=idea_row(bank[k],'Momen musiman (dipatok tanggal)')
        elif queue:
            # carousel hanya di Instagram; slot TikTok mengambil video berikutnya dari pasien yang SAMA, kalau tidak ada: ide TikTok cadangan
            if a.endswith('TT') and queue[0][1][2]=='Carousel baru':
                j=next((i for i,q in enumerate(queue) if q[0]==queue[0][0] and q[1][2]!='Carousel baru'),None)
                if j is None:
                    x=extra.pop(0) if (extra and sisa>len(queue)) else None
                    r=idea_row(x,'Ide pengisi (antar-pasien)') if x else None
                    if r: rows.append((d,a,r)); continue
                    j=0
                b,it=queue.pop(j)
            else:
                b,it=queue.pop(0)
            r=dict(jenis=it[2],blok=b,judul=it[0],funnel=it[1],format=('Carousel IG' if it[2]=='Carousel baru' else 'Video pendek (Reels/TikTok)'),plot=it[3],poin=it[4],video=it[5],cover=it[6],cat=it[7])
            if it[2]=='Carousel baru' and a.endswith('TT'): r['cat']=(r['cat']+' Di TikTok: unggah sebagai photo mode.').strip()
        else:
            x=extra.pop(0)
            r=idea_row(x,'Ide baru (sisa slot)')
        rows.append((d,a,r))
    assert not queue, (brand,len(queue))
# ---------- GrowWith: ide baru untuk menambah audiens ----------
GW=[
 ('Seri "Tebak Profesi di Klinik" #1','GR','Orang luar (tamu/keluarga staf) menebak profesi 4 staf hanya dari penampilan sehari-hari. Format tebak-tebakan mudah dibagikan.','Aturan: tebak siapa dokter, perawat, admin, helper · Permainan: tebakan & reaksi asli · Ungkap: kartu nama GrowWith · Penutup: "Kamu tebak benar berapa?" + follow untuk episode 2'),
 ('Kenalan cepat: 10 detik 1 orang (UPG)','GS','Versi UPG dari video kenalan tim Ruma yang sudah jadi: satu staf, satu pertanyaan acak, jawaban spontan. Mengenalkan wajah-wajah UPG.','Hook: "Kenalan sama tim UPG dalam 10 detik" · isi: 6 staf × 1 pertanyaan · penutup: follow, tim Ruma juga ada'),
 ('POV: kamu dokter gigi, pasien bilang "nanti aja deh, Dok"','GP','Situasi relatable yang sering dibagikan: pasien menunda. Akting ringan dari kejadian yang memang sering terjadi, tanpa menyindir pasien.','Teks POV · reaksi dokter (ekspresi) · punchline: dokter senyum sabar · penutup: tag temanmu yang suka nunda'),
 ('Tanya Tim: pertanyaan dari komentar, dijawab staf','GS','Ambil pertanyaan nyata dari komentar akun UPG/Ruma, dijawab staf yang paling pas (bukan promo). Mengajak orang berkomentar untuk muncul di episode berikutnya.','Hook: tangkapan komentar (nama disamarkan) · jawaban staf 1 kalimat · penutup: "Tulis pertanyaanmu, kami jawab minggu depan"'),
 ('Seri "Tebak Profesi" #2: tamu dari luar klinik','GR','Episode kedua dengan orang berbeda (mis. kurir/ojol langganan klinik, dengan izin). Seri berulang membangun penonton yang menunggu.','Aturan · tebakan · ungkap · penutup: follow untuk episode 3'),
 ('Sehari ikut perawat (UPG × Ruma)','GS','Real storytelling satu hari perawat dari pagi sampai pulang, dipotong cepat. Kolaborasi lintas klinik: pagi di UPG, versi Ruma di episode lain.','Pagi siap-siap · jam sibuk · momen kecil lucu · pulang · penutup: follow'),
 ('Duet/Stitch: reaksi tim ke mitos gigi yang viral','GP','Tim bereaksi ke klaim viral (mis. kikir gigi sendiri) dengan ekspresi, lalu satu kalimat dokter. Ikut arus topik ramai tanpa mempromosikan klinik.','Potongan klaim (tanpa akun asli) · reaksi tim · 1 kalimat dokter · penutup: follow'),
 ('Lomba susun gigi model tercepat','GR','Staf berlomba menyusun puzzle model gigi; jam berjalan di layar. Visual sederhana, mudah dipahami tanpa suara.','Aturan · balapan · pemenang · penutup: "Kamu bisa lebih cepat?" + follow'),
 ('Hari Ibu: pesan untuk ibu dari tim','GS','Staf membacakan satu kalimat untuk ibunya (spontan, boleh haru). Konten emosional yang banyak dibagikan di momen 22 Des.','Kartu "Untuk ibu" · 5–6 staf · penutup: "Kirim ke ibumu" + follow'),
 ('POV: pasien anak tos setelah selesai','GP','Momen manis pasien anak (izin orang tua, wajah disamarkan) tos dengan dokter. Pendek, hangat, mudah dibagikan.','Teks POV · anak gugup · tos di akhir · penutup: follow'),
 ('Tukar posisi: admin jadi asisten dokter 1 jam','GR','Reality game tukar peran: admin mencoba menyiapkan alat dengan bimbingan perawat. Kekacauan kecil yang lucu, aman tanpa menyentuh pasien.','Aturan · percobaan · nilai dari perawat · penutup: follow'),
 ('Natal & libur: tim yang tetap jaga klinik','GS','Cerita staf yang bertugas di hari libur (bila klinik buka), dari sudut pandang manusia.','Pagi berangkat · klinik sepi · pasien darurat dibantu · penutup: follow'),
 ('Rekap 2026: momen terbaik tim (UPG × Ruma)','GS','Kilas balik cepat momen nyata 2026 dari arsip footage. Akhir tahun = penonton suka konten rekap.','Momen per bulan · penutup: "Sampai jumpa 2027" + follow'),
 ('Tebak harapan 2027: punya siapa?','GR','Harapan staf dibacakan, tim menebak pemiliknya. Ringan untuk awal tahun.','Aturan · tebakan · ungkap · penutup: follow'),
 ('POV: hari pertama kerja 2027','GP','Situasi relatable masuk kerja setelah libur panjang.','Teks POV · alarm, datang pagi · pasien pertama · penutup: follow'),
 ('Kolaborasi: kenalan dengan tetangga klinik','GS','Mengenal usaha/warga di sekitar klinik (warung, apotek) bersama staf. Menjangkau penonton lokal Makassar yang belum kenal UPG/Ruma.','Hook: "Tetangga kami di …" · ngobrol singkat · penutup: tag tempat favoritmu di sekitar sini + follow'),
 ('Seri "Tebak Profesi" #3: anak-anak menebak','GR','Anak-anak staf menebak profesi orang tua mereka di klinik. Lucu dan mudah viral.','Aturan · jawaban polos anak · penutup: follow'),
 ('Behind the camera: begini konten kami dibuat','GS','Kak Dwi memperlihatkan proses membuat konten: ide, syuting, take ulang, sampai tayang. Konten "di balik layar" menarik penonton baru dan calon kreator.','Rapat ide · syuting & take ulang (bloopers) · hasil · penutup: follow'),
 ('POV: kamu helper, alat harus siap 5 menit lagi','GP','Ketegangan ringan menyiapkan ruang sebelum pasien masuk.','Teks POV · jam berjalan · siap tepat waktu · penutup: follow'),
 ('Tantangan: sebut 10 nama alat dalam 30 detik','GR','Satu staf ditantang menyebut nama alat yang ditunjuk secepatnya. Penonton ikut menebak.','Aturan · tantangan · hasil · penutup: "Coba kamu" + follow'),
 ('Hari Gizi: bekal makan siang tim','GS','Isi kotak bekal staf UPG & Ruma; obrolan ringan soal makan. Momen Hari Gizi Nasional 25 Jan.','Buka bekal satu per satu · komentar spontan · penutup: follow'),
 ('POV: pasien terakhir sebelum tutup','GP','Momen tim tetap melayani pasien di jam terakhir (hanya bila nyata).','Teks POV · lampu mulai dimatikan · pasien dilayani · penutup: follow'),
 ('Tebak menu buka puasa favorit tim','GR','Menjelang Ramadan: staf menebak menu buka puasa favorit rekannya.','Aturan · tebakan · ungkap · penutup: follow'),
 ('Dua bulan GrowWith: terima kasih penonton baru','GS','Rekap seri dua bulan + ucapan terima kasih dari tim; ajak penonton memilih seri yang dilanjutkan.','Cuplikan seri · ucapan tim · penutup: "Seri mana yang lanjut? Komen" + follow')]
gwslots=sorted(start+dt.timedelta(weeks=w,days=dd) for w in range(8) for dd in SLOT['GW'])
for d,g in zip(gwslots,GW):
    rows.append((d,'GW',dict(jenis='Ide baru (GrowWith, menambah audiens)',blok='GrowWith',judul=g[0],funnel='TOFU',format=lib[g[1]],plot=g[2],poin=g[3],video='',cover='',cat='Wajib izin tampil staf; tanpa promo/harga/WA.')))
rows.sort(key=lambda r:(r[0],list(AKN).index(r[1])))
wb=Workbook(); ws=wb.active; ws.title='Jadwal Siap Upload'
H=['Tanggal','Hari','Akun','Jenis','Kelompok pasien / blok','Judul konten','Funnel','Format','Plot (topik & alur)','Poin per bagian','Link video (Drive)','Link cover (Drive)','Catatan / cek','Status','PIC']
ws.append(H)
FILL={'UPG':'FFE9D6','Rum':'D6F4F1','Gro':'D7F2E5'}
for d,a,r in rows:
    ws.append([d,HARI[d.weekday()],AKN[a],r['jenis'],r['blok'],r['judul'],r['funnel'],r['format'],r['plot'],r['poin'],r['video'],r['cover'],r['cat'],'Siap upload' if r['jenis']=='Video siap upload' else 'Ide',None])
for c in ws[1]: c.font=Font(bold=True); c.fill=PatternFill('solid',fgColor='EFEFEF'); c.alignment=Alignment(vertical='top',wrap_text=True)
for r in ws.iter_rows(min_row=2):
    r[0].number_format='d mmm yyyy'; r[2].fill=PatternFill('solid',fgColor=FILL[r[2].value[:3]])
    for c in r: c.alignment=Alignment(vertical='top',wrap_text=True)
for k,v in {'A':13,'B':6,'C':20,'D':20,'E':30,'F':36,'G':9,'H':20,'I':55,'J':55,'K':30,'L':30,'M':40,'N':14,'O':12}.items(): ws.column_dimensions[k].width=v
ws.freeze_panes='B2'
wb.save(OUT)
from collections import Counter
print(len(rows),Counter(a for _,a,_ in rows),Counter(r['jenis'] for *_,r in rows))
