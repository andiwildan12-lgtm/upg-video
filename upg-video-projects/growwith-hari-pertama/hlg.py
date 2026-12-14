"""Gambar sRGB (foto AI, teks layar, logo, kartu penutup) -> HLG BT.2020 16-bit PNG, supaya sama nada dengan
video asli iPhone (HDR HLG). Putih SDR = 203 nit = sinyal HLG 0,75 (ITU-R BT.2408). Pakai: python3 hlg.py masuk.png keluar.png"""
import sys, subprocess, numpy as np
from PIL import Image
M = np.array([[0.6274, 0.3293, 0.0433], [0.0691, 0.9195, 0.0114], [0.0164, 0.0880, 0.8956]])  # BT.709 -> BT.2020
A, B, C = 0.17883277, 0.28466892, 0.55991073
def hlg(src, dst):
    im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(np.float64) / 255
    c = a[..., :3]; lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    fd = (lin @ M.T) * 0.203                                    # cahaya layar, 1 = 1000 nit
    yd = np.maximum(fd @ np.array([0.2627, 0.6780, 0.0593]), 1e-9)
    es = np.clip(fd * yd[..., None] ** ((1 - 1.2) / 1.2), 0, 1)  # balik OOTF (gamma 1,2)
    e = np.where(es <= 1 / 12, np.sqrt(3 * es), A * np.log(np.maximum(12 * es - B, 1e-9)) + C)
    out = np.concatenate([e, a[..., 3:]], -1); h, w = out.shape[:2]
    raw = (np.clip(out, 0, 1) * 65535 + 0.5).astype('<u2').tobytes()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba64le', '-s', f'{w}x{h}', '-i', '-', '-frames:v', '1', dst], input=raw, check=True)
if __name__ == '__main__': hlg(sys.argv[1], sys.argv[2])
