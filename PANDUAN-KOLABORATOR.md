# Panduan Kolaborator: Undang Tim & Cara Pakai

Untuk **Dir** (pemilik repo). Berlaku untuk dua repo: **`upg-video`** (UPG Dental Care: umum, Antang, Hertasning + GrowWith) dan **`ruma-video`** (Ruma Dental + @dalamgigi). Panduan untuk staf: `MULAI-DI-SINI.md`.

---

## A. Mengundang staf (sekali per orang)

**Yang perlu disiapkan staf:** akun **GitHub** (gratis) dan akun **Claude** sendiri yang bisa memakai Claude Code.

1. Minta **username GitHub** staf (bukan email).
2. Buka `github.com/andiwildan12-lgtm/upg-video` → **Settings** → **Collaborators** (menu kiri) → **Add people** → ketik username → **Add**.
3. Ulangi untuk **`ruma-video`** bila staf juga menangani Ruma. Satu brand saja? Undang ke repo brand itu saja.
4. Staf membuka email undangan dari GitHub → **Accept invitation**.
5. Staf menghubungkan GitHub di akun Claude-nya: buka **claude.ai/code** → sambungkan GitHub → izinkan akses ke repo yang diundang.

> Hak "Write" (bawaan collaborator) dibutuhkan agar staf bisa menyimpan hasil kerja ke `main` dan usulan ke cabangnya sendiri. Sejak 13 Des 2026 (keputusan Dir) file proyek staf langsung masuk `main`; aturan di repo mencegah Claude staf mengubah skill, aturan, dan data resmi.
> **Disarankan (sekali, oleh Dir):** di tiap repo, **Settings → Branches → Add branch ruleset** untuk `main`: centang *Restrict deletions* dan *Block force pushes* saja. **Jangan** centang *Require a pull request before merging*: sejak 13 Des 2026 hasil kerja staf langsung masuk `main` (keputusan Dir). Dengan ini `main` tetap terlindungi dari penghapusan dan penimpaan paksa.

## B. Cara staf memakai (alur harian)

1. Buka **Claude Code** → pilih repo (`upg-video` atau `ruma-video`).
2. Pesan pertama sebut nama: *"Saya Rina, staf marketing."* Claude menyapa dengan nama, tidak memanggil "Dir".
3. Kirim permintaan biasa, mis.: *"Ini link Drive footage drg. Ainun, UPG Hertasning, pasien sudah izin. Bisa jadi konten apa?"* Tidak perlu menyebut nama skill.
4. Claude menawarkan paket aset: **TikTok, IG Reels, carousel IG, before-after** (bila ada izin tertulis). Staf pilih, dikerjakan satu per satu.
5. Per aset: rancangan + **papan gambar** → staf balas **acc / gas / ok / setuju** → video dirender & dicek 2× → dikirim di chat → **thumbnail**.
6. **Staf mengunggah manual** ke IG/TikTok. Claude tidak pernah mengunggah.
7. Setelah 7 hari, staf kirim angkanya (IG: simpan, bagikan, jangkauan · TikTok: rata-rata tonton, % sampai habis, komentar) untuk dicatat.

**Batas staf (diperbarui 14 Des 2026):** tidak bisa mengubah harga, promo, WA, alamat, klaim klinis, warna/font/logo, aturan privasi pasien, menghapus pilar, alur kerja, aturan ACC, atau memasang/menghapus skill; itu tetap **usulan**. Sound effect, efek, style editing, style video, pilar baru, gaya konten, gaya hook, carousel, template, dan **gaya baku** boleh langsung ditambah/diubah staf (bahan gratis/bebas hak cipta, warna-huruf-logo tetap, wajah pasien hanya dengan persetujuan pasien); setiap perubahan gaya dicatat di catatan pembelajaran dan pesan commit, jadi Dir bisa meninjau atau mengembalikannya. Nama dokter baru boleh dipakai langsung.

## C. Usulan dari staf → keputusan Dir

1. Staf: *"Masukkan pembelajaran ini ke skill …"* → Claude menyimpannya di cabang **`usulan/<nama>-<topik>`** berlabel *"Usulan dari <nama>, belum disetujui Dir"*, lalu meminta staf klik **Create PR**.
2. Dir (di sesi Dir): ketik **"tinjau usulan terbaru"** atau **"tinjau usulan dari Rina"**. Claude menjelaskan isinya dengan bahasa sederhana: apa yang berubah, di skill mana, risikonya, bentrok atau tidak.
3. Dir menjawab **setuju** → Claude menggabungkan ke aturan resmi (`main`) dengan keterangan *"Keputusan Dir <tanggal>, diusulkan <nama>"*. Atau **tolak / minta ubah** + alasannya → diteruskan ke staf.

## D. Memantau kerja tim

- Di sesi Dir, tanyakan: *"Konten apa saja yang dibuat staf minggu ini?"* atau *"Tunjukkan konten buatan Rina."* Setiap catatan ACC berisi nama pemberi ACC (`acc_by`).
- Di GitHub: tab **Pull requests** (usulan) dan **Branches** (cabang kerja staf).
- Laporan akhir setiap konten selalu menyebut siapa yang ACC.

## E. Mencabut akses
Repo → **Settings → Collaborators** → pilih nama → **Remove**.

## F. Catatan teknis
- Skill bersama (108 skill, daftar `.claude/skill-bersama.txt`) identik di kedua repo, dipakai otomatis lewat `peta-skill.md`. Total skill: upg-video 125, ruma-video 111 (per 2 Des 2026). Skill identitas: UPG di `upg-video`, Ruma di `ruma-video`.
- Video final **tidak disimpan di repo** (diarsipkan di Google Drive); isi repo `upg-video` kini ±230 MB. Riwayat lama masih menyimpan video lama, jadi unduhan pertama bisa sedikit lebih lama.
- Footage mentah tetap di Google Drive; yang masuk repo hanya file kerja dan video final yang sudah disamarkan.
