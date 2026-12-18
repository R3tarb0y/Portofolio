# PANDUAN GO LIVE PORTOFOLIO V4 — WINDOWS, GITHUB & VERCEL

## Yang sekarang bisa diklik oleh pengunjung

Urutan website: **Profil diri → Career Journey → Kapabilitas → Project Universe → Web Applications → Model Playground → Contact**.

Saat orang memilih proyek lewat galaksi, animasi wormhole membawa mereka ke halaman case study. Proyek Laravel yang memiliki preview (`Drone Operations`, `Procurement & Inventory`, `Lubricant Inventory`) akan menampilkan aplikasi interaktif **di dalam halaman detail**, ditambah tombol **TRY LIVE WEB PREVIEW** menuju studio `/live-apps/`.

Studio memiliki enam demo: tiga preview operasional berbasis data sintetis, Product API Explorer, dan dua mini-game. Pengunjung bisa menguji tampilan desktop atau mobile serta membuka preview di tab sendiri. Demo Laravel di sini **merupakan rekonstruksi frontend interaktif, bukan server Laravel asli yang sudah terhosting**. Aplikasi web asli perlu dihosting terpisah dengan PHP dan DB; model AI asli perlu backend AI beserta checkpoint. Bacalah `DEPLOY_APLIKASI_ASLI.md` untuk membedakannya.

## Langkah 1 — Extract dan jalankan

Ekstrak ZIP sampai terdapat folder seperti:

```text
C:\Projects\cosmic-portfolio\public\index.html
C:\Projects\cosmic-portfolio\vercel.json
C:\Projects\cosmic-portfolio\README.md
```

Jalankan PowerShell:

```powershell
cd "C:\Projects\cosmic-portfolio"
py -m http.server 3000 --directory public
```

Buka `http://localhost:3000/`, `http://localhost:3000/live-apps/`, dan `http://localhost:3000/playground/`.

## Langkah 2 — Test manual fitur interaktif

1. Di homepage, scroll ke **Web Applications**. Klik salah satu proyek → ada animasi warp → Studio menampilkan aplikasi yang dipilih.
2. Di Studio, klik **Drone Operations** → tab **Assets** → **+ Add record**, simpan, cari nama, klik `+ 1 stock` atau `Approve` jika status Pending, kemudian klik **Export CSV**.
3. Klik **Procurement** dan **Lubricant** untuk melihat modul sesuai kategori. Gunakan **Reset sample data** jika ingin mengulang contoh.
4. Klik **Product API Explorer**. Coba search, filter, sorting. Jika API publik tidak dapat dihubungi, interface secara eksplisit menyatakan bahwa yang tampil adalah **offline sample data**.
5. Coba kedua mini-game. Pilih mode viewport **MOBILE**, cek apakah UI tetap bisa digunakan.
6. Buka satu halaman project `http://localhost:3000/projects/drone-operations/`: iframe proyek bisa diklik langsung dari case study.
7. Buka proyek AI seperti `visionseg-lab` lalu klik **TRY MODEL PLAYGROUND** (bukan live web).
8. Periksa responsivitas di Chrome desktop dan ponsel serta opsi aksesibilitas reduced motion.

## Langkah 3 — Isi data pekerjaan dan proyek

- Profil: `public/index.html` (section `id="profile"`).
- Karier: `career_data.json`, kemudian `py update_career.py`.
- Nama/teknologi proyek: `public/assets/projects.js`.
- Konten 6 website interaktif: `public/assets/demo-dashboard.js`, `public/assets/demo-products.js`, `public/assets/demo-tic.js`, `public/assets/demo-rps.js`.
- Metadata/tautan **aplikasi asli**: `public/assets/live-apps.js`. Isi `liveUrl` hanya setelah URL HTTPS asli berhasil diuji; default seluruhnya `null`.
- Jangan mempublikasikan kredensial, `DB_PASSWORD`, image internal, data pegawai, atau data komersial perusahaan.

## Langkah 4 — Jalankan automated tests

```powershell
py -m unittest discover -s tests -v
```

Jika tes lulus, lanjut ke pengecekan manual. Pengujian ini memeriksa struktur, bukan menggantikan browser end-to-end.

## Langkah 5 — Push source code ke GitHub

1. Buka https://github.com/new dan buat repository kosong bernama `cosmic-portfolio` pada akun `R3tarb0y`. Jangan mencentang README awal.
2. Di folder hasil extract:

```powershell
cd "C:\Projects\cosmic-portfolio"
git init
git add .
git commit -m "feat: cosmic portfolio v4 live web apps"
git branch -M main
git remote add origin https://github.com/R3tarb0y/cosmic-portfolio.git
git push -u origin main
```

Jika Git menolak karena `origin` sudah ada, cek `git remote -v`; gunakan `git remote set-url origin ...` hanya jika perlu. Jangan melakukan force push.

## Langkah 6 — Deploy ke Vercel

1. Buka https://vercel.com/new dan pilih repository `R3tarb0y/cosmic-portfolio`.
2. Framework Preset: **Other**.
3. Root Directory: **`./`**.
4. Build Command: **kosong/disabled** (tidak ada proses build Node).
5. Output Directory: **`public`**.
6. Klik Deploy. Setelah selesai, Vercel memberikan **URL HTTPS sebenarnya**. Akses URL tersebut secara langsung; ZIP ini tidak melakukan deployment otomatis.
7. Uji URL produksi berikut dengan mengganti BASE_URL ke domain sebenarnya:

```text
BASE_URL/
BASE_URL/live-apps/
BASE_URL/apps/drone-operations/
BASE_URL/apps/procurement-platform/
BASE_URL/apps/lubricant-inventory/
BASE_URL/apps/product-api-explorer/
BASE_URL/apps/tic-tac-toe/
BASE_URL/apps/rock-paper-scissors/
BASE_URL/projects/drone-operations/
BASE_URL/playground/
```

Apabila frame preview tidak muncul di produksi, periksa apakah deployment membaca `vercel.json` yang disertakan. Header yang disetel adalah `X-Frame-Options: SAMEORIGIN` dan `Content-Security-Policy: frame-ancestors 'self'`, karena iframe hanya berisi demo yang dihosting pada origin yang sama.

## Langkah 7 — Pasang domain dan sitemap setelah mendapat URL

```powershell
py configure_domain.py https://URL-ASLI.vercel.app
git add .
git commit -m "chore: add production sitemap"
git push
```

Sitemap akan berisi homepage, 8 proyek, 6 demo, Live Apps Studio, dan Model Playground. Ganti placeholder dengan URL Vercel sebenarnya.

## Langkah 8 — Menayangkan Laravel asli (opsional, terpisah dari Vercel)

Untuk repository `Drone-Operation`, `OC-Jaya`, dan `pertamina-lube-app`:

1. Review keamanan, role akses, data dan lisensi/aset; pastikan kamu diperbolehkan mempublikasikannya.
2. Deploy **masing-masing** ke hosting PHP/Laravel dengan database demo (misalnya Railway/Render Docker). Jangan memakai DB perusahaan.
3. Siapkan APP_KEY, `APP_ENV=production`, `APP_DEBUG=false`, HTTPS, migrations dan sample seed; uji aplikasi sebelum dipublikasikan.
4. Setelah mendapat URL HTTPS yang **terverifikasi hidup**, isi `liveUrl` pada objek terkait di `public/assets/live-apps.js`.
5. Push perubahan. Tombol **REAL DEPLOYMENT** / **OPEN ORIGINAL DEPLOYMENT** otomatis tersedia.

**Mengapa Laravel tidak langsung di iframe Vercel?** Portofolio statis tidak menjalankan runtime PHP, dan aplikasi asli mungkin melarang embedding karena autentikasi, cookie atau CSP. Oleh karena itu aplikasi asli diarahkan di tab baru; preview kita selalu bisa dicoba di dalam website.

## Langkah 9 — Model AI asli (opsional)

Tetap menggunakan `/playground/` dan `backend/` yang berbeda dari Live Apps Studio. Anda membutuhkan model checkpoint, preprocessing, label dan server inference terpisah. Sambungkan hanya setelah backend aman dan memiliki URL HTTPS valid. Jangan mengklaim mask brightness/skenario probabilitas sebagai hasil model training sesungguhnya.

## Langkah 10 — Update setelah go live

```powershell
git add .
git commit -m "Improve portfolio and live app previews"
git push
```

Dengan integrasi GitHub-Vercel aktif, versi baru akan dideploy otomatis. Website V4 **belum diunggah atau dipublikasikan oleh ZIP ini**.
