// Aset 3D gigi depan atas (mm) dari medan jarak (SDF) + marching cubes, disimpan biner di public/model.
// Dijalankan sekali: node scripts/bangun-model.mjs  (±1 menit). Hasil .bin tidak di-commit.
// Sumbu dunia: x kanan layar, y atas (garis gusi di y = 0, mahkota menggantung ke bawah), z ke arah kamera (bibir).
// Isi: gigi per jenis (kiri & kanan), gigi fokus dengan tepi tidak rata, komposit mentah/jadi, veneer keramik, gusi.
import fs from "node:fs";
import path from "node:path";
import * as THREE from "three";
import { MarchingCubes } from "three/examples/jsm/objects/MarchingCubes.js";

const OUT = path.resolve("public/model");
fs.mkdirSync(OUT, { recursive: true });

const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const smooth = (t) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * 0.25; };
const smax = (a, b, k) => -smin(-a, -b, k);
const elips = (x, y, z, rx, ry, rz) => {
  const k0 = Math.hypot(x / rx, y / ry, z / rz), k1 = Math.hypot(x / (rx * rx), y / (ry * ry), z / (rz * rz));
  return k1 === 0 ? -Math.min(rx, ry, rz) : (k0 * (k0 - 1)) / k1;
};

// ukuran rata-rata gigi atas dewasa (lebar mesio-distal, tebal labio-palatal, tinggi mahkota)
const JENIS = {
  sentral: { w: 8.6, bl: 7.0, h: 10.6, sudutM: 0.93, sudutD: 0.84, tip: 0.07, leher: 0.8 },
  lateral: { w: 6.6, bl: 6.0, h: 9.0, sudutM: 0.88, sudutD: 0.74, tip: 0.13, leher: 0.78 },
  taring: { w: 7.6, bl: 8.0, h: 10.2, taring: true, tip: 0.17 },
  premolar: { w: 7.0, bl: 9.0, h: 8.2, taring: true, tip: 0.1 },
};
const URUT = ["sentral", "lateral", "taring", "premolar"];

// gigi lokal: x mesio-distal (mesial = -x, ke arah garis tengah), v = jarak ke bawah dari garis gusi, z ke bibir.
// Permukaan bibir (labial) cembung, paling menonjol di sepertiga leher; menipis jadi bilah di tepi gigit;
// sudut mesial lebih tajam dari sudut distal. Di atas garis gusi (v < 0) bentuk berlanjut sebagai akar (tertutup gusi).
const labial = (t, rz) => rz - 1.1 * (t - 0.22) * (t - 0.22);
const gigiLokal = (nama, x, y, z, opsi = {}) => {
  const j = JENIS[nama], rx = j.w / 2, rz = j.bl / 2, h = j.h;
  const v = -y, t = clamp(v / h, 0, 1);
  let ax = rx * ((j.leher ?? 0.8) + (1 - (j.leher ?? 0.8)) * smooth(t / 0.42));
  if (j.taring) ax = rx * (0.7 + 0.3 * smooth(t / 0.45)) * (1 - 0.45 * smooth((t - 0.6) / 0.4));
  // sudut tepi gigit membulat (mesial sudutM, distal sudutD)
  const tc = x < 0 ? (j.sudutM ?? 0.7) : (j.sudutD ?? 0.7);
  if (!j.taring && t > tc) ax *= Math.sqrt(Math.max(0.02, 1 - ((t - tc) / (1.02 - tc)) ** 2));
  const az = rz * (1 - 0.8 * smooth((t - 0.12) / 0.88));
  const zc = labial(t, rz) - az;
  const n = 2.3;
  const rho = Math.pow(Math.pow(Math.abs(x) / ax, n) + Math.pow(Math.abs(z - zc) / az, n), 1 / n);
  let d = (rho - 1) * Math.min(ax, az) * 0.85;
  // tepi gigit: lurus (seri) atau meruncing ke ujung (taring)
  const ujung = j.taring ? h - 1.9 * Math.abs(x) / rx : h;
  d = smax(d, v - ujung, j.taring ? 0.8 : 0.45);
  d = smax(d, -(v + 6), 0.5); // potong akar di dalam gusi
  // lekuk perkembangan halus di permukaan bibir (dua alur tegak samar) + mamelon sangat tipis di tepi
  if (!j.taring) {
    for (const gx of [-0.36, 0.36]) d += 0.035 * Math.exp(-(((x / rx - gx) / 0.2) ** 2)) * smooth((t - 0.2) / 0.5) * (z > zc ? 1 : 0);
  }
  // tepi tidak rata pada gigi fokus: sudut mesial-gigit terkikis/patah kecil + tepi sedikit bergelombang
  if (opsi.rusak) {
    d = smax(d, -elips(x + rx * 0.82, v - (h + 0.15), z - zc, 2.0, 2.3, 6), 0.35);
    d = smax(d, -elips(x - rx * 0.15, v - (h + 0.55), z - zc, 1.5, 1.0, 6), 0.3);
  }
  return d;
};

// ---------- lengkung gigi atas (parabola, gigi rapat bersentuhan) ----------
const K = 0.038;
const busur = (() => {
  const tab = []; let s = 0, px = 0, pz = 0;
  for (let i = 0; i <= 5000; i++) { const x = i * 0.01; const z = -K * x * x; s += Math.hypot(x - px, z - pz); px = x; pz = z; tab.push([x, s]); }
  return tab;
})();
const xDariS = (s) => { for (const [x, ss] of busur) if (ss >= s) return x; return busur[busur.length - 1][0]; };
const TUMPANG = 0.15; // gigi bersentuhan rapi, tidak saling tumpang (keputusan Dir: jangan terlihat crowded)
const gigi = [];
for (const sisi of [1, -1]) {
  let s = 0;
  URUT.forEach((nama) => {
    const w = JENIS[nama].w;
    const sc = s + w / 2 - TUMPANG / 2;
    const x = sisi * xDariS(sc), z = -K * x * x;
    const nx = 2 * K * x, nl = Math.hypot(nx, 1);
    gigi.push({ nama, sisi, x, z, s: sc, w, sudut: Math.atan2(nx / nl, 1 / nl), tip: JENIS[nama].tip });
    s += w - TUMPANG;
  });
}
const FOKUS = gigi.find((g) => g.sisi === -1 && g.nama === "sentral"); // gigi seri tengah kiri layar (kanan pasien)

// dunia → lokal gigi (putar balik sudut lengkung + kemiringan mahkota; untuk sisi -1 sumbu x dicerminkan supaya mesial tetap -x)
const keLokal = (g, x, y, z) => {
  const dx = x - g.x, dz = z - g.z, c = Math.cos(g.sudut), s = Math.sin(g.sudut);
  let lx = dx * c - dz * s, lz = dx * s + dz * c, ly = y;
  // kemiringan mahkota: tepi gigit condong ke garis tengah
  const a = g.tip * g.sisi, ca = Math.cos(a), sa = Math.sin(a);
  const rx = lx * ca - ly * sa, ry = lx * sa + ly * ca;
  return [rx * g.sisi, ry, lz];
};

// ---------- marching cubes ----------
const simpan = (nama, f, pusat, setengah, res) => {
  const mc = new MarchingCubes(res, new THREE.MeshBasicMaterial(), false, false, 3000000);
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
  fs.writeFileSync(path.join(OUT, nama + ".bin"), Buffer.concat([Buffer.from(new Uint32Array([n]).buffer), Buffer.from(pos.buffer), Buffer.from(nor.buffer)]));
  console.log(nama, n, "titik");
};

// semua gigi dibangun di koordinat dunia (posisi akhir), jadi bentuk, warna, dan sudut sama persis di setiap adegan
const kotakGigi = (g) => [g.x, -4, g.z];
for (const g of gigi) {
  const nama = `gigi-${g.nama}-${g.sisi > 0 ? "ka" : "ki"}`;
  simpan(nama, (x, y, z) => gigiLokal(g.nama, ...keLokal(g, x, y, z), { rusak: g === FOKUS }), kotakGigi(g), 9.5, 110);
}
// gigi fokus dalam keadaan utuh (bentuk ideal) dipakai sebagai acuan bentuk akhir komposit/veneer
const utuh = (x, y, z) => gigiLokal("sentral", ...keLokal(FOKUS, x, y, z));
const rusak = (x, y, z) => gigiLokal("sentral", ...keLokal(FOKUS, x, y, z), { rusak: true });
const lokF = (x, y, z) => keLokal(FOKUS, x, y, z);
// sisi bibir saja: depan 55% ketebalan mahkota, dan berhenti sebelum titik kontak dengan gigi sebelah
const batasKulit = (x, y, z) => {
  const [lx, ly, lz] = lokF(x, y, z), j = JENIS.sentral, t = clamp(-ly / j.h, 0, 1), rz = j.bl / 2, rx = j.w / 2;
  const az = rz * (1 - 0.8 * smooth((t - 0.12) / 0.88)), zl = labial(t, rz);
  const ax = rx * (0.8 + 0.2 * smooth(t / 0.42));
  return Math.max(-(lz - (zl - 2 * az * 0.55)), Math.abs(lx) - ax * 0.9);
};
// kulit di permukaan bibir. Permukaan depan gigi utuh digeser maju sedikit (bukan seluruh gigi ditebalkan),
// jadi panjang dan bentuk tepi gigit tetap sama dengan gigi sebelahnya. Ketebalan menipis halus ke sisi samping
// dan ke leher (tidak ada anak tangga); tepi belakang kulit ada di bidang tengah gigi, tidak terlihat dari depan.
const kulit = (tebal, akhir, berongga) => (x, y0, z) => {
  const y = y0 - 0.2; // naik 0,2 mm: tepi gigit sejajar gigi sebelah, tepi leher masuk sedikit ke gusi
  const [lx, ly, lz] = lokF(x, y, z), j = JENIS.sentral, u = lx / (j.w / 2), t = clamp(-ly / j.h, 0, 1);
  const th = 0.06 + (tebal - 0.06) * (1 - smooth((Math.abs(u) - 0.45) / 0.4)) * smooth((-ly - akhir) / 2.6) * (1 - 0.5 * smooth((t - 0.85) / 0.15));
  const maju = gigiLokal("sentral", lx, ly, lz - th);
  // dimekarkan 0,1 mm supaya permukaannya tidak berimpit dengan gigi asli (bintik hitam z-fighting)
  let d = Math.min(maju, utuh(x, y, z)) - 0.05;
  if (berongga) d = smax(d, -(rusak(x, y0, z) + 0.02), 0.04);
  const rz = j.bl / 2, az = rz * (1 - 0.8 * smooth((t - 0.12) / 0.88)), zc = labial(t, rz) - az;
  d = smax(d, -(lz - zc), 0.2); // hanya separuh depan
  return smax(d, -(-ly - (akhir + 1.3 * u * u)), 0.2); // batas leher melengkung mengikuti garis gusi
};
// DIRECT — komposit jadi: lapisan 0,4 mm + mengisi sudut yang patah
const kompositJadi = kulit(0.25, -0.2, false);
// DIRECT — komposit mentah: gumpalan pasta lebih tebal dan belum rata di 2/3 bawah, sedikit berlebih di sudut yang patah
const kompositMentah = (x, y, z) => {
  const [lx, ly, lz] = lokF(x, y, z);
  const gumpal = 0.28 * Math.exp(-(((lx + 1.4) ** 2) / 7 + ((ly + 8.2) ** 2) / 6)) + 0.18 * Math.sin(lx * 0.8 + 1) * Math.sin(ly * 0.6);
  let d = utuh(x, y, z) - 0.42 - gumpal;
  d = smax(d, -(rusak(x, y, z) + 0.01), 0.05);
  d = smax(d, batasKulit(x, y, z) - 0.3, 0.5);
  d = smax(d, elips(lx + 1.0, ly + 8.3, lz - 2, 3.3, 3.4, 12) * 0.8, 1.0); // gumpalan lonjong, bukan kotak
  return smin(d, elips(lx + 3.1, ly + 10.7, lz - 0.6, 1.6, 1.0, 1.2), 0.7);
};
// INDIRECT — veneer keramik: kulit 0,6 mm menutup permukaan bibir dan membungkus tepi gigit
const veneer = kulit(0.35, -0.2, true);
const pF = [FOKUS.x, -6, FOKUS.z];
simpan("komposit-jadi", kompositJadi, pF, 7.5, 200);
simpan("komposit-mentah", kompositMentah, pF, 7.5, 150);
simpan("veneer", veneer, pF, 7.5, 240);
simpan("gigi-fokus-utuh", utuh, pF, 7.5, 120);

// ---------- gusi atas: tepi bergelombang mengikuti leher gigi, papila turun di sela gigi, tonjolan akar halus ----------
// titik terdekat pada lengkung untuk setiap titik (Newton pada parabola)
const dekat = (x, z) => {
  let t = x;
  for (let i = 0; i < 6; i++) {
    const fx = t - x, fz = -K * t * t - z, dfz = -2 * K * t;
    const g = fx + fz * dfz, gp = 1 + dfz * dfz + fz * (-2 * K);
    t -= g / gp;
  }
  const cz = -K * t * t, nx = 2 * K * t, nl = Math.hypot(nx, 1);
  const n = ((x - t) * nx + (z - cz) * 1) / nl; // + ke arah bibir
  let s = 0; { const tt = Math.abs(t); for (const [bx, ss] of busur) { if (bx >= tt) { s = ss; break; } } }
  return { s: Math.sign(t) * s, n };
};
const KONTAK = []; { let s = 0; for (const nama of URUT) { s += JENIS[nama].w - TUMPANG; KONTAK.push(s); } }
const infoGigi = (sAbs) => {
  let s0 = 0;
  for (const nama of URUT) { const w = JENIS[nama].w - TUMPANG; if (sAbs <= s0 + w) return { nama, u: (sAbs - s0) / w }; s0 += w; }
  return { nama: "premolar", u: 1 };
};
// ketebalan setengah (labial) dibaurkan halus antar gigi supaya permukaan gusi tidak bersambung patah
const rzDi = (sAbs) => {
  let s0 = 0; const daftar = URUT.map((n) => JENIS[n].bl / 2);
  for (let i = 0; i < URUT.length; i++) {
    const w = JENIS[URUT[i]].w - TUMPANG, u = (sAbs - s0) / w;
    if (sAbs <= s0 + w || i === URUT.length - 1) {
      const kiri = i > 0 ? daftar[i - 1] : daftar[0], kanan = i < URUT.length - 1 ? daftar[i + 1] : daftar[i];
      if (u < 0.3) return daftar[i] + (kiri - daftar[i]) * 0.5 * (1 - smooth(u / 0.3));
      if (u > 0.7) return daftar[i] + (kanan - daftar[i]) * 0.5 * smooth((u - 0.7) / 0.3);
      return daftar[i];
    }
    s0 += w;
  }
  return daftar[0];
};
const sdfGusi = (x, y, z) => {
  const { s, n } = dekat(x, z);
  const sa = Math.abs(s), info = infoGigi(sa);
  const ke = Math.min(info.u, 1 - info.u) * 2; // 0 di titik kontak, 1 di tengah gigi
  const papila = Math.pow(1 - Math.min(1, ke), 2.2);
  const tepi = 0.5 - 3.6 * papila; // y tepi gusi (puncak lengkung di tengah gigi, papila turun di sela)
  const tonjol = 0.5 * Math.pow(Math.sin(Math.PI * clamp(info.u, 0, 1)), 2) * smooth((y - 1.5) / 4); // tonjolan akar
  const depan = rzDi(sa) + 0.95 + tonjol;
  const runcing = 0.55 * (1 - smooth((y - tepi) / 2.6)); // tepi gusi menipis membulat, memeluk leher gigi
  let d = (n - (depan - runcing)) * 0.9;
  d = smax(d, -(n + 7.5), 1.0);
  d = smax(d, tepi - y, 0.6);
  d = smax(d, y - 13, 1.5);
  return smax(d, sa - (KONTAK[3] + 3), 2.0);
};
simpan("gusi", sdfGusi, [0, 4, -12], 36, 260);

fs.writeFileSync(path.join(OUT, "layout.json"), JSON.stringify({
  gigi: gigi.map((g) => ({ nama: g.nama, sisi: g.sisi, x: g.x, z: g.z, sudut: g.sudut })),
  fokus: { x: FOKUS.x, z: FOKUS.z, sudut: FOKUS.sudut, h: JENIS.sentral.h },
}, null, 1));
console.log("selesai");
