# Usulan urutan, potongan, teks (rancangan V1, Dwi 30 Des 2026). Waktu = detik di file sumber.
# subs: (mulai, selesai, teks) dalam waktu sumber. punch: teks reaksi setelah orang selesai bicara.
KLIP = [
 dict(f='1454', face=(515,925), a=1.25, b=6.80, n='Tari', r='Front Office · Ruma Dental',
      subs=[(1.25,3.6,'Semoga pasienku makin banyak,'),(3.6,5.2,'biar omsetku makin banyak,'),(5.2,6.8,'supaya kerjaanku juga banyak')],
      punch='Kerjaan banyak<br>= bahagia?', sfx='dundun'),
 dict(f='1467', face=(600,925), a=1.30, b=8.55, n='Dwi', r='Sosmed Specialist',
      subs=[(1.3,4.4,'Semoga jam kerja saya ditambah'),(4.4,7.1,'dari 7 jam jadi 12 jam,'),(7.1,8.55,'biar makin rajin')],
      punch='12 JAM?!', sfx='zoom'),
 dict(f='1455', face=(510,925), a=0.65, b=7.65, n='Lia', r='Perawat · Ruma Dental',
      subs=[(0.65,3.6,'Semoga di 2027'),(3.6,5.0,'saya masuk jam 8'),(5.0,7.65,'supaya makin produktif')],
      punch='Emang biasanya<br>jam berapa?', sfx='jangkrik'),
 dict(f='1464', face=(545,850), a=1.20, b=7.40, n='Zahra', r='Front Office · UPG Dental Care',
      subs=[(1.2,3.84,'Semoga semua pekerjaan temanku'),(3.84,5.42,'dilimpahkan ke aku'),(5.42,7.4,'biar aku makin dipercaya')],
      punch='Teman-temannya:<br>AMIN!', sfx='aaah'),
 dict(f='1453', face=(530,925), a=0.40, b=5.95, n='Dian', r='Admin Online · Ruma Dental',
      subs=[(0.4,3.32,'Semoga komplain saya makin sedikit'),(3.32,5.95,'biar mentalku sebagai admin aman')],
      punch='Chat masuk: 99+', sfx='alarm'),
 dict(f='1460', face=(525,975), a=0.50, b=6.55, n='Hardi', r='Helper · Ruma Dental',
      subs=[(0.5,3.2,'Semoga Ruma Dental luasnya'),(3.2,4.6,'mencapai satu hektar'),(4.6,6.55,'supaya saya #### membersihkan')],
      punch='1 HEKTAR?!', sfx='pusing', beep=(5.18,5.64)),
 dict(f='1473', face=(510,950), a=1.10, b=7.45, n='Alya', r='ARM · UPG Dental Care',
      subs=[(1.1,3.9,'Semoga tahun depan saya tetap jadi probation,'),(3.9,6.4,'supaya saya tetap pro,'),(6.4,7.45,'tapi boong')],
      punch='TAPI BOONG', sfx='zoom'),
 dict(f='1462', face=(705,1250), a=4.45, b=12.90, n='drg. Akbar', r='Dokter · Ruma Dental',
      subs=[(4.45,6.9,'Semoga gaji manajemen,'),(6.9,9.6,'karyawan, pegawai, sama dokter'),(9.6,11.1,'tidak naik,'),(11.1,12.9,'supaya semuanya tetap rendah hati')],
      punch='AMIN-nya nanti<br>dulu ya, dok', sfx='dundun'),
]
PENUTUP = dict(t1='Versi jujurmu,', q='HARAPAN 2027 APA?')
