"""Cek area aman video vertikal (UPG, Ruma, GrowWith).

Aturan (panduan-visual-terpadu §8, kanvas 1080x1920):
  kosongkan 250 px atas, 400 px bawah, 120 px kanan -> teks penting di y 250-1520.
Ukuran lain diskalakan proporsional.

Pakai:
  python3 .claude/skills/panduan-visual-terpadu/scripts/cek_area_aman.py video.mp4   (butuh Pillow + ffmpeg)
      -> video-area-aman.jpg di sebelah video: semua potongan gambar dalam satu lembar,
         area terlarang diarsir merah. Teks yang menyentuh arsir merah harus digeser.
  ... cek_area_aman.py --bingkai keluar.png
      -> bingkai pemandu PNG transparan 1080x1920 untuk ditumpuk di CapCut/Canva
         (hapus/sembunyikan lapisan ini sebelum ekspor).
Opsi: --tiap 1.5 (detik antar potongan, bawaan otomatis ±16 potongan), --kolom 4.
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

W0, H0 = 1080, 1920
ATAS, BAWAH, KANAN = 250, 400, 120
MERAH = (230, 40, 40)


def zona(w, h):
    s = h / H0
    sx = w / W0
    return int(ATAS * s), int(h - BAWAH * s), int(w - KANAN * sx)


def font(ukuran):
    for f in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/System/Library/Fonts/Supplemental/Arial.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, ukuran)
    return ImageFont.load_default()


def arsir(img, alfa=110):
    w, h = img.size
    atas, bawah, kanan = zona(w, h)
    lap = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lap)
    isi = MERAH + (alfa,)
    d.rectangle([0, 0, w, atas], fill=isi)
    d.rectangle([0, bawah, w, h], fill=isi)
    d.rectangle([kanan, atas, w, bawah], fill=isi)
    tebal = max(2, w // 270)
    d.rectangle([0, atas, kanan, bawah], outline=(40, 220, 90, 255), width=tebal)
    return Image.alpha_composite(img.convert("RGBA"), lap)


def bingkai(keluar):
    img = Image.new("RGBA", (W0, H0), (0, 0, 0, 0))
    img = arsir(img, alfa=120)
    d = ImageDraw.Draw(img)
    f = font(44)
    d.text((40, 90), "JANGAN TARUH TEKS (tombol atas)", fill="white", font=f)
    d.text((40, H0 - 260), "JANGAN TARUH TEKS", fill="white", font=f)
    d.text((40, H0 - 200), "(caption, nama akun, musik)", fill="white", font=f)
    d.text((60, ATAS + 30), "AREA AMAN y 250-1520", fill=(40, 220, 90, 255), font=f)
    img.save(keluar)
    print("Bingkai:", keluar)


def info(video):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=width,height:format=duration",
                        "-of", "json", video], capture_output=True, text=True, check=True)
    j = json.loads(o.stdout)
    s = j["streams"][0]
    return s["width"], s["height"], float(j["format"]["duration"])


def cek(video, tiap, kolom):
    w, h, dur = info(video)
    if tiap is None:
        tiap = max(0.5, round(dur / 16, 2))
    waktu = [round(t, 2) for t in [i * tiap for i in range(int(dur / tiap) + 1)] if t < dur - 0.05]
    if dur - 0.3 not in waktu:
        waktu.append(round(max(0, dur - 0.3), 2))  # gambar terakhir (end card)
    lebar = 300
    tinggi = int(lebar * h / w)
    sel = []
    tmp = tempfile.mkdtemp()
    try:
        for i, t in enumerate(waktu):
            p = os.path.join(tmp, f"{i:03d}.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video,
                            "-frames:v", "1", p], check=True)
            if not os.path.exists(p):
                continue
            g = arsir(Image.open(p)).resize((lebar, tinggi))
            d = ImageDraw.Draw(g)
            d.rectangle([0, 0, 92, 30], fill=(0, 0, 0, 200))
            d.text((6, 4), f"{t:05.1f}s", fill="white", font=font(20))
            sel.append(g)
    finally:
        shutil.rmtree(tmp)
    baris = math.ceil(len(sel) / kolom)
    jarak, kepala = 8, 60
    lembar = Image.new("RGB", (kolom * (lebar + jarak) + jarak,
                               baris * (tinggi + jarak) + jarak + kepala), (24, 24, 24))
    d = ImageDraw.Draw(lembar)
    d.text((jarak, 14), f"{os.path.basename(video)}  {w}x{h}  {dur:.1f} dtk  |  "
                        "merah = jangan ada teks, hijau = area aman", fill="white", font=font(24))
    for i, g in enumerate(sel):
        x = jarak + (i % kolom) * (lebar + jarak)
        y = kepala + jarak + (i // kolom) * (tinggi + jarak)
        lembar.paste(g.convert("RGB"), (x, y))
    keluar = os.path.splitext(video)[0] + "-area-aman.jpg"
    lembar.save(keluar, quality=88)
    if abs(w / h - 9 / 16) > 0.01:
        print(f"PERINGATAN: rasio {w}x{h} bukan 9:16, zona diskalakan kira-kira.")
    print(f"{len(sel)} potongan -> {keluar}")
    return keluar


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("video", nargs="?")
    a.add_argument("--bingkai")
    a.add_argument("--tiap", type=float)
    a.add_argument("--kolom", type=int, default=4)
    x = a.parse_args()
    if x.bingkai:
        bingkai(x.bingkai)
    if x.video:
        cek(x.video, x.tiap, x.kolom)
    if not (x.video or x.bingkai):
        a.print_help()
        sys.exit(1)
