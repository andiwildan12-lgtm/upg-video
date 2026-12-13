// Membangun aset 3D rahang bawah (satuan mm) dari medan jarak (SDF) + marching cubes, lalu menyimpannya
// sebagai file biner di public/model. Dijalankan sekali: node scripts/bangun-model.mjs
// Isi: mahkota tiap jenis gigi (lokal), gigi penyangga yang sudah dibentuk (stump), jembatan 3 unit (koordinat dunia),
// gusi lengkung utuh dengan papila + ridge di bekas geraham, lidah, dan layout.json (posisi/rotasi tiap gigi).
import fs from "node:fs";
import path from "node:path";
import * as THREE from "three";
import { MarchingCubes } from "three/examples/jsm/objects/MarchingCubes.js";

const OUT = path.resolve("public/model");
fs.mkdirSync(OUT, { recursive: true });

// ---------- matematika SDF ----------
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * 0.25; };
const smax = (a, b, k) => -smin(-a, -b, k);
const elips = (x, y, z, rx, ry, rz) => {
  const k0 = Math.hypot(x / rx, y / ry, z / rz), k1 = Math.hypot(x / (rx * rx), y / (ry * ry), z / (rz * rz));
  return k1 === 0 ? -Math.min(rx, ry, rz) : (k0 * (k0 - 1)) / k1;
};

// ---------- jenis gigi (lokal: x = mesio-distal, y = atas dari garis gusi, z = ke arah pipi/bibir) ----------
// semua ukuran mm, mendekati ukuran rata-rata gigi bawah dewasa
const JENIS = {
  seri1: { w: 5.2, bl: 6.0, h: 9.0 },
  seri2: { w: 5.8, bl: 6.4, h: 9.4 },
  taring: { w: 7.0, bl: 7.6, h: 10.5 },
  pm1: { w: 7.0, bl: 7.6, h: 8.4 },
  pm2: { w: 7.2, bl: 8.2, h: 8.0 },
  m1: { w: 11.0, bl: 10.4, h: 7.4 },
  m2: { w: 10.4, bl: 10.0, h: 7.2 },
};

const smooth = (t) => t * t * (3 - 2 * t);
// badan mahkota: denah superelips (sisi kontak agak datar, sudut membulat), menyempit ke leher -> lekukan alami dekat gusi
const badan = (x, y, z, rx, rz, h, n = 2.6, leher = 0.74, atasDatar = 1.3) => {
  const t = clamp(y / (h * 0.5), 0, 1);
  const f = leher + (1 - leher) * smooth(t);
  const ax = rx * f, az = rz * f;
  const rho = Math.pow(Math.pow(Math.abs(x) / ax, n) + Math.pow(Math.abs(z) / az, n), 1 / n);
  const dPlan = (rho - 1) * Math.min(ax, az) * 0.92;
  return smax(dPlan, y - (h - atasDatar), 1.2);
};
// mahkota anatomis: dinding menggembung di sepertiga leher lalu menyempit ke meja kunyah (meja kunyah lebih sempit pipi-lidah),
// permukaan kunyah = medan tinggi dari tonjol berbentuk kerucut membulat (lereng tonjol bertemu jadi alur V, bukan bola),
// ditambah punggung tepi (marginal ridge) di sisi depan-belakang dan fisura tipis di alur tengah.
const profil = (t, atas) => (t < 0.32 ? 0.74 + 0.26 * smooth(t / 0.32) : 1 - (1 - atas) * smooth((t - 0.32) / 0.68));
const kerucut = (du, dv, R, a) => { const r = Math.sqrt(du * du + dv * dv + 0.035) / R; return r >= 1 ? 0 : a * Math.pow(1 - r, 1.25); };
const mahkota = (x, y, z, rx, rz, h, opsi) => {
  const { tonjol, dasar, atasX = 0.92, atasZ = 0.8, n = 2.5, tepi = 1.2, fisura = 0.35, lobus = [] } = opsi;
  const t = clamp(y / h, 0, 1);
  const ax = rx * profil(t, atasX), az = rz * profil(t, atasZ);
  const rho = Math.pow(Math.pow(Math.abs(x) / ax, n) + Math.pow(Math.abs(z) / az, n), 1 / n);
  let dPlan = (rho - 1) * Math.min(ax, az) * 0.9;
  const u = x / (rx * atasX), v = z / (rz * atasZ);
  // lekuk lobus tegak di permukaan pipi (antara tonjol pipi), memudar ke arah leher
  if (z > 0) for (const gu of lobus) dPlan += 0.32 * Math.exp(-(((x / rx - gu) / 0.1) ** 2)) * smooth(clamp((t - 0.25) / 0.6, 0, 1));
  let tinggi = 0;
  for (const [cu, cv, R, a] of tonjol) tinggi = -smin(-tinggi, -kerucut(u - cu, v - cv, R, a), 0.35);
  // punggung tepi depan & belakang
  for (const su of [-1, 1]) { const dm = Math.hypot((u - su * 0.76) / 0.24, v / 0.62); if (dm < 1) tinggi = -smin(-tinggi, -tepi * Math.pow(1 - dm, 1.2), 0.3); }
  // fisura tengah (memanjang depan-belakang) yang tipis
  tinggi -= fisura * Math.exp(-((v / 0.07) ** 2)) * clamp(1.2 - Math.abs(u) * 1.3, 0, 1);
  const dAtas = (y - (h - dasar + tinggi)) / 1.5;
  return smax(dPlan, dAtas, 0.55);
};
const sdfGeraham = (x, y, z, w, bl, h) => mahkota(x, y, z, w / 2, bl / 2, h, {
  dasar: 3.0, n: 2.3, atasZ: 0.74, tepi: 1.6, lobus: [-0.2, 0.42],
  // 3 tonjol pipi (lebih rendah, membulat), 2 tonjol lidah (lebih tinggi, runcing) — u depan-belakang, v pipi(+)/lidah(-)
  tonjol: [[-0.5, 0.4, 0.8, 2.5], [0.1, 0.46, 0.74, 2.4], [0.64, 0.32, 0.58, 2.0], [-0.42, -0.44, 0.82, 2.9], [0.44, -0.44, 0.78, 2.8]],
});
const sdfPremolar = (x, y, z, w, bl, h, jenis = "pm2") => mahkota(x, y, z, w / 2, bl / 2, h, jenis === "pm1"
  ? { dasar: 4.2, n: 2.1, atasX: 0.86, atasZ: 0.7, tepi: 1.6, fisura: 0.2, tonjol: [[0, 0.2, 1.1, 3.5], [0, -0.55, 0.55, 1.4]] }
  : { dasar: 3.9, n: 2.15, atasX: 0.88, atasZ: 0.72, tepi: 1.6, fisura: 0.25, tonjol: [[0, 0.24, 1.05, 3.3], [-0.34, -0.5, 0.55, 1.8], [0.36, -0.5, 0.5, 1.6]] });
const sdfTaring = (x, y, z, w, bl, h) => {
  const rx = w / 2, rz = bl / 2;
  let d = badan(x, y, z, rx, rz * 0.9, h - 1.5, 2.2, 0.7, 1.0);
  // ujung taring: punggung meruncing ke tengah
  d = smin(d, smax(elips(x, y - (h - 3.2), z, rx * 0.78, 3.4, rz * 0.62), y - (h - 0.4) + Math.abs(x) * 0.55, 0.8), 1.2);
  return d;
};
const sdfSeri = (x, y, z, w, bl, h) => {
  const rx = w / 2, rz = bl / 2;
  // bilah tipis: denah pipih ke arah bibir-lidah, tepi gigit datar
  return badan(x, y, z, rx, rz * 0.62, h, 2.4, 0.62, 0.5);
};
const sdfJenis = (nama, x, y, z) => {
  const j = JENIS[nama];
  if (nama === "m1" || nama === "m2") return sdfGeraham(x, y, z, j.w, j.bl, j.h);
  if (nama === "pm1" || nama === "pm2") return sdfPremolar(x, y, z, j.w, j.bl, j.h, nama);
  if (nama === "taring") return sdfTaring(x, y, z, j.w, j.bl, j.h);
  return sdfSeri(x, y, z, j.w, j.bl, j.h);
};
// gigi yang sudah dibentuk untuk mahkota: dikecilkan rata ±1,4 mm, puncak diratakan membulat, tepi di garis gusi
const TEBAL = 1.15;
const sdfStump = (nama, x, y, z) => {
  const j = JENIS[nama];
  let d = sdfJenis(nama, x, y, z) + TEBAL;
  d = smax(d, y - (j.h - 1.5), 1.4);
  return d;
};

// ---------- lengkung rahang (parabola z = -k x^2), gigi diletakkan rapat bersentuhan ----------
const K = 0.042;
const URUT = ["seri1", "seri2", "taring", "pm1", "pm2", "m1", "m2"];
const titikKurva = (x) => [x, -K * x * x];
// panjang busur dari garis tengah
const busur = (() => {
  const tab = []; let s = 0, px = 0, pz = 0;
  for (let i = 0; i <= 6000; i++) { const x = i * 0.01; const z = -K * x * x; s += Math.hypot(x - px, z - pz); px = x; pz = z; tab.push([x, s]); }
  return tab;
})();
const xDariS = (s) => { for (const [x, ss] of busur) if (ss >= s) return x; return busur[busur.length - 1][0]; };
const sDariX = (x) => busur[Math.min(busur.length - 1, Math.round(Math.abs(x) / 0.01))][1];
const TUMPANG = 0.6; // titik kontak sedikit bertumpuk supaya mahkota benar-benar bersentuhan
const gigi = [];
for (const sisi of [1, -1]) {
  let s = 0;
  URUT.forEach((nama) => {
    const w = JENIS[nama].w;
    const sc = s + w / 2 - TUMPANG / 2;
    const x = sisi * xDariS(sc), [, z] = titikKurva(x);
    const nx = 2 * K * x, nz = 1, nl = Math.hypot(nx, nz);
    gigi.push({ nama, sisi, x, z, s: sc, sudut: Math.atan2(nx / nl, nz / nl), w });
    s += w - TUMPANG;
  });
}
// gigi yang hilang: geraham pertama sisi kanan (sisi = 1)
const HILANG = gigi.find((g) => g.sisi === 1 && g.nama === "m1");
const PENYANGGA = [gigi.find((g) => g.sisi === 1 && g.nama === "pm2"), gigi.find((g) => g.sisi === 1 && g.nama === "m2")];

const keLokal = (g, x, y, z) => {
  const dx = x - g.x, dz = z - g.z, c = Math.cos(g.sudut), s = Math.sin(g.sudut);
  // rotasi balik sebesar -sudut di sumbu y
  return [dx * c - dz * s, y, dx * s + dz * c];
};

// ---------- marching cubes ----------
const simpan = (nama, f, pusat, setengah, res) => {
  const mc = new MarchingCubes(res, new THREE.MeshBasicMaterial(), false, false, 2500000);
  const h = res / 2;
  for (let k = 0; k < res; k++) for (let j = 0; j < res; j++) for (let i = 0; i < res; i++) {
    const x = pusat[0] + ((i - h) / h) * setengah, y = pusat[1] + ((j - h) / h) * setengah, z = pusat[2] + ((k - h) / h) * setengah;
    mc.field[i + j * res + k * res * res] = -f(x, y, z);
  }
  mc.isolation = 0;
  mc.update();
  const n = mc.count;
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    pos[i * 3] = mc.positionArray[i * 3] * setengah + pusat[0];
    pos[i * 3 + 1] = mc.positionArray[i * 3 + 1] * setengah + pusat[1];
    pos[i * 3 + 2] = mc.positionArray[i * 3 + 2] * setengah + pusat[2];
    const v = new THREE.Vector3(mc.normalArray[i * 3], mc.normalArray[i * 3 + 1], mc.normalArray[i * 3 + 2]).normalize();
    nor[i * 3] = v.x; nor[i * 3 + 1] = v.y; nor[i * 3 + 2] = v.z;
  }
  const buf = Buffer.concat([Buffer.from(new Uint32Array([n]).buffer), Buffer.from(pos.buffer), Buffer.from(nor.buffer)]);
  fs.writeFileSync(path.join(OUT, nama + ".bin"), buf);
  console.log(nama, n, "titik");
};

// mahkota lokal per jenis (y dari -5 sampai ~11)
for (const nama of URUT) {
  const j = JENIS[nama];
  simpan("gigi-" + nama, (x, y, z) => Math.max(sdfJenis(nama, x, y, z), -(y + 4.5)), [0, j.h / 2 - 1.5, 0], Math.max(j.w, j.bl, j.h + 7) / 2 + 1.2, 96);
}
for (const nama of ["pm2", "m2"]) {
  const j = JENIS[nama];
  simpan("stump-" + nama, (x, y, z) => Math.max(sdfStump(nama, x, y, z), -(y + 4.5)), [0, j.h / 2 - 1.5, 0], Math.max(j.w, j.bl, j.h + 7) / 2 + 1.2, 96);
}

// ---------- jembatan 3 unit (koordinat dunia, posisi terpasang) ----------
const RIDGE = -0.2; // puncak gusi di bekas geraham
const sdfJembatan = (x, y, z) => {
  const [a, b] = PENYANGGA;
  const la = keLokal(a, x, y, z), lb = keLokal(b, x, y, z), lm = keLokal(HILANG, x, y, z);
  // luar: mahkota penyangga (bentuk gigi asli) + pontik geraham, dilebur di titik kontak (konektor)
  let luarA = smax(sdfJenis("pm2", ...la), -(la[1] + 0.25), 0.3);
  let luarB = smax(sdfJenis("m2", ...lb), -(lb[1] + 0.25), 0.3);
  const jm = JENIS.m1;
  // pontik: mahkota geraham tanpa akar, dasar membulat menyentuh ridge gusi
  let pontik = smax(sdfGeraham(lm[0], lm[1], lm[2], jm.w, jm.bl, jm.h), -(lm[1] - (RIDGE + 0.15)), 2.2);
  let d = smin(smin(luarA, pontik, 0.7), luarB, 0.7);
  // celah antar unit (embrasure) di atas dan di bawah titik sambung, supaya tetap terbaca sebagai tiga gigi
  for (const sx of [-1, 1]) {
    const bx = sx * (jm.w / 2 - 0.3);
    d = smax(d, -elips(lm[0] - bx, lm[1] - (jm.h + 0.4), lm[2], 0.55, 1.9, jm.bl), 0.35);
    d = smax(d, -elips(lm[0] - bx, lm[1] - 0.6, lm[2], 0.6, 1.5, jm.bl), 0.35);
  }
  // rongga: tempat gigi penyangga masuk (sedikit lebih besar dari stump), terbuka di bawah
  d = smax(d, -(sdfStump("pm2", ...la) - 0.12), 0.15);
  d = smax(d, -(sdfStump("m2", ...lb) - 0.12), 0.15);
  return d;
};
{
  const cx = (PENYANGGA[0].x + PENYANGGA[1].x) / 2, cz = (PENYANGGA[0].z + PENYANGGA[1].z) / 2;
  simpan("jembatan", sdfJembatan, [cx, 3, cz], 16, 180);
}

// ---------- gusi: satu lengkung utuh, papila di sela gigi, ridge membulat di bekas geraham ----------
const kontak = []; // posisi busur titik kontak per sisi
for (const sisi of [1, -1]) {
  const gs = gigi.filter((g) => g.sisi === sisi);
  for (let i = 0; i < gs.length - 1; i++) kontak.push({ sisi, s: (gs[i].s + gs[i + 1].s) / 2, dekatHilang: sisi === 1 && (gs[i].nama === "m1" || gs[i + 1].nama === "m1") });
}
const sUjung = Math.max(...gigi.map((g) => g.s + g.w / 2));
const tinggiGusi = (sisi, s) => {
  let h = 0.7;
  for (const k of kontak) if (k.sisi === sisi) {
    const g = Math.exp(-((s - k.s) ** 2) / (2 * 0.9 * 0.9));
    h += 0 * g;
  }
  // papila garis tengah (antara dua gigi seri)

  if (sisi === 1) {
    const w = Math.exp(-(((s - HILANG.s) / (HILANG.w * 0.5)) ** 6));
    h = h * (1 - w) + RIDGE * w;
  }
  return h;
};
const sdfGusi = (px, py, pz) => {
  // titik terdekat pada kurva (Newton)
  let x = px;
  for (let i = 0; i < 6; i++) {
    const z = -K * x * x, dz = -2 * K * x;
    const f = (x - px) + (z - pz) * dz, df = 1 + dz * dz + (z - pz) * (-2 * K);
    x -= f / df;
  }
  const cz = -K * x * x, nx = 2 * K * x, nl = Math.hypot(nx, 1);
  const u = ((px - x) * nx + (pz - cz) * 1) / nl; // + = ke arah pipi
  const s = sDariX(x), sisi = x >= 0 ? 1 : -1;
  const atas = tinggiGusi(sisi, Math.abs(s) * 1) ;
  // penampang membulat: lebar ±6,8 mm, bahu pipi sedikit lebih rendah
  const lebar = 6.2, bawah = -13, r = 3.4;
  const cy = (atas + bawah) / 2, hh = (atas - bawah) / 2;
  const qx = Math.abs(u) - (lebar - r), qy = Math.abs(py - cy) - (hh - r);
  let d = Math.hypot(Math.max(qx, 0), Math.max(qy, 0)) + Math.min(Math.max(qx, qy), 0) - r;
  // tutup di belakang geraham kedua
  const e = Math.abs(s) - (sUjung + 14);
  if (e > 0) d = d > 0 ? Math.hypot(d, e) : Math.max(d, e);
  return d;
};
// papila: tonjolan gusi kecil di sela dua gigi (tidak membuat alur di sisi pipi)
const papila = kontak.filter((k) => !k.dekatHilang).map((k) => {
  const x = k.sisi * xDariS(k.s), z = -K * x * x, nx = 2 * K * x;
  return { x, z, sudut: Math.atan2(nx / Math.hypot(nx, 1), 1 / Math.hypot(nx, 1)) };
});
papila.push({ x: 0, z: 0, sudut: 0 });
const sdfGusiPapila = (x, y, z) => {
  let d = sdfGusi(x, y, z);
  for (const p of papila) {
    if (Math.abs(x - p.x) > 6 || Math.abs(z - p.z) > 6) continue;
    const l = keLokal(p, x, y, z);
    d = smin(d, elips(l[0], l[1] - 1.0, l[2], 1.5, 1.9, 3.6), 1.2);
  }
  return d;
};
simpan("gusi", sdfGusiPapila, [0, -2, -20], 42, 250);

// pipi + lipatan mukosa di sisi luar lengkung (seperti foto intraoral dengan pipi ditarik)
const sdfPipi = (px, py, pz) => {
  let x = px;
  for (let i = 0; i < 6; i++) { const z = -K * x * x, dz = -2 * K * x; const f = (x - px) + (z - pz) * dz, df = 1 + dz * dz + (z - pz) * (-2 * K); x -= f / df; }
  const cz = -K * x * x, nx = 2 * K * x, nl = Math.hypot(nx, 1);
  const u = ((px - x) * nx + (pz - cz)) / nl;
  const s = sDariX(x);
  const kotak = (cu, cy, hu, hy, r) => { const qx = Math.abs(u - cu) - (hu - r), qy = Math.abs(py - cy) - (hy - r); return Math.hypot(Math.max(qx, 0), Math.max(qy, 0)) + Math.min(Math.max(qx, qy), 0) - r; };
  let d = smin(kotak(15.5, -1.5, 1.6, 9.5, 1.5), kotak(10.5, -11, 6.5, 2.2, 2.0), 3.5);
  const e = Math.abs(s) - (sUjung + 6);
  if (e > 0) d = d > 0 ? Math.hypot(d, e) : Math.max(d, e);
  return d;
};
// (pipi tidak dipakai: terlihat seperti balok di depan gusi)

// lidah (sederhana, di dalam lengkung, lebih rendah dari gusi)
simpan("lidah", (x, y, z) => elips(x, y + 7.0, z + 23, 18, 3.4, 20), [0, -7, -23], 22, 90);

fs.writeFileSync(path.join(OUT, "layout.json"), JSON.stringify({
  gigi: gigi.map(({ nama, sisi, x, z, sudut }) => ({ nama, sisi, x, z, sudut })),
  hilang: { x: HILANG.x, z: HILANG.z, sudut: HILANG.sudut },
  penyangga: PENYANGGA.map(({ nama, x, z, sudut }) => ({ nama, x, z, sudut })),
  ridge: RIDGE,
}, null, 1));
console.log("selesai");
