#!/usr/bin/env bash
# Potong 8 adegan dari footage Drive Behel/Ortho (aset-drive/behel-ortho), 1080x1920 30 fps, tanpa audio.
# Durasi adegan = timing naskah suara V2 (lihat naskah-suara.md). Jalankan dari folder proyek.
set -e
A=../../aset-drive/behel-ortho
mkdir -p work/adegan
# nomor klip mulai(dtk) durasi(dtk) kecepatan(1=normal, <1 = diperlambat) blur(0/1)
while read n klip mulai dur cepat blur; do
  vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=PTS/${cepat},fps=30,eq=brightness=0.03:saturation=1.05"
  [ "$blur" = 1 ] && vf="$vf,gblur=sigma=28"
  ffmpeg -nostdin -v error -y -ss "$mulai" -i "$A/$klip.MOV" -t "$dur" -an -vf "$vf" -c:v libx264 -crf 18 -pix_fmt yuv420p "work/adegan/a$n.mp4"
done <<'EOF'
1 3491 0.5 5.62 1 0
2 3490 0.0 3.68 1 0
3 3485 0.0 4.66 0.78 0
4 3493 0.0 4.86 1 0
5 3498 1.5 2.54 1 0
6 3496 2.5 2.51 1 0
7 3487 1.0 5.79 1 1
8 3491 0.8 10.38 1 1
EOF
