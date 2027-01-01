"""Contoh 7 efek (I-O, alat-tambahan.md) dari proyek veneer drg. Meuthia 11 Des 2026. Ubah jalur B/KS/PY ke mesin Anda.
Latihan, bukan konten tayang. Pakai: ../../../.venv-media/bin/python -I efek.py"""
import subprocess, shutil
from pathlib import Path
P = Path(__file__).resolve().parent; B = P.parent / "bahan"; W = P / "work"; W.mkdir(exist_ok=True)
KS = Path("/Users/wildanpangeran/Documents/Kerja Claude/.claude/skills")
ASET = KS / "upg-video/assets"; CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TM = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
PY = "/Users/wildanpangeran/Documents/Kerja Claude/.venv-media/bin/python"
for f in ["logo-upg-mendatar.png", "poppins-latin-800-normal.woff2", "poppins-latin-700-normal.woff2", "courier-prime-latin-700-normal.woff2",
          "caveat-latin-700-normal.woff2", "instrument-serif-latin-400-italic.woff2", "alfa-slab-one-latin-400-normal.woff2"]:
    shutil.copy(ASET / f, W / f)
def run(a): subprocess.run(a, check=True)

def prep(nama, klip, t, d):
    """SDR + koreksi warna UPG + patokan terang."""
    out = W / f"{nama}.mp4"
    if out.exists(): return out
    s = W / f"{nama}_s.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-t", str(d), "-i", str(B / f"IMG_{klip}.MOV"), "-vf", f"{TM},scale=1080:1920,fps=30",
         "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-c:a", "aac", "-ar", "48000", "-ac", "2", str(s)])
    vf = subprocess.check_output(["python3", "-I", str(KS / "produksi-video-klinik/scripts/warna/koreksi_warna.py"), "filter", str(s), "--brand", "upg"], text=True).strip()
    s2 = W / f"{nama}_w.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(s), "-vf", vf, "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-c:a", "copy", str(s2)])
    pt = subprocess.check_output([PY, "-I", str(KS / "produksi-video-klinik/scripts/warna/patokan_terang.py"), str(s2)], text=True).strip()
    run(["ffmpeg", "-v", "error", "-y", "-i", str(s2), "-vf", pt, "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-c:a", "copy", str(out)])
    return out

FONT = """@font-face{font-family:Poppins;font-weight:900;src:url(poppins-latin-800-normal.woff2)}
@font-face{font-family:Poppins;font-weight:800;src:url(poppins-latin-700-normal.woff2)}
@font-face{font-family:Courier;font-weight:700;src:url(courier-prime-latin-700-normal.woff2)}
@font-face{font-family:Caveat;font-weight:700;src:url(caveat-latin-700-normal.woff2)}
@font-face{font-family:Serif;font-style:italic;src:url(instrument-serif-latin-400-italic.woff2)}
@font-face{font-family:Slab;src:url(alfa-slab-one-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}
.logo{position:absolute;left:60px;top:160px;width:270px;filter:drop-shadow(0 1px 2px rgba(0,0,0,.45))}
.demo{position:absolute;right:150px;top:262px;background:#2A2A2A;color:#fff;font:800 30px Poppins;padding:8px 18px;border-radius:30px}
"""
def shot(name, css, body, bg=None):
    h = W / f"{name}.html"
    h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}{css}</style></head><body>{body}</body></html>')
    a = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--allow-file-access-from-files",
         "--virtual-time-budget=3000", "--window-size=1080,1920", f"--screenshot={W / (name + '.png')}", f"file://{h}"]
    if bg is None: a.insert(1, "--default-background-color=00000000")
    subprocess.run(a, capture_output=True); return W / f"{name}.png"
def logo_demo(no, nama):
    return shot(f"ld{no}", "", f'<img class="logo" src="logo-upg-mendatar.png"><div class="demo">CONTOH {no} · {nama}</div>')
def finish(no, inputs, fc, d, last):
    out = W / f"e{no}.mp4"
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "0:a?", "-t", str(d),
         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-ar", "48000", "-ac", "2", str(out)])
    return out
D = 8.0
hasil = []

# 1. GLASS TYPE: panel kaca buram di atas footage, judul di dalamnya
v = prep("doc", "0498", 90.0, D)
txt = shot("g1", """.p{position:absolute;left:110px;right:150px;top:420px;height:400px;border-radius:36px;border:3px solid rgba(255,255,255,.75);
 background:linear-gradient(135deg,rgba(40,30,20,.28),rgba(40,30,20,.12));box-shadow:0 20px 60px rgba(0,0,0,.25);display:flex;flex-direction:column;justify-content:center;padding:0 50px}
.p b{font:900 88px/1.05 Poppins;color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.35)}.p b i{font-style:normal;color:#FA7209}.p s{text-decoration:none;font:italic 56px Serif;color:#fff;margin-bottom:6px;text-shadow:0 2px 8px rgba(0,0,0,.6)}""",
 '<div class="p"><s>kata drg. Meuthia,</s><b>Takut <i>dibius</i>?</b></div>')
fc = ["[0:v]split[a][b]", "[b]crop=820:400:110:420,boxblur=28:2,eq=brightness=0.06[g]", "[a][g]overlay=110:420:enable='gte(t,0.4)'[c]",
      "[1:v]format=rgba,fade=t=in:st=0.4:d=0.35:alpha=1[t]", "[c][t]overlay=0:0[d]", "[d][2:v]overlay=0:0[v]"]
hasil.append(finish(1, ["-i", str(v), "-loop", "1", "-i", str(txt), "-loop", "1", "-i", str(logo_demo(1, "Glass type"))], fc, D, "v"))

# 2. PULL-BACK REVEAL: mulai sangat dekat di gigi, mundur ke gambar utuh
v = prep("cu", "0521", 9.0, D)
z = "(1+1.6*pow(max(0\\,1-t/3.2)\\,3))"
fc = [f"[0:v]scale=w='trunc(1080*{z}/2)*2':h='trunc(1920*{z}/2)*2':eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.42,setsar=1[z]",
      "[z][1:v]overlay=0:0[v]"]
hasil.append(finish(2, ["-i", str(v), "-loop", "1", "-i", str(logo_demo(2, "Pull-back reveal"))], fc, D, "v"))

# 3. ZOOM-THROUGH CUT: masuk ke wajah dokter, keluar di close-up gigi
a = prep("doc2", "0498", 64.2, 4.0); b = prep("cu2", "0521", 3.0, 4.0)
za = "(1+2.2*pow(max(0\\,(t-3.3)/0.7)\\,2))"; zb = "(1+2.2*pow(max(0\\,1-t/0.7)\\,2))"
fc = [f"[0:v]scale=w='trunc(1080*{za}/2)*2':h='trunc(1920*{za}/2)*2':eval=frame,crop=1080:1920:(iw-1080)*0.47:(ih-1920)*0.52,setsar=1,trim=0:4,setpts=PTS-STARTPTS[x]",
      f"[1:v]scale=w='trunc(1080*{zb}/2)*2':h='trunc(1920*{zb}/2)*2':eval=frame,crop=1080:1920,setsar=1,trim=0:4,setpts=PTS-STARTPTS[y]",
      "[x][y]concat=n=2:v=1:a=0[c]", "[c]tmix=frames=3[m]", "[m][2:v]overlay=0:0[v]",
      "[0:a][1:a]concat=n=2:v=0:a=1[aa]", "[aa][3:a]amix=inputs=2:duration=first:normalize=0[a]"]
out = W / "e3.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(a), "-i", str(b), "-loop", "1", "-i", str(logo_demo(3, "Zoom-through cut")),
     "-i", str(ASET / "sfx/whoosh.mp3"), "-filter_complex", ";".join(fc).replace("[3:a]amix", "[w]amix").replace("[aa][w]", "[aa][w]") .replace(
     "[0:a][1:a]concat=n=2:v=0:a=1[aa]", "[0:a][1:a]concat=n=2:v=0:a=1[aa];[3:a]atrim=0:0.5,volume=0.35,adelay=3550|3550,apad[w]"),
     "-map", "[v]", "-map", "[a]", "-t", "8", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-ar", "48000", str(out)])
hasil.append(out)

# 4. PAPER CUT: footage jadi guntingan kertas sobek di atas kertas krem
v = prep("pol2", "0536", 16.0, D)
bgp = shot("p4bg", """body{background:#FFF7EF}.t{position:absolute;left:110px;top:1470px;font:700 64px Caveat;color:#CF6515;transform:rotate(-3deg)}
.l{position:absolute;left:110px;right:150px;top:300px;font:900 70px/1.1 Poppins;color:#2A2A2A}.l i{font-style:normal;background:linear-gradient(transparent 55%,rgba(250,114,9,.45) 55%)}""",
 '<div class="l">Langkah terakhir:<br><i>dipoles</i></div><div class="t">← biar permukaannya halus</div>', bg=True)
frm = shot("p4f", """.f{position:absolute;left:150px;top:520px;width:780px;height:900px;border:22px solid #fff;
 clip-path:polygon(0 2%,8% 0,20% 2%,33% 0,47% 2%,60% 0,74% 2%,88% 0,100% 2%,99% 30%,100% 60%,99% 98%,85% 100%,70% 98%,55% 100%,40% 98%,25% 100%,10% 98%,0 100%,1% 60%,0 30%)}
.s{position:absolute;left:760px;top:490px;width:170px;height:54px;background:rgba(236,224,196,.85);transform:rotate(18deg)}""", '<div class="f"></div><div class="s"></div>')
fc = ["[1:v]format=rgba[bg]", "[0:v]crop=1080:1246:0:300,scale=780:900,setsar=1[c]",
      "[bg][c]overlay=150:'520+1400*pow(max(0\\,1-t/0.6)\\,2)'[x]", "[2:v]format=rgba[f]", "[x][f]overlay=0:'1400*pow(max(0\\,1-t/0.6)\\,2)'[y]",
      "[y]rotate=-0.03:fillcolor=#FFF7EF:ow=1080:oh=1920[r]", "[r][3:v]overlay=0:0[v]"]
hasil.append(finish(4, ["-i", str(v), "-loop", "1", "-i", str(bgp), "-loop", "1", "-i", str(frm), "-loop", "1", "-i", str(logo_demo(4, "Paper cut"))], fc, D, "v"))

# 5. DOODLE BOIL: coretan tangan oranye yang "bergetar" di sekitar gigi
v = prep("cu3", "0521", 11.0, D)
import random
for k in range(3):
    random.seed(k)
    pts = []
    import math
    for i in range(0, 380, 12):
        r = 1 + random.uniform(-.04, .04); a_ = math.radians(i)
        pts.append(f"{540 + 230 * r * math.cos(a_):.0f},{930 + 380 * r * math.sin(a_):.0f}")
    shot(f"d{k}", """svg{position:absolute;inset:0}.t{position:absolute;left:640px;top:1340px;font:700 78px Caveat;color:#FA7209;transform:rotate(-6deg);
 text-shadow:0 2px 6px rgba(0,0,0,.35)}""",
         f'<svg width="1080" height="1920"><polyline points="{" ".join(pts)}" fill="none" stroke="#FA7209" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="M700 1330 Q{690 + k * 4} 1290 {745 - k * 3} 1300" stroke="#FA7209" stroke-width="10" fill="none" stroke-linecap="round"/></svg>'
         f'<div class="t" style="transform:rotate({-6 + k}deg)">gigi depan</div>')
fc = ["[1:v]format=rgba[d0]", "[2:v]format=rgba[d1]", "[3:v]format=rgba[d2]",
      "[0:v][d0]overlay=0:0:enable='gte(t,0.8)*lt(mod(n,9),3)'[a]", "[a][d1]overlay=0:0:enable='gte(t,0.8)*between(mod(n,9),3,5)'[b]",
      "[b][d2]overlay=0:0:enable='gte(t,0.8)*gte(mod(n,9),6)'[c]", "[c][4:v]overlay=0:0[v]"]
hasil.append(finish(5, ["-i", str(v), *sum([["-loop", "1", "-i", str(W / f"d{k}.png")] for k in range(3)], []), "-loop", "1", "-i", str(logo_demo(5, "Doodle boil"))], fc, D, "v"))

# 6. CHECKLIST: kartu kertas, langkah dicentang satu per satu di atas footage buram
v = prep("bius", "0516", 21.0, D)
langkah = ["Dibersihkan dulu", "Dibius", "Pasang rubber dam", "Bahan dioles", "Disinari", "Dirapikan, dipoles"]
css6 = """.c{position:absolute;left:110px;right:150px;top:420px;background:#FFFDF7;padding:44px 50px 50px;transform:rotate(-1.2deg);box-shadow:0 14px 40px rgba(0,0,0,.35)}
.c h3{font:900 40px Poppins;color:#FA7209;letter-spacing:1px;margin-bottom:22px}.c li{list-style:none;font:700 52px/1.6 Courier;color:#2A2A2A}
.c li:before{content:"\\2610  ";color:#bbb}.c li.ok:before{content:"\\2611  ";color:#FA7209}.c li.ok{text-decoration:line-through;text-decoration-color:rgba(250,114,9,.7)}"""
inp = ["-i", str(v)]
for k in range(len(langkah) + 1):
    li = "".join(f'<li class="{"ok" if i < k else ""}">{x}</li>' for i, x in enumerate(langkah))
    inp += ["-loop", "1", "-i", str(shot(f"c{k}", css6, f'<div class="c"><h3>PROSES DIRECT VENEER</h3><ul>{li}</ul></div>'))]
fc = ["[0:v]boxblur=18:2,eq=brightness=-0.05[b]"]; prev = "b"
for k in range(len(langkah) + 1):
    a_ = 0.5 + k * 1.05; b_ = 0.5 + (k + 1) * 1.05 if k < len(langkah) else D
    fc.append(f"[{prev}][{k + 1}:v]overlay=0:0:enable='between(t,{a_},{b_})'[o{k}]"); prev = f"o{k}"
fc.append(f"[{prev}][{len(langkah) + 2}:v]overlay=0:0[v]")
hasil.append(finish(6, inp + ["-loop", "1", "-i", str(logo_demo(6, "Checklist"))], fc, D, "v"))

# 7. COVER STORY: dokter jadi sampul majalah
v = prep("doc3", "0498", 24.0, D)
cov = shot("cv", """.m{position:absolute;left:90px;right:150px;top:300px;text-align:center;font:400 168px/1 Slab;color:#FA7209;letter-spacing:-2px;text-shadow:0 4px 16px rgba(0,0,0,.25)}
.k{position:absolute;left:90px;top:520px;width:470px;font:900 58px/1.1 Poppins;color:#2A2A2A}.k i{font:italic 48px Serif;display:block;color:#CF6515}
.n{position:absolute;right:150px;top:1260px;text-align:right;color:#fff;-webkit-text-stroke:0;text-shadow:0 0 3px #141414,3px 3px 0 #141414,-3px -3px 0 #141414,3px -3px 0 #141414,-3px 3px 0 #141414}.n b{display:block;font:900 72px Poppins}.n i{font:italic 46px Serif}
.e{position:absolute;left:110px;top:1440px;font:800 30px Poppins;color:#fff;background:#2A2A2A;padding:6px 16px}""",
 '<div class="m">SENYUM</div><div class="k"><i>edisi takut dibius</i>Digigit semut, bukan harimau</div>'
 '<div class="n"><b>drg. Meuthia</b><i>dokter gigi UPG Dental Care</i></div><div class="e">EDISI DES 2026</div>')
fc = ["[0:v]eq=contrast=1.05[a]", "[1:v]format=rgba,fade=t=in:st=0.3:d=0.4:alpha=1[c]", "[a][c]overlay=0:0[b]", "[b][2:v]overlay=0:0[v]"]
hasil.append(finish(7, ["-i", str(v), "-loop", "1", "-i", str(cov), "-loop", "1", "-i", str(logo_demo(7, "Cover story"))], fc, D, "v"))

# gabung semua
(W / "daftar.txt").write_text("".join(f"file '{h}'\n" for h in hasil))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(W / "daftar.txt"), "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-af", "loudnorm=I=-16:TP=-1.5", "-movflags", "+faststart", str(P / "contoh-efek-veneer.mp4")])
print(P / "contoh-efek-veneer.mp4")
