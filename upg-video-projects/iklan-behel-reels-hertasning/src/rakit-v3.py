#!/usr/bin/env python3
"""Rakit iklan Reels behel V3: adegan (src/potong-v3.sh) + overlay bergerak (src/render_overlay.py) + crossfade + narasi Rocky V3.
Narasi dipotong setelah "Ini progres pasien behel kami di U-pege." (30,58 dtk) dan diberi jeda 3,2 dtk supaya pasien 1-3 sempat terlihat,
lalu "Gigitan terbuka pun kini lebih rapi!" jatuh tepat saat kartu gigitan terbuka ditempel.
Pakai (dari folder proyek): python3 src/rakit-v3.py out/iklan-behel-reels-hertasning-V3.mp4"""
import subprocess, sys

DUR = [5.68, 3.61, 4.63, 4.98, 2.39, 2.54, 5.86, 8.49, 6.03]  # V5 (narasi Uupe-ge); V4: [5.72, 3.73, 4.79, 5.02, 2.35, 2.62, 5.86, 8.49, 5.95]
XF = 0.3
SUARA, POTONG, JEDA = 'audio/narasi-rocky-v5-uupege.mp3', 30.18, 3.2  # V4: narasi-rocky-v4-uupege.mp3, 30.51


def main():
    out = sys.argv[1]
    subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.'], check=True)
    n = len(DUR)
    inp, f = [], []
    for i in range(n):
        inp += ['-i', f'work/v3/adegan/a{i + 1}.mp4', '-framerate', '30', '-i', f'work/v3/ov{i + 1:02d}/f%04d.png']
    for i in range(n):
        v, o = 2 * i, 2 * i + 1
        f.append(f'[{o}:v]format=rgba,tpad=stop_mode=clone:stop_duration={DUR[i]:.2f},trim=duration={DUR[i]:.3f}[ov{i}]')
        f.append(f'[{v}:v]setpts=PTS-STARTPTS[bg{i}];[bg{i}][ov{i}]overlay=0:0:shortest=1,format=yuv420p,settb=1/30,fps=30[s{i}]')
    cur, t = 's0', DUR[0]
    for i in range(1, n):
        f.append(f'[{cur}][s{i}]xfade=transition=fade:duration={XF}:offset={t - XF:.3f}[x{i}]')
        cur, t = f'x{i}', t + DUR[i] - XF
    inp += ['-i', SUARA]
    a = 2 * n
    f.append(f'[{a}:a]aresample=48000,aformat=channel_layouts=stereo,asplit[sa][sb]')
    f.append(f'[sa]atrim=0:{POTONG},asetpts=PTS-STARTPTS,apad=pad_dur={JEDA}[na]')
    f.append(f'[sb]atrim=start={POTONG},asetpts=PTS-STARTPTS[nb]')
    f.append(f'[na][nb]concat=n=2:v=0:a=1,apad,atrim=0:{t:.3f},loudnorm=I=-13.5:TP=-1.5:LRA=11[aud]')
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y'] + inp + ['-filter_complex', ';'.join(f), '-map', f'[{cur}]', '-map', '[aud]',
           '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p',
           '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-r', '30', '-t', f'{t:.3f}', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    print(out, f'{t:.2f} dtk')


if __name__ == '__main__':
    main()
