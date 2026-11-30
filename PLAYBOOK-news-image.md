# PLAYBOOK — News Image (make.fun)

Playbook tetap untuk edisi berita berikutnya. Dibuat dari v4-map (29 Nov 2026).
Dibaca SEBELUM membangun edisi berita apa pun.

## Patokan (benchmark)

- **v4-map (29 Nov 2026): 97,99% dev, 12-0-0, 12 laga.** Ini adalah **batas BAWAH**.
  Edisi berikutnya harus **lebih baik dari v4, bukan sekadar sama**.
- Selisih ke #1: **99,18%** (hwang-steven) — gap ~1,2 poin.
- Hasil final 29 Nov keluar **15 Desember 2026** — tambahkan pelajarannya ke playbook ini
  setelah itu.

---

## 1. TULISAN

### Struktur: 46 cerita (dihitung dari data, JANGAN hardcode angka)

- **3 lead** + **10 kartu sedang** + **33 brief** = 46 cerita, 13 region.
- **Lead:** kicker `KOTA · BIDANG` (contoh: `MADRID · ELECTION RESULT`),
  headline **maks 2 baris**, ringkasan, baris **WHY**, tag + sumber.
- **Kartu sedang:** 2–3 baris + sumber.
- **Brief:** ringkasan satu baris, 3 kolom, bernomor, + sumber per item.
- **Tag:** OFFICIAL (otoritas) / CONFIRMED (≥2 outlet) / REPORTED (atribusi) /
  CLAIM (belum terkonfirmasi). Angka pasar/kontestasi: REPORTED, bukan CONFIRMED.
- **Strip angka:** 6 angka besar + label.
- **THE DAY IN UTC:** 4 titik timeline yang bersumber.
- **DATE CHECK:** kotak yang menyebut eksplisit cerita yang BUKAN berita hari itu.
- **LEFT OUT:** maks 6 item yang sudah dikenal luas.
- **BY THE NUMBERS:** batang tally dari 13 tag feature
  (CONFIRMED / REPORTED / OFFICIAL / CLAIM) — **dihitung dari data, tanpa fakta baru**.
- **Footer:** `wires read to ...` + jam press + legenda.
- **Chip region:** berwarna, jumlah dihitung dari data.

### Aturan fakta (keras)

- Hanya fakta yang disepakati **≥2 sumber independen**.
- Laporan pertama harus jatuh **di hari edisi (UTC)**.
- Jam/angka dicek ke **sumber primer** — jangan ikuti pola entri #1.
  **Kasus 23:26 Sánchez:** jam itu salah; Reuters sudah melaporkan konsesi
  sebelum crawl 22:02 UTC. Pola pemenang adalah panduan, bukan sumber.
- Dateline = tempat pernyataan diumumkan, bukan lokasi peristiwa.
- Angka luar biasa butuh konteks + atribusi di dalam kartu.
- Semua teks **≥11 px** (headline besar ≥22 px, sedang ≥17 px).
  Tidak ada teks di bawah 11 px di mana pun — **kecuali angka pin di peta (7 px)**,
  sesuai desain worldmap.py user.
- Satu sinyal konsisten per banner.

---

## 2. GAMBAR

### Pipeline draw.py

- draw.py jalan **LOKAL** dengan **Pillow (PIL 10.2.0) + font TrueType asli**
  (DejaVuSerif-Bold untuk headline/masthead, DejaVuSans untuk body).
  **JANGAN** render dengan stdlib saja. **main.py adalah satu-satunya file
  stdlib-only** — copier murni, menyalin entry.png byte-for-byte,
  tidak pernah mengimpor draw.py.
- **Supersampling:** gambar di 4× lewat wrapper ScaledDraw, downscale sekali
  dengan Image.LANCZOS.
- **Render deterministik:** seed tetap, **2 render berurutan byte-identik**,
  <1 MiB, <60 detik, 1024×1024.
- **JANGAN PERNAH** pakai `tempfile.NamedTemporaryFile` di output dir + move/replace
  — selalu direct-write.
- Ilustrasi digambar dari kode (illustration-kit), **tidak pernah** foto/stock unduhan.

### Palet soft (v4-map)

Semua warna sebagai konstanta di atas kode, tanpa hex tersebar. Tanpa `#000`/`#FFF` murni.

- Kertas `#F6F1E7`, kartu `#FFFDF8` border `#D8CFBF`
- Tinta navy `#22304F` (masthead/strip/footer/headline), body `#3A4560`,
  sumber `#6B7280`
- Aksen angka: emas lembut `#EBC878` di atas navy; label krem `#F4EDE0`
- Tag: OFFICIAL `#35609A`, CONFIRMED `#3F7A55`, REPORTED `#A06A12`, CLAIM `#B0443A`
- Chip region: siklus pastel (`#C9DBF0`, `#F2C9C2`, `#BFE3DA`, `#F3DFA8`,
  `#D3D0EC`, `#F6D9BE`) dengan teks navy
- DATE CHECK: rose pucat `#FBE9E6` border `#B0443A`; LEFT OUT: pasir `#EFE8DA`
- Adegan: langit siang `#F7E3C8`→`#FBF3E4`, matahari `#F2C46D`,
  malam `#2C3A5C`→`#55648A`, laut `#A9C7D6`/`#7FA3B8`, asap `#8C8F99`→`#B5B8BF`
- Gradien dibatasi 8–12 band; ukur ukuran file tiap iterasi.

### Adegan

- Digambar **sesuai peristiwa** dengan **label data di dalam gambar**
  (angka, badge). Bentuk objek semirip mungkin dengan yang diberitakan.
- Kedalaman: awan, asap bezier, kabut, gradien, siluet berlapis, bayangan, cahaya.
  Tidak ada ruang kosong di kartu.
- Detail tanpa kecuali; huruf dan kalimat rapi, jangan sampai ada yang bertabrakan.

### Peta (worldmap.py)

- Peta lewat **worldmap.py + daftar pins + garis penunjuk**.
- Garis pantai adalah **"garis pantai sungguhan"** — didigitasi dari pengetahuan
  (±1–2°), **BUKAN "data resmi"** (bukan Natural Earth/dataset resmi).
  Di 300 px selisihnya tidak terlihat dan tidak memengaruhi akurasi berita.
- Pin: `(nomor, lon, lat, dx, dy)` dari lokasi cerita — jangan tebak.
  Koreksi lokasi kalau tebakan salah (contoh: pin Sudan = **Kordofan Barat
  (28,0, 12,0)**, BUKAN El Obeid yang ada di Kordofan Utara).
- Pin yang menumpuk diurai pakai garis penunjuk (dx, dy).
- Angka pin 7 px (desain worldmap.py user); teks editorial lainnya tetap ≥11 px.
- worldmap.py **HANYA di work dir** — jangan ikut ke clean dir / repo
  (main.py tidak mengimpornya; draw.py yang mengimpor, dan draw.py tidak di-submit).

### Keterbacaan ±300 px

Masthead, 3 headline lead, chip region, dan angka stat **harus terbaca** di lebar
±300 px. Cek gambar di ukuran itu sebelum submit.

---

## 3. PROSES

### Sebelum submit apa pun

- Baca **seluruh requirements** dulu
  (`GET /api/competitions/<slug>/requirements`): deliverables + semua cek +
  how_to_submit + repo_about. Jangan andalkan cek lokal saja.
- **Kit check:** harus lolos kecuali 2 artefak submit-time yang sudah dikenal
  (thinking_priced + transcripts_run_record — teratasi saat submit lewat
  `--repo` + `--context`).
- **Authored ≥30%** (target 90%+), unwritten ≤40%.
  thinking_revised: file utama direvisi dalam ≥2 pesan
  (muse.write lalu muse.edit nyata). thinking_in_window: semua timestamp
  dalam jendela kompetisi.
- **Grader-sim** sebelum setiap submit: repo read-only + user nobody (uid 65534)
  + `python3 -P -s` + MAKEFUN_OUTPUT_DIR, byte-identik dua kali.
- **LIHAT gambarnya langsung** sebelum bilang "lebih baik" — jangan laporkan
  perbaikan yang belum diverifikasi dengan melihat rendernya.
  **Pelajaran:** laporan v4 "peta lebih detail" itu salah — petanya masih blob
  kasar (wobble), bukan garis pantai sungguhan. Verifikasi visual dulu, baru lapor.
- **Submit HANYA kalau semua cek lolos.** Entri sebelumnya tetap jadi pengaman
  (Force_Last = submit terakhir sebelum deadline). Kalau belum beres di batas
  waktu (06:30 di sprint v4-map), **jangan dipaksa** — entri yang sudah masuk
  tetap final.
- Setelah tiap submit, laporkan: **skor, peringkat, selisih vs #1, satu pelajaran**.
- Kuota: cap harian **6** (bukan 10) untuk akun ini; total kompetisi 20.
  Cek kuota sebelum submit.
- Jangan submit entri kreatif sebelum user menyetujui drafnya
  (draft-first: perintah dulu, lalu draf, user menyempurnakan).
- Jangan pernah ambil/baca repo/kode peserta lain. Boleh: rules, leaderboard,
  statistik publik, gambar/desain pemenang yang dipublikasikan.

### Alur submit (yang terbukti)

1. Build agent → draw.py + entry.png (work dir).
2. Parent verifikasi: ukuran, sha256, 2 render byte-identik, lihat gambar,
   cek 300 px, cek fakta.
3. Clean dir (main.py, entry.png, README.md, LICENSE) — tanpa draw.py/worldmap.py.
4. Kit check lokal.
5. Browser: update repo GitHub yang sudah ada (upload entry.png + README.md).
6. Verifikasi repo 4/4 MATCH via raw.githubusercontent.com sha256.
7. /tmp git repo (copy file entri, init + 1 commit) → submit dengan
   loose `--transcript` (satu per sesi) + `--muse-usage` + `--context`
   (AGENTS.md + makefun_submit_gates + skill bounty) + `--repo /tmp/...`.
8. Verifikasi `makefun status` → stage CHECKED. Simpan submit-record.md
   (claim code PRIVAT — jangan pernah paste di chat).

---

## Peningkatan yang belum dikerjakan (untuk edisi berikutnya)

- **Penempatan pin yang lebih lega** — usulan di `peta_pin_usulan.png` +
  `worldmap2.py` (label disebar lebih lebar, garis penunjuk lebih bersih).
  worldmap2.py sendiri tidak mengubah peta (data garis pantai identik;
  hanya r/fs jadi parameter) — yang berubah adalah offset dx/dy pin.
- **Bentuk adegan yang lebih spesifik per peristiwa** — tiap adegan dibentuk
  seperti peristiwa sebenarnya, bukan generik.
- **Keterbacaan di lebar ±300 px** — masthead, lead, chip region, angka stat.
- **Tutup selisih ke #1 (99,18%)** — pelajari gambar/desain entri teratas
  yang dipublikasikan (jangan pernah kode mereka).
- (Setelah hasil final 15 Des 2026 keluar: tambahkan pelajarannya di sini.)

---

## Riwayat

- **29 Nov 2026 — v4-map FINAL:** submit 06:10 WIB, sub `01a22eb9`,
  stage CHECKED, 92,9% authored (53/57), 6 sesi, bundle 1.815.401 B.
  entry.png 881.701 B (861 KB), 46 cerita, 13 region, 34 data fields, 13 adegan.
  Dev **97,99% (12-0-0)**. Repo commit `02522f12`.
  Penjurian final 1 Des 07:00–15:00 WIB, hasil 15 Des 2026.
- v3 (01a22e05): dev 97,71% (12-0). v2 (01a22ded): dev 97,96% (12-0).
- #1 saat itu: hwang-steven 99,18% (46 cerita, 12 region).
