#!/usr/bin/env python3
"""ID card karyawan: isi karyawan.csv (nama, jabatan, foto) lalu jalankan
    python3 buat.py            (atau: python3 buat.py daftar-lain.csv)
Hasil di folder hasil/: <nama>-depan.png, <nama>-depan.pdf, belakang.png, belakang.pdf.
Keputusan Dir 13 Des 2026, diusulkan Tika. Detail di README.md.
"""
import csv, html, json, os, re, subprocess, sys, unicodedata, urllib.request
from pathlib import Path

# ---- pengaturan brand (UPG Dental Care) ----
BRAND = 'upg'
UKURAN = (1712, 1080)        # piksel, mendatar
UKURAN_MM = (85.6, 54)       # kartu ID standar (CR80), mendatar
POTONG_LATAR = False         # UPG: foto asli apa adanya, dipotong tegak di dalam bingkai
# -----------------------------------------

DIR = Path(__file__).resolve().parent
TPL = DIR / 'template'
HASIL = DIR / 'hasil'
MODEL_URL = 'https://huggingface.co/onnx-community/BiRefNet_lite-ONNX/resolve/main/onnx/model.onnx'
MODEL = Path(os.environ.get('IDCARD_MODEL', Path.home() / '.cache' / 'idcard' / 'birefnet.onnx'))


def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def huruf_ruma(t):
    """Pedoman Ruma: tanpa huruf kapital semua. 'SRI SARTIKA DEWI' -> 'Sri Sartika Dewi'."""
    t = ' '.join(t.split())
    if t != t.upper():
        return t
    gelar = {'drg.', 'dr.'}
    kecil = {'dan', 'di', 'ke', 'untuk', '&'}
    kata = t.split(' ')
    return ' '.join(w.lower() if w.lower() in gelar or (i and w.lower() in kecil) else w[:1].upper() + w[1:].lower() for i, w in enumerate(kata))


def huruf_upg(t):
    return ' '.join(t.split()).upper()


def potong_latar(src, out):
    """Hapus latar dengan BiRefNet_lite (MIT), lalu potong ke batas badan. Wajah/piksel orang tidak diubah."""
    import numpy as np, onnxruntime as ort
    from PIL import Image
    if not MODEL.exists():
        MODEL.parent.mkdir(parents=True, exist_ok=True)
        print('Mengunduh model potong latar (sekali saja, ~220 MB)...')
        urllib.request.urlretrieve(MODEL_URL, MODEL)
    sess = ort.InferenceSession(str(MODEL), providers=['CPUExecutionProvider'])
    im = Image.open(src).convert('RGB')
    W, H = im.size
    x = np.asarray(im.resize((1024, 1024), Image.BICUBIC)).astype(np.float32) / 255.
    x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype(np.float32)
    y = sess.run(None, {sess.get_inputs()[0].name: x})[-1][0, 0]
    m = 1 / (1 + np.exp(-y)) if y.min() < 0 else y
    m = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    rgba = im.copy(); rgba.putalpha(m)
    a = np.asarray(m); ys, xs = np.where(a > 128)
    rgba.crop((max(xs.min() - 8, 0), max(ys.min() - 8, 0), min(xs.max() + 8, W), H)).save(out)


def isi(nama_tpl, data, out):
    t = (TPL / nama_tpl).read_text(encoding='utf-8')
    for k, v in data.items():
        t = t.replace('{{%s}}' % k, html.escape(v, quote=True))
    out.write_text(t, encoding='utf-8')


def main():
    daftar = Path(sys.argv[1]) if len(sys.argv) > 1 else DIR / 'karyawan.csv'
    HASIL.mkdir(exist_ok=True)
    rapi = huruf_ruma if BRAND == 'ruma' else huruf_upg
    jobs, sementara = [], []
    with open(daftar, newline='', encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            nama, jabatan, foto = r['nama'].strip(), r['jabatan'].strip(), r['foto'].strip()
            if not nama:
                continue
            s = slug(nama)
            foto = (daftar.parent / foto).resolve()
            if not foto.exists():
                sys.exit(f'Foto tidak ditemukan untuk {nama}: {foto}')
            if POTONG_LATAR:
                p = DIR / 'foto' / 'potong' / f'{s}.png'
                p.parent.mkdir(parents=True, exist_ok=True)
                if not p.exists() or p.stat().st_mtime < foto.stat().st_mtime:
                    print('Potong latar:', nama); potong_latar(foto, p)
                foto = p
            h = TPL / f'.isi-{s}.html'; sementara.append(h)
            isi('depan.html', {'NAMA': rapi(nama), 'JABATAN': rapi(jabatan), 'FOTO': foto.as_uri()}, h)
            jobs.append({'html': str(h), 'png': str(HASIL / f'{s}-depan.png'), 'pdf': str(HASIL / f'{s}-depan.pdf'),
                         'w': UKURAN[0], 'h': UKURAN[1], 'mm': UKURAN_MM})
    jobs.append({'html': str(TPL / 'belakang.html'), 'png': str(HASIL / 'belakang.png'), 'pdf': str(HASIL / 'belakang.pdf'),
                 'w': UKURAN[0], 'h': UKURAN[1], 'mm': UKURAN_MM})
    jf = HASIL / '.jobs.json'; jf.write_text(json.dumps(jobs))
    try:
        subprocess.run(['node', str(DIR / 'render.js'), str(jf)], check=True)
    finally:
        jf.unlink(missing_ok=True)
        for h in sementara:
            h.unlink(missing_ok=True)
    print(f'Selesai: {len(jobs) - 1} kartu depan + 1 belakang di {HASIL}')


if __name__ == '__main__':
    main()
