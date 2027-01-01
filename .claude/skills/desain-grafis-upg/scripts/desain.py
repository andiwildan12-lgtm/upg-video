#!/usr/bin/env python3
"""Alat desain grafis UPG (keputusan Dir 2 Des 2026).

  python3 desain.py siapkan <folder-proyek> <promo|beforeafter|carousel|fakta|tebak|tim|iklan|ucapan|info>
      -> salin template + upg.css + aset (logo, Poppins) ke upg-video-projects/<slug>/, buat foto/ dan .gitignore (foto & out tidak di-commit)
  python3 desain.py cek <file.html>
      -> tiap .canvas: ukuran 1080x1440 (story 1080x1920, iklan45 1080x1350, kotak 1080x1080), isi tidak keluar bidang, teks >= 24 px,
         pojok kanan atas (x > 860, y < 200) kosong karena ditutup ikon Instagram, teks tidak tertutup foto/kartu lain dan tidak menimpa foto/kartu lain (mis. nomor halaman di atas foto), foto ada (tidak rusak)
  python3 desain.py ekspor <file.html> [-o out]
      -> PNG per .canvas (nama = data-name)
Butuh: pip install playwright (Chrome terpasang dipakai otomatis).
"""
import shutil, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
TPL = HERE.parent / "templates"
JENIS = {"promo": "feed-promo.html", "beforeafter": "feed-beforeafter.html", "carousel": "carousel.html",
         "fakta": "feed-fakta.html", "tebak": "feed-tebak.html", "tim": "feed-tim.html",
         "iklan": "iklan.html", "ucapan": "ucapan.html", "info": "story-info.html"}

JS = r"""() => {
  const out = [];
  document.querySelectorAll('.canvas').forEach((c, i) => {
    c.scrollIntoView({block: 'start'});   // elementFromPoint hanya melihat area yang tampil di layar
    const name = c.dataset.name || `canvas ${i + 1}`, cr = c.getBoundingClientRect(), issues = [];
    const story = c.classList.contains('story'), H = story ? 1920 : (c.classList.contains('iklan45') ? 1350 : (c.classList.contains('kotak') ? 1080 : 1440));   // iklan45 = iklan Meta 4:5, kotak = katalog WA 1:1
    if (Math.round(cr.width) !== 1080 || Math.round(cr.height) !== H) issues.push(['error', `ukuran ${Math.round(cr.width)}x${Math.round(cr.height)}, harus 1080x${H}`]);
    c.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) issues.push(['error', `foto tidak terbaca: ${im.getAttribute('src')}`]); });
    c.querySelectorAll('*').forEach(el => {
      const r = el.getBoundingClientRect(); if (!r.width || !r.height || el.closest('[data-decor]')) return;
      const txt = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      const lbl = (el.innerText || el.getAttribute('src') || el.tagName).trim().slice(0, 30);
      if (r.left < cr.left - 30 || r.right > cr.right + 30 || r.top < cr.top - 30 || r.bottom > cr.bottom + 30) issues.push(['error', `keluar bidang: ${lbl}`]);
      if (!txt) return;
      const own = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('');
      if (/ · /.test(own)) issues.push(['warn', `titik tengah sebagai pemisah (ganti koma/baris baru): ${lbl}`]);
      const cs = getComputedStyle(el);
      if (own.trim().length > 3 && own === own.toUpperCase() && /[A-Z]/.test(own) && parseFloat(cs.letterSpacing) > 1 && !el.closest('.tag'))
        issues.push(['warn', `label kapital direnggangkan (pakai huruf biasa): ${lbl}`]);
      const fs = parseFloat(cs.fontSize);
      if (fs < 24) issues.push(['warn', `teks kecil ${fs}px: ${lbl}`]);
      const rg = document.createRange(); rg.selectNodeContents(el);
      if ([...rg.getClientRects()].some(q => q.width > 2 && q.right > cr.left + 860 && q.top < cr.top + 200))
        issues.push(['error', `pojok kanan atas harus kosong (ikon Instagram): ${lbl}`]);
      if (story && (r.top < cr.top + 250 || r.bottom > cr.bottom - 340)) issues.push(['warn', `teks di area tertutup story: ${lbl}`]);
      // teks tertutup elemen lain (foto/kartu yang menumpuk di atasnya): cek titik tengah tiap baris teks
      for (const q of rg.getClientRects()) {
        if (q.width < 4) continue;
        // cek beberapa titik (tengah, ujung kiri/kanan, bagian bawah huruf): tabrakan sering hanya di sebagian baris
        const pts = [[.5,.5],[.1,.5],[.9,.5],[.5,.85],[.1,.85],[.9,.85]];
        const hit = pts.some(([fx,fy]) => { const t = document.elementFromPoint(q.left + q.width*fx, q.top + q.height*fy); if (!t || el.contains(t) || t.contains(el) || t.closest('[data-decor]')) return false;
          // hanya hitung penutup yang benar-benar menutup (foto, kertas, tombol, atau berlatar), bukan kotak teks transparan
          // isi kertas yang sama (mis. stabilo harga di bawah nama pada satu label) bukan penutup
          const kartu = el.closest('.sobek'); if (kartu && t !== kartu && kartu.contains(t) && !t.closest('img, .foto')) return false;
          const bg = getComputedStyle(t).backgroundColor; return !!(t.closest('img, .foto, .sobek, .tombol') || (bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent')); });
        if (hit) { issues.push(['error', `teks tertutup elemen lain: ${lbl}`]); break; }
        // teks MENIMPA foto/kartu lain (teks di atas, tanpa latarnya sendiri), mis. nomor halaman di atas foto (trial 2 Des 2026)
        const blok = t => t.matches('img, .foto, .sobek, .tombol') || (() => { const b = getComputedStyle(t).backgroundColor; return b && b !== 'rgba(0, 0, 0, 0)' && b !== 'transparent'; })();
        const timpa = pts.some(([fx,fy]) => {
          const st = document.elementsFromPoint(q.left + q.width*fx, q.top + q.height*fy), k = st.findIndex(t => t === el || el.contains(t));
          if (k < 0) return false;
          for (const t of st.slice(k)) {            // dari teks ke bawah: latar pertama yang ditemukan
            if (t === c || t.closest('[data-decor]')) return false;
            if (!blok(t)) continue;
            return !(el.contains(t) || t.contains(el));   // latar milik teks itu sendiri/anaknya (lencana) = aman; foto/kartu lain = menimpa
          }
          return false; });
        if (timpa) { issues.push(['error', `teks menimpa foto/kartu (beri jarak atau pindahkan): ${lbl}`]); break; }
      }
    });
    out.push({name, issues});
  });
  return out;
}"""

def browser(p):
    chrome = next((shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser") if shutil.which(n)), None) or next((c for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if Path(c).exists()), None)
    return p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()

def buka(p, html, scale=1):
    b = browser(p); pg = b.new_page(viewport={"width": 1200, "height": 2000}, device_scale_factor=scale)
    pg.goto(Path(html).resolve().as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(700)
    return b, pg

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "siapkan":
        P = Path(sys.argv[2]); j = sys.argv[3] if len(sys.argv) > 3 else sys.exit("jenis: promo | beforeafter | carousel | fakta | tebak | tim")
        (P / "foto").mkdir(parents=True, exist_ok=True); (P / "out").mkdir(exist_ok=True)
        shutil.copytree(TPL / "aset", P / "aset", dirs_exist_ok=True); shutil.copy2(TPL / "upg.css", P / "upg.css")
        dst = P / JENIS[j]
        if not dst.exists(): shutil.copy2(TPL / JENIS[j], dst)
        (P / ".gitignore").write_text("foto/\nout/\n")
        print(f"siap: {dst}  (taruh foto di {P/'foto'}, foto & hasil tidak masuk repo)")
    elif cmd == "cek":
        with sync_playwright() as p:
            b, pg = buka(p, sys.argv[2]); res = pg.evaluate(JS); b.close()
        err = 0
        for c in res:
            print(f"■ {c['name']}"); print("  ✓ ok") if not c["issues"] else None
            for lv, m in c["issues"]:
                err += lv == "error"; print(f"  {'✗' if lv == 'error' else '!'} {m}")
        print(f"kesalahan: {err}"); sys.exit(1 if err else 0)
    elif cmd == "ekspor":
        out = Path(sys.argv[sys.argv.index("-o") + 1]) if "-o" in sys.argv else Path(sys.argv[2]).parent / "out"
        out.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as p:
            b, pg = buka(p, sys.argv[2]); cs = pg.locator(".canvas")
            for i in range(cs.count()):
                el = cs.nth(i); t = out / f"{el.get_attribute('data-name') or f'desain-{i+1}'}.png"; el.screenshot(path=str(t)); print(t)
            b.close()
    else:
        sys.exit(__doc__)

if __name__ == "__main__":
    main()
