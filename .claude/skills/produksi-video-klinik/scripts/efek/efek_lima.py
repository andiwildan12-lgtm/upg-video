"""Lima efek video siap pakai untuk UPG dan Ruma (dari video contoh 5 efek, 12 Des 2026).

Efek (satu klip per panggilan, hasil 1080x1920 30 fps, suara asli klip ikut):
  zoom       Digital zoom: gambar mendekat sebentar tepat di kata kunci, kata kunci muncul membesar.
  checklist  Kartu daftar di atas footage buram; langkah muncul dan dicentang satu per satu.
  ponsel     Phone mockup: footage tampil di dalam bingkai HP di atas latar footage buram.
  sampul     Cover story: footage jadi sampul majalah (judul besar, baris sampul, nama, edisi).
  mundur     Pull-back reveal: mulai sangat dekat di satu detail, mundur pelan ke gambar utuh.

Gaya ikut brand (--brand upg | ruma): warna, huruf, dan logo diambil dari skill brand di repo ini
(UPG: upg-video/assets, Ruma: ruma-dental-video/assets/penutup). Jalankan di repo brand-nya.

Pakai (dari folder utama repo):
  python3 -I .claude/skills/produksi-video-klinik/scripts/efek/efek_lima.py zoom --brand upg \
      -i bahan/klip.mp4 -o out/efek-zoom.mp4 --dari 12.4 --durasi 4 \
      --ketuk 2.1 --titik 560,700 --kalimat "Kapan terakhir kamu *scaling?*"
  ... checklist --brand ruma -i k.mp4 -o c.mp4 --judul "tanda perlu scaling" \
      --langkah "Gusi mudah berdarah|Bau mulut terus muncul|Ada karang di gigi"
  ... ponsel   --brand upg  -i k.mp4 -o p.mp4 --teks "Intip *ruang perawatan*"
  ... sampul   --brand upg  -i k.mp4 -o s.mp4 --masthead SENYUM --kicker "edisi takut dibius" \
      --judul "Digigit semut, bukan harimau" --nama "drg. Nama" --edisi "EDISI DES 2026"
  ... mundur   --brand ruma -i k.mp4 -o m.mp4 --titik 450,560 --teks "tim dokter kami *siap bantu*"
Pratinjau untuk papan gambar (PNG, tanpa render video): tambah --pratinjau 0.5,2,3.5

Teks: *kata* = kata kunci (UPG oranye, Ruma blok turquoise). Semua teks diletakkan di area aman
(y 250-1520, kanan 120 px kosong). Setelah dipakai di video final tetap jalankan
panduan-visual-terpadu/scripts/cek_area_aman.py. Footage iPhone HDR otomatis diubah ke SDR bt709.
Butuh: Python 3 + Pillow + numpy, ffmpeg dengan zscale (untuk footage HDR).
"""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
SKILLS = Path(__file__).resolve().parents[3]
TM = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
AMAN_ATAS, AMAN_BAWAH, AMAN_KANAN = 250, 1520, 960


# ---------------- brand ----------------
def brand(nama):
    if nama == "upg":
        a = SKILLS / "upg-video/assets"
        b = dict(
            nama="upg", aksen=(250, 114, 9), aksen_tua=(207, 101, 21), gelap=(42, 42, 42), kertas=(255, 253, 247),
            teks=(255, 255, 255), garis=(20, 20, 20),
            f_judul=a / "poppins-latin-800-normal.woff2", f_tebal=a / "poppins-latin-700-normal.woff2",
            f_isi=a / "courier-prime-latin-700-normal.woff2", f_mast=a / "alfa-slab-one-latin-400-normal.woff2",
            f_serif=a / "instrument-serif-latin-400-italic.woff2",
            logo=a / "logo-upg-mendatar.png", logo_xy=(60, 160), logo_w=270, logo_h=None,
            ponsel_bingkai=(20, 20, 22), ponsel_tepi=(90, 90, 95), kilat=True,
        )
    elif nama == "ruma":
        a = SKILLS / "ruma-dental-video/assets/penutup"
        b = dict(
            nama="ruma", aksen=(40, 205, 189), aksen_tua=(40, 205, 189), gelap=(53, 75, 73), kertas=(255, 255, 255),
            abu=(84, 102, 93), mint=(232, 248, 246), teks=(53, 75, 73), garis=None,
            f_judul=a / "montserrat-latin-700-normal.woff2", f_tebal=a / "montserrat-latin-600-normal.woff2",
            f_isi=a / "montserrat-latin-600-normal.woff2", f_mast=a / "montserrat-latin-700-normal.woff2",
            f_serif=a / "montserrat-latin-500-normal.woff2",
            logo=a / "logo.png", logo_xy=(72, 262), logo_w=None, logo_h=72,
            ponsel_bingkai=(244, 247, 246), ponsel_tepi=(200, 208, 205), kilat=False,
        )
    else:
        sys.exit("--brand harus upg atau ruma")
    hilang = [str(p) for k, p in b.items() if k.startswith("f_") or k == "logo" if not Path(p).exists()]
    if hilang:
        sys.exit("File brand tidak ditemukan (jalankan di repo brand yang benar):\n  " + "\n  ".join(hilang))
    return b


_fc = {}
def font(path, size):
    k = (str(path), int(size))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(str(path), max(8, int(size)))
    return _fc[k]


# ---------------- gerak ----------------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(t): t = clamp(t); return 1 - (1 - t) ** 3
def ease_io(t): t = clamp(t); return t * t * (3 - 2 * t)
def back_out(t):
    t = clamp(t); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


# ---------------- teks ----------------
def pecah(teks):
    """'Kapan *scaling?*' -> [('Kapan', False), ('scaling?', True)]"""
    out, key = [], False
    for bagian in teks.split("*"):
        for w in bagian.split():
            out.append((w, key))
        key = not key
    return out


def baris(kata, f, lebar):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines, cur = [], []
    for w in kata:
        coba = cur + [w]
        if cur and d.textlength(" ".join(x[0] for x in coba), font=f) > lebar:
            lines.append(cur); cur = [w]
        else:
            cur = coba
    if cur: lines.append(cur)
    return lines


def label(B, teks, ukuran=64, lebar=820, rata="tengah"):
    """Teks jadi gambar RGBA bergaya brand. UPG: putih bergaris gelap + kata kunci oranye (subtitle S1).
    Ruma: kotak putih 96% per baris, teks Deep Teal, kata kunci berblok turquoise."""
    if B["nama"] == "ruma":
        ukuran = int(ukuran * 0.82)  # Ruma lebih tenang: huruf sedikit lebih kecil
    f = font(B["f_judul"], ukuran)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    kata = pecah(teks)
    if B["nama"] == "upg":
        sw = max(4, ukuran // 9)
        lines = baris(kata, f, lebar - 2 * sw)
        lh = int(ukuran * 1.18)
        wmax = max(d0.textlength(" ".join(x[0] for x in ln), font=f) for ln in lines)
        img = Image.new("RGBA", (int(wmax) + 4 * sw, lh * len(lines) + 4 * sw), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for i, ln in enumerate(lines):
            lw = d0.textlength(" ".join(x[0] for x in ln), font=f)
            x = 2 * sw + ((wmax - lw) / 2 if rata == "tengah" else 0)
            y = 2 * sw + i * lh
            for w, key in ln:
                d.text((x, y), w, font=f, fill=B["aksen"] if key else B["teks"], stroke_width=sw, stroke_fill=B["garis"])
                x += d0.textlength(w + " ", font=f)
        return img
    # Ruma
    px, py, r = int(ukuran * 0.42), int(ukuran * 0.24), int(ukuran * 0.26)
    lines = baris(kata, f, lebar - 2 * px)
    lh = int(ukuran * 1.25) + 2 * py
    gap = int(ukuran * 0.14)
    lws = [d0.textlength(" ".join(x[0] for x in ln), font=f) for ln in lines]
    wmax = max(lws)
    img = Image.new("RGBA", (int(wmax) + 2 * px + 8, (lh + gap) * len(lines)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, (ln, lw) in enumerate(zip(lines, lws)):
        x0 = (wmax - lw) / 2 if rata == "tengah" else 0
        y0 = i * (lh + gap)
        d.rounded_rectangle((x0, y0, x0 + lw + 2 * px, y0 + lh), r, fill=(255, 255, 255, 245))
        x = x0 + px
        for w, key in ln:
            ww = d0.textlength(w, font=f)
            if key:
                d.rounded_rectangle((x - 10, y0 + py * 0.55, x + ww + 10, y0 + lh - py * 0.55), int(r * 0.7), fill=B["aksen"] + (255,))
            d.text((x, y0 + py + ukuran * 0.08), w, font=f, fill=B["gelap"])
            x += d0.textlength(w + " ", font=f)
    return img


def tempel(base, img, cx, cy, skala=1.0, alpha=1.0, jangkar="tengah"):
    """Tempel gambar RGBA ke base (RGBA). jangkar 'bawah' = cy adalah batas bawah."""
    if alpha <= 0 or skala <= 0: return
    if abs(skala - 1) > 1e-3:
        img = img.resize((max(1, int(img.width * skala)), max(1, int(img.height * skala))), Image.BICUBIC)
    if alpha < 1:
        a = img.getchannel("A").point(lambda v: int(v * alpha))
        img = img.copy(); img.putalpha(a)
    x = int(cx - img.width / 2) if cx is not None else 0
    y = int(cy - img.height) if jangkar == "bawah" else int(cy - img.height / 2)
    base.alpha_composite(img, (max(0, x), max(0, y)))


def logo(B):
    lg = Image.open(B["logo"]).convert("RGBA")
    if B["logo_w"]:
        lg = lg.resize((B["logo_w"], int(lg.height * B["logo_w"] / lg.width)), Image.LANCZOS)
    else:
        lg = lg.resize((int(lg.width * B["logo_h"] / lg.height), B["logo_h"]), Image.LANCZOS)
    pad = 24
    kanvas = Image.new("RGBA", (lg.width + 2 * pad, lg.height + 2 * pad), (0, 0, 0, 0))
    bayang = Image.new("RGBA", kanvas.size, (0, 0, 0, 0))
    bayang.paste((0, 0, 0, 115), (pad, pad + 2), lg.getchannel("A"))
    kanvas.alpha_composite(bayang.filter(ImageFilter.GaussianBlur(5)))
    kanvas.alpha_composite(lg, (pad, pad))
    return kanvas, (B["logo_xy"][0] - pad, B["logo_xy"][1] - pad)


# ---------------- gambar ----------------
def potong_zoom(fr, z, cx, cy, k):
    """fr berukuran (W*k, H*k). Ambil kotak zoom z di titik (cx,cy) koordinat 1080x1920 -> W x H."""
    fw, fh = fr.size
    cw, ch = fw / z, fh / z
    x0 = clamp(cx * k - cw / 2, 0, fw - cw); y0 = clamp(cy * k - ch / 2, 0, fh - ch)
    return fr.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def buram(img, terang=0.55):
    s = img.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    return Image.blend(Image.new("RGB", (W, H), (12, 18, 20)), s, terang)


def topeng_bulat(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m


def gradasi(atas=0, bawah=0, batas_atas=820, batas_bawah=1300):
    g = Image.new("L", (1, H))
    for y in range(H):
        v = 0
        if y < batas_atas: v = int(atas * (1 - y / batas_atas))
        if y > batas_bawah: v = max(v, int(bawah * (y - batas_bawah) / (H - batas_bawah)))
        g.putpixel((0, y), v)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    lay.putalpha(g.resize((W, H)))
    return lay


# ---------------- efek ----------------
class Efek:
    zoom_maks = 1.0  # kebutuhan ketajaman sumber

    def __init__(self, B, a):
        self.B, self.a = B, a

    def durasi(self): return self.a.durasi or 4.0
    def frame(self, fr, t, k): raise NotImplementedError


class Zoom(Efek):
    """Digital zoom: denyut zoom di kata kunci (masuk 0,2 dtk, kembali 0,35 dtk), tanpa bunyi."""
    def __init__(self, B, a):
        super().__init__(B, a)
        self.ketuk = [float(x) for x in (a.ketuk or "1.5").split(",")]
        self.besar = clamp(a.besar, 1.05, 1.3)
        self.titik = titik(a.titik, (540, 760))
        self.zoom_maks = self.besar
        self.lbl = label(B, a.kalimat, 72, 820) if a.kalimat else None

    def frame(self, fr, t, k):
        z = 1.0
        for b in self.ketuk:
            if b <= t < b + 0.2: z = max(z, 1 + (self.besar - 1) * ease_out((t - b) / 0.2))
            elif b + 0.2 <= t < b + 0.55: z = max(z, self.besar - (self.besar - 1) * ease_io((t - b - 0.2) / 0.35))
        img = potong_zoom(fr, z, *self.titik, k).convert("RGBA")
        if self.lbl is not None:
            t0 = self.ketuk[0]
            if t >= t0 - 0.05:
                s = 0.7 + 0.3 * back_out((t - t0 + 0.05) / 0.22)
                tempel(img, self.lbl, W / 2, AMAN_BAWAH, s, clamp((t - t0 + 0.05) / 0.12), "bawah")
        return img


class Checklist(Efek):
    def __init__(self, B, a):
        super().__init__(B, a)
        self.langkah = [x.strip() for x in (a.langkah or "Langkah satu|Langkah dua|Langkah tiga").split("|") if x.strip()]
        if not 2 <= len(self.langkah) <= 6:
            sys.exit("--langkah berisi 2-6 langkah, dipisah |")
        self.mulai, self.jeda = a.mulai, a.jeda

    def durasi(self):
        return self.a.durasi or round(self.mulai + len(self.langkah) * self.jeda + 1.2, 2)

    def kartu(self, t):
        B, upg = self.B, self.B["nama"] == "upg"
        lebar = 820
        f_j = font(B["f_judul"], 44 if upg else 46)
        f_i = font(B["f_isi"], 50 if upg else 48)
        lh = 92
        judul = (self.a.judul or ("PROSES" if upg else "langkahnya")).strip()
        isi_lines = [baris(pecah(x), f_i, lebar - 160) for x in self.langkah]
        tinggi = 44 + 70 + sum(max(1, len(l)) * 62 + 30 for l in isi_lines) + 40
        card = Image.new("RGBA", (lebar, tinggi), (0, 0, 0, 0))
        d = ImageDraw.Draw(card)
        if upg:
            d.rectangle((0, 0, lebar - 1, tinggi - 1), fill=B["kertas"] + (255,))
            d.text((50, 44), judul.upper(), font=f_j, fill=B["aksen"])
        else:
            d.rounded_rectangle((0, 0, lebar - 1, tinggi - 1), 40, fill=(255, 255, 255, 245))
            d.text((50, 44), judul, font=f_j, fill=B["gelap"])
        y = 44 + 70 + 10
        for i, (teks, lines) in enumerate(zip(self.langkah, isi_lines)):
            tk = self.mulai + i * self.jeda
            p = ease_out((t - tk) / 0.3)
            h_item = max(1, len(lines)) * 62
            if p > 0:
                al = int(255 * p)
                x = 50 - (1 - p) * 40
                kotak = (x, y + 4, x + 56, y + 60)
                cek = clamp((t - tk - 0.25) / 0.25)
                warna = B["aksen"] if not upg or cek > 0 else (170, 170, 170)
                d.rounded_rectangle(kotak, 6 if upg else 14, outline=warna + (al,), width=5,
                                    fill=(B["aksen"] + (al,)) if cek > 0 else None)
                if cek > 0:  # centang tergambar
                    p1, p2, p3 = (x + 13, y + 33), (x + 25, y + 46), (x + 45, y + 18)
                    if cek < 0.4:
                        e = (p1[0] + (p2[0] - p1[0]) * cek / 0.4, p1[1] + (p2[1] - p1[1]) * cek / 0.4)
                        d.line([p1, e], fill=(255, 255, 255, 255), width=8)
                    else:
                        r = (cek - 0.4) / 0.6
                        d.line([p1, p2, (p2[0] + (p3[0] - p2[0]) * r, p2[1] + (p3[1] - p2[1]) * r)],
                               fill=(255, 255, 255, 255), width=8, joint="curve")
                warna_teks = (B["gelap"] if upg else B["gelap"]) + (al,)
                for j, ln in enumerate(lines):
                    s = " ".join(w for w, _ in ln)
                    yy = y + j * 62
                    d.text((x + 86, yy + 2), s, font=f_i, fill=warna_teks)
                    if upg and cek >= 1:
                        lw = d.textlength(s, font=f_i)
                        d.line((x + 86, yy + 34, x + 86 + lw, yy + 34), fill=B["aksen"] + (170,), width=5)
            y += h_item + 30
        return card

    def frame(self, fr, t, k):
        img = buram(fr.resize((W, H)) if k != 1 else fr, 0.6).convert("RGBA")
        a = ease_out(t / 0.35)
        card = self.kartu(t)
        if a < 1:
            card.putalpha(card.getchannel("A").point(lambda v: int(v * a)))
        bayang = Image.new("RGBA", (card.width + 120, card.height + 120), (0, 0, 0, 0))
        ImageDraw.Draw(bayang).rectangle((60, 75, 60 + card.width, 75 + card.height), fill=(0, 0, 0, int(110 * a)))
        bayang = bayang.filter(ImageFilter.GaussianBlur(22))
        y0 = int(clamp(AMAN_BAWAH - card.height - 40, 360, 470) + (1 - a) * 60)
        if self.B["nama"] == "upg":
            card = card.rotate(1.2, Image.BICUBIC, expand=True)
            bayang = bayang.rotate(1.2, Image.BICUBIC, expand=True)
        x0 = 110
        img.alpha_composite(bayang, (x0 - 60, y0 - 60))
        img.alpha_composite(card, (x0, y0))
        return img


class Ponsel(Efek):
    def __init__(self, B, a):
        super().__init__(B, a)
        self.lbl = label(B, a.teks, 64, 820) if a.teks else None

    def frame(self, fr, t, k):
        B = self.B
        if k != 1: fr = fr.resize((W, H), Image.LANCZOS)
        img = buram(fr, 0.5).convert("RGBA")
        sw_, sh_ = 580, 1030
        bez = 20
        ph = Image.new("RGBA", (sw_ + 2 * bez, sh_ + 2 * bez), (0, 0, 0, 0))
        d = ImageDraw.Draw(ph)
        d.rounded_rectangle((0, 0, ph.width - 1, ph.height - 1), 76, fill=B["ponsel_bingkai"] + (255,),
                            outline=B["ponsel_tepi"] + (255,), width=4)
        ph.paste(fr.resize((sw_, sh_), Image.LANCZOS), (bez, bez), topeng_bulat((sw_, sh_), 56))
        d.rounded_rectangle((ph.width / 2 - 85, bez + 14, ph.width / 2 + 85, bez + 52), 19, fill=(0, 0, 0, 255))
        s = 0.82 + 0.18 * back_out(t / 0.45)
        pw, phh = int(ph.width * s), int(ph.height * s)
        ph = ph.resize((pw, phh), Image.BICUBIC)
        top = 330 + (sh_ + 2 * bez - phh) // 2
        bayang = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(bayang).rounded_rectangle((W / 2 - pw / 2 + 10, top + 30, W / 2 + pw / 2 + 10, top + phh + 30), 80,
                                                 fill=(0, 0, 0, 140))
        img.alpha_composite(bayang.filter(ImageFilter.GaussianBlur(30)))
        img.alpha_composite(ph, (int(W / 2 - pw / 2), top))
        if self.lbl is not None and t > 0.35:
            tempel(img, self.lbl, W / 2, AMAN_BAWAH, 1.0, clamp((t - 0.35) / 0.25), "bawah")
        return img


class Sampul(Efek):
    def __init__(self, B, a):
        super().__init__(B, a)
        upg = B["nama"] == "upg"
        terang = a.teks_terang
        self.lapis = []  # (gambar, x, y, waktu_muncul)
        mast = a.masthead or ("SENYUM" if upg else "senyum")
        fm = font(B["f_mast"], 168 if upg else 150)
        d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
        while d0.textlength(mast, font=fm) > 800 and fm.size > 80:
            fm = font(B["f_mast"], fm.size - 8)
        im = Image.new("RGBA", (int(d0.textlength(mast, font=fm)) + 40, int(fm.size * 1.3)), (0, 0, 0, 0))
        warna_m = B["aksen"] if upg else ((255, 255, 255) if terang else B["gelap"])
        ImageDraw.Draw(im).text((20, 0), mast, font=fm, fill=warna_m)
        self.lapis.append((self._bayang(im), W / 2 - (im.width + 40) / 2, 290, 0.0))
        y = 300 + im.height + 30
        if a.kicker:
            fk = font(B["f_serif"], 48 if upg else 40)
            warna_k = (255, 255, 255) if terang else (B["aksen_tua"] if upg else B["abu"])
            k_im = teks_gambar(a.kicker, fk, warna_k, 560)
            self.lapis.append((self._bayang(k_im, 0.5 if terang else 0), 90, y, 0.35)); y += k_im.height + 6
        if a.judul:
            if upg and not terang:
                j_im = teks_gambar(a.judul, font(B["f_judul"], 62), B["gelap"], 520)
            elif upg:
                j_im = label(B, a.judul, 62, 560, "kiri")
            else:
                j_im = label(B, a.judul, 50, 600, "kiri")
            self.lapis.append((j_im, 90, y, 0.5))
        if a.nama:
            fn = font(B["f_judul"], 72 if upg else 52)
            if upg:
                n_im = label(B, a.nama, 72, 700)
                if a.peran:
                    p_im = teks_gambar(a.peran, font(B["f_serif"], 46), (255, 255, 255), 700, garis=4)
                    n_im = tumpuk(n_im, p_im)
            else:
                n_im = label(B, a.nama + ("  " + a.peran if a.peran else ""), 46, 700)
            self.lapis.append((n_im, AMAN_KANAN - n_im.width, 1330 - n_im.height, 0.8))
        if a.edisi:
            fe = font(B["f_tebal"], 30)
            e_im = Image.new("RGBA", (int(d0.textlength(a.edisi, font=fe)) + 32, 50), B["gelap"] + (255,))
            ImageDraw.Draw(e_im).text((16, 8), a.edisi, font=fe, fill=(255, 255, 255))
            self.lapis.append((e_im, 110, 1440, 0.8))
        self.kilat = B["kilat"] if a.kilat is None else a.kilat

    def _bayang(self, im, kuat=0.25):
        if kuat <= 0: return im
        out = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0))
        sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
        sh.paste((0, 0, 0, int(255 * kuat)), (20, 26), im.getchannel("A"))
        out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
        out.alpha_composite(im, (20, 20))
        return out

    def frame(self, fr, t, k):
        dur = self.durasi()
        img = potong_zoom(fr, 1.0 + 0.05 * t / dur, 540, 900, k).convert("RGBA")
        for im, x, y, tm in self.lapis:
            p = ease_out((t - 0.3 - tm) / 0.4)
            if p > 0:
                lay = im if p >= 1 else im.copy()
                if p < 1: lay.putalpha(im.getchannel("A").point(lambda v: int(v * p)))
                img.alpha_composite(lay, (int(x), int(y + (1 - p) * 20)))
        if self.kilat and t < 0.12:
            img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 1 - t / 0.12)
        return img


class Mundur(Efek):
    """Pull-back reveal: tahan 0,3 dtk di detail, mundur ke 1x dalam --lama detik (kurva pangkat 3)."""
    def __init__(self, B, a):
        super().__init__(B, a)
        self.mulai_z = clamp(a.zoom_awal, 1.3, 3.0)
        self.zoom_maks = self.mulai_z
        self.titik = titik(a.titik, (540, 900))
        self.lama = a.lama
        self.lbl = label(B, a.teks, 72, 820) if a.teks else None

    def durasi(self): return self.a.durasi or round(0.3 + self.lama + 1.2, 2)

    def frame(self, fr, t, k):
        u = clamp((t - 0.3) / self.lama)
        q = (1 - u) ** 3
        z = 1 + (self.mulai_z - 1) * q
        cx = W / 2 + (self.titik[0] - W / 2) * q
        cy = H / 2 + (self.titik[1] - H / 2) * q
        img = potong_zoom(fr, z, cx, cy, k).convert("RGBA")
        if self.lbl is not None:
            tl = 0.3 + self.lama * 0.75
            p = ease_out((t - tl) / 0.4)
            if p > 0:
                tempel(img, self.lbl, W / 2, AMAN_BAWAH + (1 - p) * 30, 1.0, p, "bawah")
        return img


def teks_gambar(teks, f, warna, lebar, garis=0):
    lines = baris([(w, False) for w in teks.split()], f, lebar)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    lh = int(f.size * 1.15)
    wmax = max(d0.textlength(" ".join(w for w, _ in ln), font=f) for ln in lines)
    im = Image.new("RGBA", (int(wmax) + 2 * garis + 4, lh * len(lines) + 2 * garis + int(f.size * 0.3)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        d.text((garis, garis + i * lh), " ".join(w for w, _ in ln), font=f, fill=warna,
               stroke_width=garis, stroke_fill=(20, 20, 20))
    return im


def tumpuk(a, b):
    im = Image.new("RGBA", (max(a.width, b.width), a.height + b.height), (0, 0, 0, 0))
    im.alpha_composite(a, (im.width - a.width, 0)); im.alpha_composite(b, (im.width - b.width, a.height))
    return im


def titik(s, bawaan):
    if not s: return bawaan
    x, y = (float(v) for v in s.split(","))
    return x, y


EFEK = {"zoom": Zoom, "checklist": Checklist, "ponsel": Ponsel, "sampul": Sampul, "mundur": Mundur}


# ---------------- baca / tulis ----------------
def probe(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", src],
                       capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd: rot = abs(int(sd["rotation"]))
    w, h = int(v["width"]), int(v["height"])
    if rot in (90, 270): w, h = h, w
    return dict(w=w, h=h, hdr=v.get("color_transfer") in ("arib-std-b67", "smpte2084"),
                audio=any(s["codec_type"] == "audio" for s in j["streams"]), dur=float(j["format"].get("duration", 0)))


def vf(info, k):
    ww, hh = int(W * k) // 2 * 2, int(H * k) // 2 * 2
    s = f"scale={ww}:{hh}:force_original_aspect_ratio=increase:flags=lanczos,crop={ww}:{hh},fps={FPS},format=rgb24"
    return (TM + "," + s) if info["hdr"] else s


def baca(src, dari, dur, info, k, frames=None):
    ww, hh = int(W * k) // 2 * 2, int(H * k) // 2 * 2
    cmd = ["ffmpeg", "-v", "error", "-ss", str(dari), "-t", str(dur), "-i", src, "-vf", vf(info, k),
           *(["-frames:v", str(frames)] if frames else []), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = ww * hh * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield Image.frombuffer("RGB", (ww, hh), b, "raw", "RGB", 0, 1).copy()
    p.wait()


def satu_frame(src, t, info, k):
    got = list(baca(src, t, 0.2, info, k, frames=1))
    if got:
        return got[0]
    sys.exit(f"Tidak ada gambar di detik {t}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("efek", choices=EFEK)
    ap.add_argument("--brand", required=True, choices=["upg", "ruma"])
    ap.add_argument("-i", dest="src", required=True, help="klip footage (boleh HDR iPhone)")
    ap.add_argument("-o", dest="out", required=True, help="hasil .mp4 (atau awalan nama PNG saat --pratinjau)")
    ap.add_argument("--dari", type=float, default=0.0, help="detik mulai di klip sumber")
    ap.add_argument("--durasi", type=float, default=None, help="panjang hasil (bawaan menurut efek)")
    ap.add_argument("--tanpa-logo", action="store_true", help="tanpa logo pojok (bila logo dipasang di tahap lain)")
    ap.add_argument("--tanpa-suara", action="store_true", help="ganti suara klip dengan hening")
    ap.add_argument("--pratinjau", default=None, help="daftar detik, mis. 0.5,2,3.5 -> PNG untuk papan gambar")
    # zoom / mundur
    ap.add_argument("--ketuk", help="zoom: detik kata kunci diucapkan, mis. 2.1 atau 2.1,3.4")
    ap.add_argument("--titik", help="zoom/mundur: titik fokus x,y di bingkai 1080x1920")
    ap.add_argument("--besar", type=float, default=1.22, help="zoom: besar denyut 1,05-1,3 (bawaan 1,22)")
    ap.add_argument("--zoom-awal", type=float, default=2.6, help="mundur: zoom awal 1,3-3 (bawaan 2,6)")
    ap.add_argument("--kalimat", help="zoom: teks bawah, *kata* = kata kunci")
    ap.add_argument("--lama", type=float, default=3.0, help="mundur: lama gerak mundur (dtk)")
    ap.add_argument("--teks", help="ponsel/mundur: teks bawah, *kata* = kata kunci")
    # checklist
    ap.add_argument("--judul", help="checklist: judul kartu · sampul: judul sampul")
    ap.add_argument("--langkah", help="checklist: 2-6 langkah dipisah |")
    ap.add_argument("--mulai", type=float, default=0.7, help="checklist: detik langkah pertama muncul")
    ap.add_argument("--jeda", type=float, default=0.9, help="checklist: jarak antarlangkah (dtk)")
    # sampul
    ap.add_argument("--masthead", help="sampul: nama majalah (UPG bawaan SENYUM, Ruma 'senyum')")
    ap.add_argument("--kicker", help="sampul: baris kecil miring di atas judul")
    ap.add_argument("--nama", help="sampul: nama dokter, mis. 'drg. Nama' (yang sudah dikonfirmasi saja)")
    ap.add_argument("--peran", help="sampul: keterangan di bawah nama (hanya yang sudah dikonfirmasi)")
    ap.add_argument("--edisi", help="sampul: label edisi, mis. 'EDISI DES 2026'")
    ap.add_argument("--teks-terang", action="store_true", help="sampul: teks putih untuk dinding gelap")
    ap.add_argument("--kilat", dest="kilat", action="store_true", default=None, help="sampul: kilat kamera di awal")
    ap.add_argument("--tanpa-kilat", dest="kilat", action="store_false")
    a = ap.parse_args()

    B = brand(a.brand)
    ef = EFEK[a.efek](B, a)
    info = probe(a.src)
    dur = ef.durasi()
    if info["dur"] and a.dari + dur > info["dur"] + 0.05:
        print(f"peringatan: klip hanya {info['dur']:.1f} dtk; frame terakhir ditahan sampai {dur:.1f} dtk", file=sys.stderr)
    sumber_k = min(info["w"] / W, info["h"] / H)
    k = max(1.0, min(ef.zoom_maks, sumber_k))
    if ef.zoom_maks > 1.3 and sumber_k < ef.zoom_maks * 0.8:
        print(f"peringatan: sumber {info['w']}x{info['h']} kurang tajam untuk zoom {ef.zoom_maks:.1f}x; "
              f"pakai rekaman 4K atau kecilkan --zoom-awal/--besar", file=sys.stderr)
    lg = None if a.tanpa_logo else logo(B)

    def selesai(img):
        if lg: img.alpha_composite(lg[0], lg[1])
        return img.convert("RGB")

    if a.pratinjau:
        stem = Path(a.out).with_suffix("")
        for ts in a.pratinjau.split(","):
            t = float(ts)
            fr = satu_frame(a.src, a.dari + t, info, k)
            p = Path(f"{stem}-{a.efek}-{t:.1f}s.png")
            selesai(ef.frame(fr, t, k)).save(p)
            print(p)
        return

    n = int(round(dur * FPS))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if info["audio"] and not a.tanpa_suara:
        cmd += ["-ss", str(a.dari), "-t", str(dur), "-i", a.src, "-map", "0:v", "-map", "1:a", "-af", "apad"]
    else:
        cmd += ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a"]
    cmd += ["-t", str(dur), "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "160k", "-movflags", "+faststart", a.out]
    wr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last, i = None, 0
    for fr in baca(a.src, a.dari, dur, info, k, frames=n):
        wr.stdin.write(selesai(ef.frame(fr, i / FPS, k)).tobytes()); last = fr; i += 1
    if last is None: sys.exit("Klip tidak terbaca")
    while i < n:
        wr.stdin.write(selesai(ef.frame(last, i / FPS, k)).tobytes()); i += 1
    wr.stdin.close(); wr.wait()
    if wr.returncode: sys.exit("ffmpeg gagal menulis hasil")
    print(f"{a.out}  ({dur:.1f} dtk, {n} frame, brand {a.brand}{', HDR->SDR' if info['hdr'] else ''})")


if __name__ == "__main__":
    main()
