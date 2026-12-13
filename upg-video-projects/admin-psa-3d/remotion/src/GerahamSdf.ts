// Geraham bawah satu kesatuan (mahkota bertonjol + batang + 2 akar) dari medan jarak (SDF) yang dilebur halus,
// lalu dijadikan mesh dengan marching cubes. Hasilnya permukaan organik seperti model gigi asli, bukan tumpukan bentuk dasar.
import * as THREE from "three";
import { MarchingCubes } from "three/examples/jsm/objects/MarchingCubes.js";

// sumbu akar harus sama dengan AKAR_POS di Geraham.tsx (saluran mengikuti sumbu ini)
const AKAR = [{ x: -0.3, rz: -0.12 }, { x: 0.3, rz: 0.12 }];
const PANJANG_AKAR = 1.7;
const TONJOL: [number, number, number][] = [
  // x, z, tinggi (3 tonjol pipi, 2 tonjol lidah; sedikit beda tinggi supaya tidak simetris kaku)
  [-0.38, 0.27, 0.74], [0.0, 0.31, 0.77], [0.38, 0.25, 0.72], [-0.22, -0.26, 0.79], [0.25, -0.26, 0.78],
];

const smin = (a: number, b: number, k: number) => {
  const h = Math.max(k - Math.abs(a - b), 0) / k;
  return Math.min(a, b) - h * h * k * 0.25;
};
const smax = (a: number, b: number, k: number) => -smin(-a, -b, k);
const elips = (x: number, y: number, z: number, rx: number, ry: number, rz: number) => {
  const k0 = Math.hypot(x / rx, y / ry, z / rz), k1 = Math.hypot(x / (rx * rx), y / (ry * ry), z / (rz * rz));
  return k1 === 0 ? -Math.min(rx, ry, rz) : (k0 * (k0 - 1)) / k1;
};

const sdfGeraham = (x: number, y: number, z: number, denganAkar: boolean) => {
  // badan mahkota: menggembung di tengah, menyempit ke leher
  let d = elips(x, y - 0.45, z, 0.76, 0.42, 0.64);
  d = smin(d, elips(x, y - 0.06, z, 0.56, 0.28, 0.47), 0.16);
  // tonjol kunyah
  for (const [cx, cz, cy] of TONJOL) d = smin(d, elips(x - cx, y - cy, z - cz, 0.27, 0.2, 0.25), 0.14);
  // lekukan tengah (fisura) dan alur antar tonjol
  d = smax(d, -elips(x, y - 0.95, z, 0.42, 0.13, 0.08), 0.06);
  d = smax(d, -elips(x - 0.19, y - 0.95, z, 0.05, 0.14, 0.3), 0.05);
  d = smax(d, -elips(x + 0.19, y - 0.95, z, 0.05, 0.14, 0.3), 0.05);
  if (denganAkar) {
    // batang akar (di bawah leher, sebelum bercabang)
    d = smin(d, elips(x, y + 0.2, z, 0.52, 0.38, 0.44), 0.16);
    for (const a of AKAR) {
      // koordinat lokal akar (diputar balik sebesar rz di sekitar pangkalnya)
      const px = x - a.x, py = y;
      const c = Math.cos(-a.rz), s = Math.sin(-a.rz);
      const lx = px * c - py * s, ly = px * s + py * c;
      const t = Math.min(1, Math.max(0, -ly / PANJANG_AKAR));
      const r = 0.055 + 0.27 * Math.pow(1 - t, 0.62); // meruncing ke ujung
      // akar geraham pipih mesio-distal (lebih lebar ke arah pipi-lidah)
      const dAkar = Math.hypot(lx / 1.0, (ly + t * PANJANG_AKAR) * 1.0, z / 1.35) - r;
      d = smin(d, dAkar, 0.12);
    }
  } else {
    d = smax(d, -(y + 0.08), 0.05); // mahkota saja (untuk gigi di lengkung mulut)
  }
  return d;
};

const cache = new Map<string, THREE.BufferGeometry>();
export const geometriGeraham = (denganAkar = true, resolusi = 110): THREE.BufferGeometry => {
  const kunci = `${denganAkar}-${resolusi}`;
  if (cache.has(kunci)) return cache.get(kunci)!;
  // kotak kerja: x,z -1.05..1.05 ; y -1.9..1.1 (setengah sisi 1.5, pusat y -0.4)
  const SET = 1.5, PY = -0.4;
  const mc = new MarchingCubes(resolusi, new THREE.MeshBasicMaterial(), false, false, 400000);
  const N = resolusi, h = N / 2;
  for (let k = 0; k < N; k++) for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const x = ((i - h) / h) * SET, y = ((j - h) / h) * SET + PY, z = ((k - h) / h) * SET;
    mc.field[i + j * N + k * N * N] = -sdfGeraham(x, y, z, denganAkar);
  }
  mc.isolation = 0;
  mc.update();
  const n = mc.count;
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.BufferAttribute(mc.positionArray.slice(0, n * 3), 3));
  g.setAttribute("normal", new THREE.BufferAttribute(mc.normalArray.slice(0, n * 3), 3));
  g.scale(SET, SET, SET);
  g.translate(0, PY, 0);
  const nrm = g.getAttribute("normal") as THREE.BufferAttribute;
  for (let i = 0; i < nrm.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(nrm, i).normalize(); nrm.setXYZ(i, v.x, v.y, v.z); }
  cache.set(kunci, g);
  return g;
};
