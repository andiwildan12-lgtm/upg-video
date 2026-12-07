#!/usr/bin/env python3
"""Rakit video iklan Reels behel V2 (tanpa suara): adegan + overlay (fade-in) + crossfade antar-adegan.
Pakai: python3 src/rakit.py <keluar.mp4> [--baris <folder berisi 01.wav..08.wav>]  (jalankan dari folder proyek; cek gerbang ACC dulu)
Timeline adegan = naskah-suara.md. Klip adegan dari src/potong.sh; a3/a6 versi mosaik mata (a3m/a6m)."""
import subprocess, sys

KLIP = ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 'a8']  # tanpa mosaik: pasien sudah izin wajah tampil (Dir, 7 Des 2026)
DUR = [5.78, 3.76, 4.68, 4.86, 2.38, 2.62, 5.9, 10.22]  # batas kalimat narasi Denas (stempel waktu per kata ElevenLabs) + crossfade
XF = 0.3  # crossfade antar-adegan (detik)


def main():
    out = sys.argv[1]
    suara = sys.argv[sys.argv.index('--suara') + 1] if '--suara' in sys.argv else None
    subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.'], check=True)
    inp, f = [], []
    for i, k in enumerate(KLIP):
        inp += ['-i', f'work/adegan/{k}.mp4', '-loop', '1', '-t', str(DUR[i]), '-i', f'work/overlay/o{i + 1}.png']
    for i in range(len(KLIP)):
        v, o = 2 * i, 2 * i + 1
        f.append(f'[{o}:v]format=rgba,fade=in:st=0.15:d=0.3:alpha=1[ov{i}]')
        f.append(f'[{v}:v]setpts=PTS-STARTPTS[bg{i}];[bg{i}][ov{i}]overlay=0:0:shortest=1,format=yuv420p,settb=1/30,fps=30[s{i}]')
    cur, t = 's0', DUR[0]
    for i in range(1, len(KLIP)):
        nxt = f'x{i}'
        f.append(f'[{cur}][s{i}]xfade=transition=fade:duration={XF}:offset={t - XF:.3f}[{nxt}]')
        cur, t = nxt, t + DUR[i] - XF
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y'] + inp
    baris = sys.argv[sys.argv.index('--baris') + 1] if '--baris' in sys.argv else None
    if baris:
        mulai, acc = [], 0.0
        for i, d in enumerate(DUR):
            mulai.append(acc + 0.25); acc += d - XF
        for i in range(len(KLIP)):
            cmd += ['-i', f'{baris}/0{i + 1}.wav']
        n0 = 2 * len(KLIP)
        for i, m in enumerate(mulai):
            f.append(f'[{n0 + i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(m * 1000)}|{int(m * 1000)}[n{i}]')
        f.append(''.join(f'[n{i}]' for i in range(len(KLIP))) + f'amix=inputs={len(KLIP)}:normalize=0,apad,atrim=0:{t:.3f},loudnorm=I=-13.5:TP=-1.5:LRA=11[aud]')
        amap = ['-map', '[aud]', '-c:a', 'aac', '-b:a', '192k']
    elif suara:
        cmd += ['-i', suara]
        f.append(f'[{2 * len(KLIP)}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{t:.3f},loudnorm=I=-13.5:TP=-1.5:LRA=11[aud]')
        amap = ['-map', '[aud]', '-c:a', 'aac', '-b:a', '192k']
    else:
        cmd += ['-f', 'lavfi', '-t', f'{t:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
        amap = ['-map', f'{2 * len(KLIP)}:a', '-c:a', 'aac', '-b:a', '128k']
    cmd += ['-filter_complex', ';'.join(f), '-map', f'[{cur}]'] + amap + [
        '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-r', '30', '-shortest', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    print(out, f'{t:.2f} dtk')


if __name__ == '__main__':
    main()
