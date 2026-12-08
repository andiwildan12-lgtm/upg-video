#!/usr/bin/env bash
# Potong 9 adegan V3 dari footage Drive Behel/Ortho, 1080x1920 30 fps, tanpa audio, HDR iPhone -> SDR bt709.
# Durasi = batas kalimat narasi Rocky V5 (audio/narasi-rocky-v5-uupege.mp3) + crossfade 0,3 dtk (lihat src/rakit-v3.py). Jalankan dari folder proyek.
set -e
A=../../aset-drive/behel-ortho
mkdir -p work/v3/adegan
TM="zscale=tin=arib-std-b67:pin=bt2020:min=bt2020nc:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
# nomor klip mulai(dtk) durasi(dtk) kecepatan blur potong(- = tidak; crop=... untuk membuang wajah dokter)
while read n klip mulai dur cepat blur potong; do
  pc=""; [ "$potong" != "-" ] && pc="$potong,"
  vf="$TM,${pc}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=PTS/${cepat},fps=30,eq=contrast=1.06:saturation=1.08"
  [ "$blur" = 1 ] && vf="$vf,gblur=sigma=28"
  ffmpeg -nostdin -v error -y -ss "$mulai" -i "$A/$klip.MOV" -t "$dur" -an -vf "$vf" -c:v libx264 -crf 18 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 "work/v3/adegan/a$n.mp4"
done <<'DAFTAR'
1 3491 0.5 5.68 1 0 -
2 3490 0.0 3.61 1 0 -
3 3487 4.0 4.63 1 0 -
4 3493 0.0 4.98 1 0 -
5 3498 1.5 2.39 1 0 crop=585:1040:305:880
6 3496 2.5 2.54 1 0 -
7 3487 1.0 5.86 1 1 -
8 3491 0.8 8.49 1 1 -
9 3487 3.0 6.03 1 1 -
DAFTAR
