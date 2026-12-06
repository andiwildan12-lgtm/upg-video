"""Urutan orang (sama untuk carousel dan video). foto, video, isi papan (dibaca dari foto), catatan."""
URUTAN = [
 ('IMG_0367', 'IMG_0366', 'Biar bisa keliling duniaa!'),
 ('IMG_0344', 'IMG_0343', 'Biar bisa beli sepeda harga "ratusan juta"'),
 ('IMG_0337', 'IMG_0336', 'Biar bisa belanja tanpa liat harga'),
 ('IMG_0335', 'IMG_0333', 'Biar bisa bayar sekolah dan liburan sekeluarga!!!'),
 ('IMG_7538', 'IMG_7537', 'Hidup slow living, anti pusing sambil traveling'),
 ('IMG_0286', 'IMG_0284', 'Biar bisa punya tabungan di hari tua'),
 ('IMG_7527', 'IMG_7526', 'Bisa penuhi semua wishlist, nonton konser EXO langsung'),
 ('IMG_1819', 'IMG_1818', 'Beli snack aja sih!!!'),
 ('IMG_0346', 'IMG_0345', 'Mau keliling dunia, punya usaha sendiri, rich aunty, umroh sekeluarga'),
 ('IMG_7521', 'IMG_7520', 'Kehidupan yang lebih baik, ketenangan, dan masa depan yang layak diperjuangkan!!!'),
 ('IMG_0365', 'IMG_0364', 'Ridha Allah'),
 ('IMG_1832', 'IMG_1835', 'Biar bisa umroh, punya tabungan, punya usaha, beli apa saja'),
 ('IMG_7525', 'IMG_7523', 'Kejar PNS... meonk'),
 ('IMG_0290', 'IMG_0287', 'Punya rumah & usaha sendiri, ajak adik & orang tua jalan, umroh sekeluarga, bahagiakan diri sendiri'),
 ('IMG_1823', 'IMG_1820', 'Kehidupan yang baik dan berkah'),
 ('IMG_1817', 'IMG_1816', 'Tidak adakah saya kejar, kenapa? (Hamba Allah)'),
]

# detik mulai papan diangkat (dari lembar 0,5 dtk); None = video hanya menulis, tanpa adegan membalik papan
FLIP = {'IMG_0366': 8.5, 'IMG_0343': 6.0, 'IMG_0336': 3.5, 'IMG_0333': 10.5, 'IMG_7537': 2.5, 'IMG_0284': 3.5,
        'IMG_7526': 9.5, 'IMG_1818': None, 'IMG_0345': 4.5, 'IMG_7520': 4.5, 'IMG_0364': 8.5, 'IMG_1835': 2.0,
        'IMG_7523': 18.0, 'IMG_0287': 4.5, 'IMG_1820': None, 'IMG_1816': None}
# posisi potong 9:16 dari foto 3:4 (0 = kiri, 0.5 = tengah, 1 = kanan), supaya papan utuh
X916 = {}

# Urutan carousel (revisi Dwi 6 Des 2026): cover = foto Jibri; foto Jibri muncul lagi di slide sebelum terakhir.
# Adilah (IMG_0367) pindah ke posisi Jibri semula (slide 5). Video tetap memakai URUTAN.
_u = [x[0] for x in URUTAN]
_u[0], _u[4] = 'IMG_7538', 'IMG_0367'
CAROUSEL = _u[:-1] + ['IMG_7538', _u[-1]]

# detik papan sudah menghadap kamera (akhir adegan membalik), dari lembar 0,5 dtk; None = file berakhir sebelum papan dibalik
HADAP = {'IMG_0366': 10.0, 'IMG_0343': 7.5, 'IMG_0336': 4.5, 'IMG_0333': 12.0, 'IMG_7537': 3.5, 'IMG_0284': 5.5,
         'IMG_7526': 12.0, 'IMG_1818': None, 'IMG_0345': 5.5, 'IMG_7520': 5.5, 'IMG_0364': 10.0, 'IMG_1835': 3.5,
         'IMG_7523': 19.5, 'IMG_0287': 5.5, 'IMG_1820': None, 'IMG_1816': None}
# akhir bagian menulis untuk video tanpa adegan membalik (sebelum orangnya berdiri/berhenti)
AKHIR_TULIS = {'IMG_1818': 6.8, 'IMG_1820': 13.5, 'IMG_1816': 7.2}
