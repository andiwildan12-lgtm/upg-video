# Gaya baku tampilan video UPG (keputusan Dir, 1 Des 2026)

Berlaku untuk **semua jalur video UPG** (MOTION, MOTION + FOOTAGE, SERIAL CERITA 3D, EDUKASI DOKTER & POV STAF, EDIT REKAMAN, HALAMAN KERTAS PERKENALAN DOKTER), "sebisa mungkin, terutama logo, subtitle, dan label kertas" (kata Dir). Hanya untuk UPG; Ruma Dental tidak memakai aturan ini.
Asal: trial `upg-video-projects/trial-kertas-arham-full` (drg. Arham, "Habis scaling kok gigi terasa bercelah?"), V1–V5, 1 Des 2026.

## 4 unsur wajib
| Unsur | Ketentuan | Di template |
|---|---|---|
| **1. Hook footage** | Jalur yang memakai footage asli dibuka dengan **footage penuh layar + judul hook** (bukan halaman kertas, bukan animasi). MOTION / 3D tanpa footage: tidak berlaku | edukasi `titles.kind:"hook"`; rekaman: potongan pertama + label |
| **2. Label kertas B** | Pengganti pill putih + emoji dan label teks layar: **kertas putih tepi sobek** (#FFFDF7), miring −2°, bayangan lembut, **selotip** krem di sudut kanan atas, **label kecil oranye** Nunito 900 (mis. "LANGKAH 1", "PENJELASAN DOKTER"), teks utama **Courier Prime 700** gelap #2A2A2A dengan **stabilo oranye** (rgba 250,114,9,.47). **Tanpa emoji.** Posisi di atas kepala (y ±300) | edukasi: `titles` `kind:"pill"` + `"top"`; rekaman: `labels` + `"top"` |
| **3. Subtitle S1** | **Satu kalimat utuh tampil diam** (tidak berjalan per kata), putih tebal Nunito 900 bergaris tepi gelap, **1–2 kata kunci oranye** #FA7209 per kalimat. **Tanpa penanda pembicara** (tidak ada label "drg. …"/"Pasien" saat orang bicara). Nama dokter hanya muncul di **perkenalan dokter** (name tag kertas atau halaman kertas) | edukasi: bawaan; kalimat rapi lewat `"kalimat": [...]` di edit.json; rekaman: `CAPTIONS` + `hl` |
| **4. Logo UPG oranye kiri atas** | `logo-upg-mendatar.png` (oranye), lebar 270 px, **x 60, y 160**, bayangan gelap tipis, **tampil sepanjang video** (kecuali penutup oranye) supaya potongan/screenshot tetap ketahuan dari UPG. Tidak disembunyikan saat label/kartu tampil | edukasi `"logo": true` (bawaan); rekaman `LOGO_BUG` |

Name tag (perkenalan dokter di jalur 4): label kertas sobek berisi **"drg. Nama"** bertulisan mesin ketik + stabilo oranye.

## Penerapan per jalur
- **EDUKASI DOKTER & POV STAF, HALAMAN KERTAS**: sudah bawaan `edukasi/template` (Gaya 1 dan Gaya 3).
- **EDIT REKAMAN**: sudah bawaan `rekaman/template` (subtitle S1, label kertas, logo oranye kiri atas). Kartu promo tetap.
- **MOTION / MOTION + FOOTAGE / SERIAL 3D** (HTML): tambahkan logo pojok dan, bila ada teks layar/subtitle narasi, pakai potongan CSS di bawah. Ilustrasi/3D sendiri tidak berubah.

```html
<style>
@font-face{font-family:"Courier Prime";font-weight:700;src:url(courier-prime-latin-700-normal.woff2)}
.upg-logo{position:absolute;left:60px;top:160px;width:270px;filter:drop-shadow(0 1px 2px rgba(0,0,0,.45)) drop-shadow(0 2px 8px rgba(0,0,0,.25))}
.label-kertas{position:absolute;top:300px;left:50%;transform:translateX(-50%) rotate(-2deg);filter:drop-shadow(0 8px 10px rgba(0,0,0,.28))}
.label-kertas .kertas{background:#FFFDF7;padding:18px 44px 22px;clip-path:polygon(0% 6%,8% 1%,17% 5%,27% 0%,38% 4%,49% 1%,60% 5%,71% 0%,82% 4%,92% 1%,100% 5%,99% 50%,100% 95%,90% 100%,79% 96%,68% 100%,57% 95%,46% 99%,35% 95%,24% 100%,13% 96%,3% 100%,0% 94%,1% 50%)}
.label-kertas .kecil{font:900 36px Nunito;color:#FA7209;letter-spacing:1px}
.label-kertas .utama{font:700 64px "Courier Prime";color:#2A2A2A;white-space:nowrap}
.label-kertas .utama span{background:linear-gradient(transparent 38%,rgba(250,114,9,.47) 38%,rgba(250,114,9,.47) 92%,transparent 92%);padding:0 6px}
.label-kertas .selotip{position:absolute;right:-16px;top:-14px;width:140px;height:40px;background:rgba(236,224,196,.85);transform:rotate(-8deg)}
.sub-s1{position:absolute;left:90px;right:150px;top:1240px;text-align:center;font:900 66px/1.25 Nunito;color:#fff;
  text-shadow:0 0 2px #141414,3px 3px 0 #141414,-3px -3px 0 #141414,3px -3px 0 #141414,-3px 3px 0 #141414,0 4px 0 #141414,0 -4px 0 #141414,4px 0 0 #141414,-4px 0 0 #141414,0 6px 14px rgba(0,0,0,.45)}
.sub-s1 b{color:#FA7209}
</style>
<img class="upg-logo" src="logo-upg-mendatar.png">
<div class="label-kertas"><div class="kertas"><div class="kecil">LANGKAH 1</div><div class="utama"><span>Ditanya dulu</span></div></div><div class="selotip"></div></div>
<div class="sub-s1">Sudah pernah bersihkan <b>karang gigi?</b></div>
```

## Yang tidak berubah
Penutup standar organik (oranye menyapu, logo putih, "Jangan tunggu sakit untuk ke dokter gigi." + CTA), tanpa musik untuk organik, privasi/mosaik, gerbang ACC, kartu checklist/chat (kartu ilustrasi tetap).

- **Subtitle dipatok dari bawah (perbaikan Dental Spa V8, 11 Des 2026):** `.sub-s1{top:auto;bottom:400px}` sehingga subtitle 3–4 baris tumbuh ke atas dan ujung bawahnya tetap di y 1520 (batas area aman). Jangan memakai `top` tetap untuk subtitle.
