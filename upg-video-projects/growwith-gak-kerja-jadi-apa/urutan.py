"""Urutan V2 (ACC Dwi 9 Des 2026). Per orang: klip asli [a, cut) -> klip AI dari detik cut sampai b.
sub = potongan subtitle (detik klip asli, teks). AI = file hasil ElevenLabs di kerja/ai/<n>.mp4."""
URUTAN = [
 dict(n='1-dokter-gigi', f='IMG_0575.mov', a=0.00, cut=4.30, b=7.80, sub=[(0.0,'Dok,'),(1.0,'kalau nggak kerja'),(1.8,'di UPG,'),(2.6,'sekarang jadi apa?'),(3.4,'jadi dokter gigi.'),(5.0,'Kenapa?'),(5.65,'karena cita-cita saya'),(6.7,'jadi dokter gigi.')]),
 dict(n='2-bank', f='IMG_0564.MOV', a=4.85, cut=5.90, b=8.40, sub=[(4.85,'kerja di bank'),(6.0,'Kenapa?'),(7.5,'pengen aja')]),
 dict(n='3-dosen', f='IMG_0559.MOV', a=4.30, cut=4.90, b=7.40, sub=[(4.3,'mau lanjut S2'),(5.4,'Kenapa?'),(6.1,'mau jadi dosen')]),
 dict(n='4-businesswoman', f='IMG_0612.MOV', a=4.65, cut=5.90, b=8.40, sub=[(4.65,'jadi businesswoman'),(6.15,'Kenapa?'),(7.0,'biar banyak money-nya')]),
 dict(n='5-pengacara', f='IMG_0571.MOV', a=4.15, cut=5.40, b=8.60, sub=[(4.15,'jadi pengacara'),(6.4,'kan pengangguran'),(7.6,'banyak acara')]),
 dict(n='6-princess', f='IMG_0594.MOV', a=4.20, cut=5.05, b=8.60, sub=[(4.2,'jadi princess'),(5.2,'Kenapa?'),(6.4,'biar bisa puas tidur'),(7.75,'di rumah')]),
 dict(n='7-pns', f='IMG_0608.MOV', a=3.85, cut=4.60, b=8.10, sub=[(3.85,'jadi PNS'),(4.95,'Kenapa?'),(6.0,'biar jadi mantu idaman'),(7.2,'mama kamu')]),
 dict(n='8-istri', f='IMG_0624.MOV', a=4.50, cut=5.30, b=9.00, sub=[(4.5,'jadi istri'),(5.6,'Kenapa?'),(6.35,'karena saya kebelet nikah,'),(7.75,'tapi ditinggal nikah')]),
]
