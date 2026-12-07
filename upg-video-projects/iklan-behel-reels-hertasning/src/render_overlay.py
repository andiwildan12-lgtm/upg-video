#!/usr/bin/env python3
"""Render overlay bergerak V3 (papan/overlay-v3.html) jadi urutan PNG transparan per adegan: work/v3/ov{NN}/f0000.png ...
Frame demi frame (timeline GSAP di-seek), bukan rekam layar. Frame terakhir ditahan oleh rakit-v3.py.
Pakai (dari folder proyek): PYTHONPATH=<playwright> python3 src/render_overlay.py [adegan ...]"""
import sys, pathlib
from playwright.sync_api import sync_playwright

FPS = 30
FRAMES = {'01': 40, '02': 15, '03': 40, '04': 40, '05': 15, '06': 15, '07': 40, '08': 255, '09': 75}
html = pathlib.Path('papan/overlay-v3.html').resolve()
pilih = sys.argv[1:] or list(FRAMES)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    p = b.new_page(viewport={'width': 1080, 'height': 1920})
    for s in pilih:
        out = pathlib.Path(f'work/v3/ov{s}'); out.mkdir(parents=True, exist_ok=True)
        p.goto(f'file://{html}?s={s}'); p.wait_for_function('window.OPENER && window.OPENER.ready')
        p.evaluate('document.fonts.ready.then(() => 0)')
        for i in range(FRAMES[s]):
            p.evaluate(f'window.OPENER.tl.seek({i / FPS}, false), 0')
            p.screenshot(path=str(out / f'f{i:04d}.png'), omit_background=True)
        print(s, FRAMES[s], flush=True)
    b.close()
