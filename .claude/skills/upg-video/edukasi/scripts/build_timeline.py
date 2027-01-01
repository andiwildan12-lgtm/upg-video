#!/usr/bin/env python3
"""Bangun src/timeline.js (jalur EDUKASI DOKTER) dari edit.json + work/transkrip.json.

Pemakaian: python3 build_timeline.py <folder-proyek>

edit.json (lihat edukasi/contoh-edit.json):
  cuts    : [{clip, in, out, fx, fy, scale, flash, vol}] potongan take berurutan (detik di klip asli); vol = volume suara klip (mis. 0.25 untuk suara alat)
  replace : {"salah": "benar"}                         koreksi ejaan transkrip (huruf kecil)
  hl      : ["tenang", "aman"]                         kata yang disorot (kotak oranye) di mana pun muncul
  titles / stickers / zooms / cards / sfx / nametag / end / music / logo
Waktu event boleh berupa angka (detik video hasil) atau JANGKAR:
  "c3:tenang"       -> awal kata 'tenang' (kemunculan pertama) di potongan ke-3 (mulai 0)
  "c3:tenang#2"     -> kemunculan ke-2
  "c3:tenang>"      -> AKHIR kata itu
  "c3@1.5"          -> 1,5 dtk setelah potongan ke-3 mulai;  "c3@end" -> akhir potongan
  "...+0.2" / "...-0.3" -> geser
  "end"             -> akhir potongan terakhir (awal end card)
SFX otomatis (sfx_auto, default false sejak 1 Jan 2027: video UPG tanpa bunyi perpindahan/pop, kata Dir "mengganggu"): pop tiap stiker, whoosh kartu masuk/keluar, ding item checklist,
ketik tiap bubble chat, swish judul/pill, sparkle burst. SFX manual di "sfx" ditambahkan di atasnya.
Bunyi perpindahan (whoosh/swish/zoom otomatis) dibatasi: jarak min. "sfx_jarak" dtk (bawaan 8), zoom tanpa bunyi kecuali "sfx_zoom": true (keputusan Dir 2 Des 2026).
"""
import json, re, sys
from pathlib import Path

P = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else sys.exit(__doc__)
E = json.loads((P / "edit.json").read_text())
T = json.loads((P / "work" / "transkrip.json").read_text())
REP = {k.lower(): v for k, v in E.get("replace", {}).items()}
HL = {h.lower() for h in E.get("hl", [])}
KEEP = set(E.get("keep_case", ["UPG", "drg.", "Firdha"]))

def norm(w):
    return re.sub(r"[^\w\-]", "", w.lower())

# ---------- potongan & kata ----------
cuts, words_by_cut, t0 = [], [], 0.0
for i, c in enumerate(E["cuts"]):
    dur = round(c["out"] - c["in"], 3)
    cuts.append({"clip": c["clip"], "in": c["in"], "dur": dur, "start": round(t0, 3),
                 "fx": c.get("fx", 540), "fy": c.get("fy", 700), "tx": c.get("tx", 540), "ty": c.get("ty", 780),
                 "scale": c.get("scale", 1.0), "flash": c.get("flash", False), "blur": c.get("blur", []), "vol": c.get("vol", 1.0)})
    ws = []
    for seg in T[c["clip"]]:
        for w, a, b in seg["w"]:
            w = w.strip()
            if not w:
                continue
            if w.startswith("-") and ws:            # "berbeda" "-beda" -> "berbeda-beda"
                ws[-1]["raw"] += w; ws[-1]["b"] = b; continue
            ws.append({"raw": w, "a": a, "b": b})
    # kata dipakai bila tumpang-tindih dengan potongan (awal kata pertama dari Whisper sering terlalu dini)
    # kata pertama: cukup tumpang-tindih; kata di ujung potongan harus >=60% berada di dalam potongan
    ws = [w for w in ws if w["b"] > c["in"] + 0.12 and (min(w["b"], c["out"]) - w["a"]) >= 0.6 * (w["b"] - w["a"])]
    for w in ws:
        w["at"] = round(t0 + max(0, w["a"] - c["in"]), 3)
        w["end"] = round(t0 + min(dur, w["b"] - c["in"]), 3)
        key = norm(w["raw"])
        txt = REP.get(key, None)
        punct = re.sub(r"[\w\-]", "", w["raw"])
        base = txt if txt is not None else re.sub(r"[^\w\-]", "", w["raw"])
        w["key"] = norm(base)
        w["text"] = base if base in KEEP else base.lower()
        w["text"] += "?" if "?" in punct else ("!" if "!" in punct else "")
        w["brk"] = bool(re.search(r"[,.!?;]", punct))
    ws = [w for w in ws if w["key"]]                  # replace ke "" = buang kata (mis. hasil transkrip terpecah)
    if c.get("say"):
        # teks ucapan ditulis manual (logat/kata yang salah ditangkap Whisper): kata disebar proporsional panjang huruf
        # di rentang ucapan [speech_from, speech_to] (detik klip asli; default = rentang kata Whisper / seluruh potongan)
        a0 = c.get("speech_from", ws[0]["a"] if ws else c["in"]); b0 = c.get("speech_to", ws[-1]["b"] if ws else c["out"])
        a0, b0 = max(a0, c["in"]), min(b0, c["out"])
        toks = c["say"].split(); tot = sum(len(x) + 2 for x in toks); acc = 0; ws = []
        for x in toks:
            wa = a0 + (b0 - a0) * acc / tot; acc += len(x) + 2; wb = a0 + (b0 - a0) * acc / tot
            punct = re.sub(r"[\w\-]", "", x); base = re.sub(r"[^\w\-]", "", x)
            ws.append({"raw": x, "a": wa, "b": wb, "at": round(t0 + wa - c["in"], 3), "end": round(t0 + wb - c["in"], 3),
                       "key": norm(base), "text": (base if base in KEEP else base.lower()) + ("?" if "?" in punct else ("!" if "!" in punct else "")),
                       "brk": bool(re.search(r"[,.!?;]", punct))})
    if c.get("caption") is False:   # potongan suara alat/ruangan saja: Whisper sering mengarang kata dari bunyi alat
        ws = []
    words_by_cut.append(ws)
    t0 += dur
cuts_end = round(t0, 3)

# ---------- jangkar waktu ----------
def resolve(v):
    if isinstance(v, (int, float)):
        return float(v)
    m = re.fullmatch(r"\s*(.+?)\s*([+-]\s*[\d.]+)?\s*", str(v))
    base, off = m.group(1), float(m.group(2).replace(" ", "")) if m.group(2) else 0.0
    if base == "end":
        return round(cuts_end + off, 3)
    m2 = re.fullmatch(r"c(\d+)@(end|[\d.]+)", base)
    if m2:
        c = cuts[int(m2.group(1))]
        return round(c["start"] + (c["dur"] if m2.group(2) == "end" else float(m2.group(2))) + off, 3)
    m3 = re.fullmatch(r"c(\d+):([^#>]+)(?:#(\d+))?(>)?", base)
    if not m3:
        sys.exit(f"Jangkar tidak dikenal: {v}")
    ci, word, nth, tail = int(m3.group(1)), norm(m3.group(2)), int(m3.group(3) or 1), m3.group(4)
    hits = [w for w in words_by_cut[ci] if w["key"] == word or norm(w["raw"]) == word]
    if len(hits) < nth:
        sys.exit(f"Kata '{word}' (ke-{nth}) tidak ada di potongan c{ci}: {[w['key'] for w in words_by_cut[ci]]}")
    return round((hits[nth - 1]["end"] if tail else hits[nth - 1]["at"]) + off, 3)

TIME_KEYS = {"at", "from", "to", "strikeAt"}
def walk(o):
    if isinstance(o, list):
        return [walk(x) for x in o]
    if isinstance(o, dict):
        return {k: (resolve(v) if k in TIME_KEYS else walk(v)) for k, v in o.items()}
    return o

# ---------- caption ----------
# Bawaan (gaya baku 1 Jan 2027): potongan pendek sesuai ucapan, tampil diam (maks 5 kata / 28 huruf),
# putus di tanda baca atau jeda > 0,4 dtk. "caption_mode": "per-kata" = gaya lama 1–3 kata.
PER_KATA = E.get("caption_mode") == "per-kata"
captions = []
for ws in words_by_cut:
    grp = []
    def flush(nxt=None):
        if grp:
            to = min(nxt if nxt else grp[-1]["end"] + 0.35, grp[-1]["end"] + 0.6)
            out = [{"text": g["text"], "at": g["at"], **({"hl": True} if g["key"] in HL else {})} for g in grp]
            if not PER_KATA and out[0]["text"] and out[0]["text"][0].islower():
                out[0]["text"] = out[0]["text"][0].upper() + out[0]["text"][1:]
            captions.append({"from": grp[0]["at"], "to": round(to, 3), "words": out})
    for i, w in enumerate(ws):
        if PER_KATA:
            putus = len(grp) >= 3 or sum(len(g["text"]) for g in grp) + len(w["text"]) > 20 or w["at"] - grp[-1]["end"] > 0.35 \
                    or ((w["key"] in HL) != (grp[-1]["key"] in HL)) if grp else False
        else:
            putus = (len(grp) >= 5 or sum(len(g["text"]) + 1 for g in grp) + len(w["text"]) > 28 or w["at"] - grp[-1]["end"] > 0.4) if grp else False
        if putus:
            flush(w["at"]); grp = []
        grp.append(w)
        if w["brk"]:
            flush(ws[i + 1]["at"] if i + 1 < len(ws) else None); grp = []
    flush()

# "kalimat": daftar kalimat utuh (berurutan, bertanda baca) untuk subtitle S1. Kata dicocokkan berurutan dengan kata transkrip
# (jumlah token harus sama). Token berawalan "+" = kata yang terucap tetapi tidak ada di transkrip (waktunya disisipkan).
if E.get("kalimat") and not PER_KATA:
    flat = [w for g in captions for w in g["words"]]
    ends = {id(w): g["to"] for g in captions for w in g["words"]}
    toks = [tk for k in E["kalimat"] for tk in k.split()]
    n_ada = sum(1 for tk in toks if not tk.startswith("+"))
    if n_ada != len(flat):
        sys.exit(f"kalimat: {n_ada} kata (tanpa '+') vs {len(flat)} kata transkrip. Kata transkrip:\n" + " ".join(w["text"] for w in flat))
    new, i = [], 0
    for k in E["kalimat"]:
        ws = []
        for tk in k.split():
            if tk.startswith("+"):
                prev = ws[-1]["at"] if ws else (new[-1]["words"][-1]["at"] if new else flat[0]["at"])
                nxt = flat[i]["at"] if i < len(flat) else prev + 0.5
                ws.append({"text": tk[1:], "at": round((prev + nxt) / 2, 3), **({"hl": True} if norm(tk[1:]) in HL else {})}); continue
            w = flat[i]; i += 1
            ws.append({"text": tk, "at": w["at"], "_to": ends[id(w)], **({"hl": True} if w.get("hl") or norm(tk) in HL else {})})
        new.append({"from": ws[0]["at"], "to": max(x.get("_to", 0) for x in ws), "words": [{kk: vv for kk, vv in x.items() if kk != "_to"} for x in ws]})
    captions = new
# subtitle tidak boleh tumpang tindih: grup berakhir paling lambat saat grup berikutnya mulai
captions.sort(key=lambda g: g["from"])
for g1, g2 in zip(captions, captions[1:]):
    g1["to"] = round(min(g1["to"], g2["from"]), 3)
for g in captions:   # dan tidak melewati akhir potongan tempat kata terakhirnya diucapkan
    last = g["words"][-1]["at"]
    for c in cuts:
        if c["start"] <= last < c["start"] + c["dur"]:
            g["to"] = round(min(g["to"], c["start"] + c["dur"]), 3)

titles = walk(E.get("titles", []))
stickers = walk(E.get("stickers", []))
zooms = walk(E.get("zooms", []))
cards = walk(E.get("cards", []))
nametag = walk(E.get("nametag")) if E.get("nametag") else None
notes = walk(E.get("notes", []))
counter = walk(E.get("counter")) if E.get("counter") else None
if counter:
    counter["hits"] = [resolve(h) for h in counter["hits"]]
sfx = walk(E.get("sfx", []))
for _x in sfx: _x["manual"] = True

if E.get("sfx_auto", False):
    for s in stickers:
        sfx.append({"at": s["at"], "file": "sparkle.mp3" if s.get("kind") == "burst" else "pop.mp3", "vol": 0.45})
    for n_ in notes:
        sfx.append({"at": n_["from"], "file": "swish.mp3", "vol": 0.35})
    for h in (counter or {}).get("hits", []):
        sfx.append({"at": h, "file": "ding.mp3", "vol": 0.45})
        sfx.append({"at": h + 0.05, "file": "sparkle.mp3", "vol": 0.3})
    for k in [k for k in titles if k.get("kind") == "retro"]:
        sfx.append({"at": k["from"], "file": "typing.mp3", "vol": 0.35, "len": 0.6})
        sfx.append({"at": k["from"] + 0.6, "file": "typing.mp3", "vol": 0.3, "len": 0.6})
    for k in [k for k in titles if k.get("kind") == "jam"]:    # jam berganti: "tik" halus
        sfx.append({"at": k["from"] + 0.25, "file": "click.mp3", "vol": 0.3})
    for k in [k for k in titles if k.get("kind") not in ("teks", "jam")]:   # teks penjelasan: tanpa bunyi sendiri
        # pill langkah (1/2/3) = bunyi "kling" (ding); judul lain = swish
        sfx.append({"at": k["from"], "file": "ding.mp3" if k.get("kind") == "pill" else "swish.mp3", "vol": 0.45 if k.get("kind") == "pill" else 0.4})
        if k.get("strikeAt") is not None:
            sfx.append({"at": k["strikeAt"], "file": "scratch.mp3", "vol": 0.45})
    for c in cards:
        sfx.append({"at": c["from"] - 0.15, "file": "whoosh.mp3", "vol": 0.5})
        sfx.append({"at": c["to"] - 0.1, "file": "whoosh.mp3", "vol": 0.35})
        for it in c.get("items", []):
            sfx.append({"at": it["at"] + 0.25, "file": "ding.mp3", "vol": 0.4})
        for b in c.get("bubbles", []):
            sfx.append({"at": b["at"] - 0.5, "file": "typing.mp3", "vol": 0.3, "len": 0.6})
            sfx.append({"at": b["at"], "file": "message.mp3", "vol": 0.4})
        for l in c.get("lines", []):
            sfx.append({"at": l["at"], "file": "pop.mp3", "vol": 0.4})
    if E.get("sfx_zoom", False):   # punch-in/zoom tanpa bunyi (keputusan Dir 2 Des 2026: bunyi perpindahan jangan terlalu sering)
        for z in zooms:
            if z.get("mode") != "slow":
                sfx.append({"at": z["from"] - 0.05, "file": "zoom.mp3", "vol": 0.3})
    if nametag:
        sfx.append({"at": nametag["from"], "file": "click.mp3", "vol": 0.35})
    sfx.append({"at": cuts_end - 0.45, "file": "whoosh.mp3", "vol": 0.5})   # oranye penutup menyapu
    sfx.append({"at": cuts_end + 1.0, "file": "pop.mp3", "vol": 0.4})       # tombol penutup muncul
    if E.get("sfx_potongan", True):
        # bunyi perpindahan di setiap pergantian gambar (keputusan Dir 23 Nov 2026: konten organik tanpa musik,
        # diganti bunyi perpindahan). Lewati bila sudah ada SFX lain <0,2 dtk dari titik potong.
        for i, c in enumerate(cuts[1:], 1):
            if c["clip"] == cuts[i - 1]["clip"]:
                continue                      # potongan lanjutan dari klip yang sama: tanpa bunyi
            at = c["start"] - 0.06
            if any(abs(x["at"] - at) < 0.2 for x in sfx):
                continue
            sfx.append({"at": at, "file": "whoosh.mp3", "vol": 0.25, "potongan": True})
# Bunyi perpindahan JARANG (keputusan Dir 2 Des 2026: "boleh ada bunyi perpindahan tapi jangan terlalu sering, itu mengganggu").
# Whoosh/swish/zoom otomatis disaring: minimal `sfx_jarak` detik (bawaan 8) dari bunyi perpindahan sebelumnya;
# bunyi penutup selalu dipertahankan. SFX manual ("sfx" di edit.json) tidak disaring.
_TRANS = {"whoosh.mp3", "swish.mp3", "zoom.mp3"}
_jarak = float(E.get("sfx_jarak", 8))
_tutup = cuts_end - 0.45
_keep, _last = [], -1e9
for x in sorted(sfx, key=lambda x: x["at"]):
    if x.get("manual") or x["file"] not in _TRANS or abs(x["at"] - _tutup) < 0.01:
        _keep.append(x); continue
    if x["at"] - _last >= _jarak and _tutup - x["at"] >= 3:
        _keep.append(x); _last = x["at"]
sfx = [{k: v for k, v in x.items() if k not in ("potongan", "manual")} for x in _keep]
# SFX otomatis TIDAK boleh menimpa ucapan (koreksi Dir 23 Nov 2026: "ding/klik" menutup kata pertama pasien).
# Bunyi otomatis yang jatuh di atas kata dipindah ke jeda sebelum kata (maks 0,6 dtk mundur) dan dipelankan; bila tak ada jeda, dibuang.
_manual = {id(x) for x in walk(E.get("sfx", []))}
_spans = [(w["at"], w["end"]) for ws in words_by_cut for w in ws]
_manual_files = {x["file"] for x in E.get("sfx", [])}
def _kena(t, d=0.35):
    return any(a < t + d and b > t - 0.05 for a, b in _spans)
if E.get("sfx_hindari_ucapan", True) and _spans:
    keep = []
    for x in sfx:
        if x["file"] in _manual_files or not _kena(x["at"]):
            keep.append(x); continue
        for back in (0.15, 0.3, 0.45, 0.6):
            t = x["at"] - back
            if t > 0 and not _kena(t):
                keep.append({**x, "at": round(t, 3), "vol": min(x.get("vol", 0.5), 0.3)}); break
    sfx = keep
# panjang SFX = durasi file (bawaan template hanya 3 dtk -> ucapan/SFX panjang terpotong; bug Video C 23 Nov 2026)
import subprocess as _sp
_dur = {}
for x in sfx:
    if "len" in x: continue
    fp = P / "public" / "sfx" / x["file"]
    if x["file"] not in _dur:
        try: _dur[x["file"]] = float(_sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(fp)], capture_output=True, text=True).stdout)
        except ValueError: _dur[x["file"]] = 3.0
    x["len"] = round(_dur[x["file"]] + 0.1, 2)
sfx.sort(key=lambda s: s["at"])

end = {"sec": 4.0, "line1": "", "line2": "Jangan tunggu sakit\nuntuk ke dokter gigi.", "cta": "Tulis di komentar", **E.get("end", {})}  # isi line1+line2 dengan pertanyaan untuk penonton per video (gaya baku 1 Jan 2027)
out = f"""// DIBUAT OTOMATIS oleh edukasi/scripts/build_timeline.py dari edit.json — jangan diedit manual.
export const CUTS = {json.dumps(cuts, ensure_ascii=False)};
export const CAPTIONS = {json.dumps(captions, ensure_ascii=False)};
export const TITLES = {json.dumps(titles, ensure_ascii=False)};
export const STICKERS = {json.dumps(stickers, ensure_ascii=False)};
export const ZOOMS = {json.dumps(zooms, ensure_ascii=False)};
export const CARDS = {json.dumps(cards, ensure_ascii=False)};
export const NAMETAG = {json.dumps(nametag, ensure_ascii=False)};
export const SFX = {json.dumps(sfx, ensure_ascii=False)};
export const MUSIC = {json.dumps(E.get("music"), ensure_ascii=False)};
export const LOGO = {json.dumps(E.get("logo", True))};
export const GAYA = {json.dumps(E.get("gaya", 1))};
export const NOTES = {json.dumps(notes, ensure_ascii=False)};
export const COUNTER = {json.dumps(counter, ensure_ascii=False)};
export const DOTS = {json.dumps(E.get("dots", False))};
export const END = {json.dumps(end, ensure_ascii=False)};
export const cutsEnd = {cuts_end};
export const totalSec = () => cutsEnd + END.sec;
"""
(P / "src" / "timeline.js").write_text(out)
print(f"timeline.js: {len(cuts)} potongan, {cuts_end:.1f} dtk + end card {end['sec']} dtk = {cuts_end + end['sec']:.1f} dtk; "
      f"{len(captions)} grup caption, {len(sfx)} SFX")
missing = sorted({s['file'] for s in sfx} - {f.name for f in (P / 'public' / 'sfx').glob('*')}) if (P / 'public' / 'sfx').exists() else sorted({s['file'] for s in sfx})
if missing:
    print("SFX belum ada di public/sfx/:", ", ".join(missing))
# daftar kata per potongan (untuk memilih jangkar)
(P / "work" / "kata-per-potongan.txt").write_text("\n".join(
    f"c{i} [{c['start']:.2f}-{c['start'] + c['dur']:.2f}] " + " ".join(f"{w['key']}@{w['at']:.2f}" for w in ws)
    for i, (c, ws) in enumerate(zip(cuts, words_by_cut))))
