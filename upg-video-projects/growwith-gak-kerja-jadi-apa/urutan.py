"""Urutan V3 (revisi Dwi 9 Des 2026): princess pertama (pertanyaan utuh), dokter gigi ke-6.
Per orang: video asli [a, cut) -> FOTO kostum (kerja/foto/<n>.jpg) FOTO_DUR dtk -> video asli [cut, b).
sub = (detik klip asli, teks); job = teks blok orange saat foto."""
FOTO_DUR = 1.3
URUTAN = [
 dict(n='1-princess', f='IMG_0594.MOV', a=0.60, cut=5.20, b=8.75, job='Princess', sub=[(0.6,'Dok,'),(1.7,'kalau nggak kerja'),(2.5,'di Ruma,'),(3.3,'sekarang jadi apa?'),(4.25,'jadi princess'),(5.38,'Kenapa?'),(6.4,'biar bisa puas tidur'),(7.75,'di rumah'),(8.3,'')]),
 dict(n='2-bank', f='IMG_0564.MOV', a=4.85, cut=6.08, b=8.78, job='Orang Bank', sub=[(4.85,'kerja di bank'),(6.15,'Kenapa?'),(7.5,'pengen aja'),(8.25,'')]),
 dict(n='3-dosen', f='IMG_0559.MOV', a=4.30, cut=5.48, b=7.80, job='Lanjut S2', sub=[(4.3,'mau lanjut S2'),(5.55,'Kenapa?'),(6.1,'mau jadi dosen'),(7.45,'')]),
 dict(n='4-businesswoman', f='IMG_0612.MOV', a=4.65, cut=6.04, b=9.05, job='Businesswoman', sub=[(4.65,'jadi businesswoman'),(6.15,'Kenapa?'),(7.0,'biar banyak money-nya'),(8.2,'')]),
 dict(n='5-pengacara', f='IMG_0571.MOV', a=4.15, cut=5.40, b=9.60, job='Pengacara', sub=[(4.15,'jadi pengacara'),(5.45,''),(6.4,'kan pengangguran'),(7.6,'banyak acara'),(8.45,'')]),
 dict(n='6-dokter-gigi', f='IMG_0575.mov', a=3.35, cut=4.88, b=9.02, job='Dokter Gigi', sub=[(3.35,'jadi dokter gigi.'),(5.0,'Kenapa?'),(5.65,'karena cita-cita saya'),(6.7,'jadi dokter gigi.'),(8.85,'')]),
 dict(n='7-pns', f='IMG_0608.MOV', a=3.85, cut=5.00, b=8.95, job='PNS', zoom=0, sub=[(3.85,'jadi PNS'),(5.05,'Kenapa?'),(6.0,'biar jadi mantu idaman'),(7.2,'mama kamu'),(8.2,'')]),
 dict(n='8-istri', f='IMG_0624.MOV', a=4.50, cut=5.58, b=9.95, job='Istri', sub=[(4.5,'jadi istri'),(5.6,'Kenapa?'),(6.35,'karena saya kebelet nikah,'),(7.75,'tapi ditinggal nikah'),(9.0,'')]),
]
