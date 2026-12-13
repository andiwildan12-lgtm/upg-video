"""Suara asli -> -14 LUFS (gain bertahap + limiter), gabung dengan gambar. Pakai: python3 mix.py [v]"""
import subprocess, re, sys
V = sys.argv[1] if len(sys.argv) > 1 else '1'; K = 'kerja/b'
def lufs(f):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1])
g = 0.0
for _ in range(4):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{K}/suara.wav', '-af', f'highpass=f=70,volume={g:.2f}dB,alimiter=limit=0.84:level=false', f'{K}/suara-n.wav'], check=True)
    i, p = lufs(f'{K}/suara-n.wav'); print(f'gain {g:.2f} -> {i} LUFS, puncak {p}')
    if abs(i + 14) < 0.4: break
    g += -14 - i
out = f'output/growwith-gak-kerja-jadi-apa-v{V}.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{K}/gambar.mp4', '-i', f'{K}/suara-n.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-tag:v', 'hvc1', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
print(out)
