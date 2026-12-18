# COSMIC PORTFOLIO V5 — WEB + ORIGINAL LARAVEL + TRAINED AI MODEL

**Konsep:** satu portal visual di Vercel; aplikasi Laravel asli dengan database demo di Railway/VPS; model AI di server FastAPI CPU/GPU; gateway di Railway menyembunyikan token GPU dari browser. **Template ini belum otomatis menerbitkan server apa pun.** Pembuatan akun, domain, secret, database, dan model server dilakukan oleh pemilik akun.

## Bagian A — Website Portofolio (langsung bisa online di Vercel)

1. Ekstrak ZIP. Pastikan folder utama `cosmic-portfolio/` berisi `public/`, `vercel.json`, `backend/`, `gateway/`.
2. Jalankan lokal di PowerShell:

```powershell
cd C:\Projects\cosmic-portfolio
py -m http.server 3000 --directory public
```

3. Cek URL `http://localhost:3000`, `/live-apps/`, `/apps/drone-operations/`, `/playground/`.
4. Buat repository baru `cosmic-portfolio` di GitHub (belum ada otomatis), lalu:

```powershell
git init
git add .
git commit -m "feat: cosmic v5 hosted apps and model-serving infrastructure"
git branch -M main
git remote add origin https://github.com/R3tarb0y/cosmic-portfolio.git
git push -u origin main
```

Jika repository sudah punya remote, lihat `git remote -v` lalu gunakan `git push` biasa. Jangan push `.env` atau artefak pelatihan internal.

5. Import repository lewat https://vercel.com/new, **Framework Other**, Root `./`, **Build Command kosong**, **Output Directory `public`**. `vercel.json` sudah menyediakan setelan ini.
6. Setelah memperoleh URL Vercel ASLI, set sitemap:

```powershell
py configure_domain.py https://URL-BENAR-DARI-VERCEL.vercel.app
git add .
git commit -m "chore: set live site domain"
git push
```

**Website akan hidup tanpa perlu GPU.** Semua enam preview browser V4/V5 bisa diklik secara publik setelah website tersebut berhasil deploy; halaman proyek/karier/wormhole juga tersedia.

## Bagian B — Hosting aplikasi web ASLI, bukan preview (satu kali untuk masing-masing)

Repositori asal:
- `https://github.com/R3tarb0y/Drone-Operation`
- `https://github.com/R3tarb0y/OC-Jaya`
- `https://github.com/R3tarb0y/pertamina-lube-app`

**Penting:** mereka berbasis Laravel/PHP, jadi **jangan** hanya mengunggah source Laravel ke Vercel static. Dockerfile di `deploy/laravel/` adalah template runtime PHP/Apache yang perlu diuji terhadap masing-masing proyek. Penyesuaian kode, versi PHP/Node, migrasi SQL, seeders, paket frontend, dan izin file mungkin diperlukan.

1. Di Windows, klon proyek asli dan tempelkan template:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\prepare_laravel_apps.ps1
```

Hasil: `hosted-apps/Drone-Operation`, `hosted-apps/OC-Jaya`, `hosted-apps/pertamina-lube-app` masing-masing mendapatkan template `Dockerfile`, `.dockerignore`, `railway.toml` tanpa menimpa file yang sudah ada.

2. **Audit repo satu per satu**: cek `.env`, credentials, debug log, route tanpa `auth` untuk update data, migrasi, seeders, database dan file publik. Gunakan dataset baru sintetis. Jangan sambungkan database perusahaan. Pastikan password demo dan role admin dibatasi; login umum jangan mengizinkan penghapusan data yang berdampak ke pengguna lain.
3. Tambahkan route liveness sederhana di `routes/web.php` agar Railway mendapatkan 2xx:

```php
Route::get('/healthz', function () {
    return response()->json(['ok' => true]);
});
```

Ubah `deploy/laravel/railway.toml` healthcheck path menjadi `/healthz` **jika route di atas sudah ditambahkan**.
4. Buat repository atau branch deployment terpisah agar proyek kuliah aslinya terjaga. Dari folder hasil klon, commit template setelah berhasil dites. Hubungkan repository tersebut sebagai aplikasi **Railway** (`https://railway.com/`).
5. Railway: pilih repo; builder menggunakan Dockerfile. Set **PORT=8080**, dan generate domain HTTPS untuk aplikasi. Pastikan service process bind ke 8080 (Dockerfile sudah menyiapkannya).
6. Tambahkan **database MySQL** jika migrasi asal menggunakan MySQL (bukan otomatis mengganti PostgreSQL). Railway menyediakan service MySQL dan PostgreSQL. Set environment dari service database (contoh untuk MySQL):

```text
APP_ENV=production
APP_DEBUG=false
APP_URL=https://URL-ASLI-APLIKASI
APP_KEY=base64:HASIL_GENERATE_KEY
PORT=8080
DB_CONNECTION=mysql
DB_HOST=${{MySQL.MYSQLHOST}}
DB_PORT=${{MySQL.MYSQLPORT}}
DB_DATABASE=${{MySQL.MYSQLDATABASE}}
DB_USERNAME=${{MySQL.MYSQLUSER}}
DB_PASSWORD=${{MySQL.MYSQLPASSWORD}}
```

Nama service Railway bisa berbeda. **Pakai fitur reference variable di dashboard Railway**; jangan menganggap placeholder di atas akan bekerja tanpa konfigurasi.

Generate key aplikasi dengan Python di komputer lokal: 

```powershell
py -c "import base64,secrets; print('base64:'+base64.b64encode(secrets.token_bytes(32)).decode())"
```

7. Lakukan migrasi pada database demo baru **setelah** audit migrations, secara eksplisit (contoh menggunakan Railway CLI di project Laravel): `railway run php artisan migrate --force` hanya jika CLI benar-benar tersambung ke database target. Lebih aman membuka SSH/shell service yang berjalan di Railway untuk verifikasi koneksi. Jika ada data starter, gunakan seeder yang aman; jangan seed data nyata.
8. Tes URL aplikasi sendiri: halaman login, tambah item demo, daftar transaksi, filter, logout. Cek keamanan route, CSRF, akses admin. Jangan publikasi tautan sebelum lulus.
9. Setelah masing-masing punya URL HTTPS nyata, isi `public/assets/deployment-config.js`:

```js
export const appDeployments = Object.freeze({
  'drone-operations': 'https://URL-DRONE-YANG-SUDAH-DITEST',
  'procurement-platform': 'https://URL-OC-JAYA-YANG-SUDAH-DITEST',
  'lubricant-inventory': 'https://URL-LUBE-YANG-SUDAH-DITEST',
  'product-api-explorer': null,
  'tic-tac-toe': null,
  'rock-paper-scissors': null,
});
export const modelGatewayUrl = null;
```

Sekarang **LAUNCH ORIGINAL WEBSITE** akan muncul di Live Apps Studio dan halaman proyek. Link real dibuka di tab baru: ini sengaja dilakukan karena banyak aplikasi Laravel memasang header anti-iframe.

## Bagian C — Hosting model AI yang benar-benar melakukan inference

Backend `backend/app.py` memiliki tiga adapter nyata, jika artefaknya sesuai:

| Route private | Artefak wajib | Catatan |
| --- | --- | --- |
| `/api/segment` | YOLO `.pt` fine-tuned (`YOLO_WEIGHTS`) | Kembalikan PNG overlay deteksi nyata; U-Net **belum** dibuat adapter. |
| `/api/classify` | Model Keras `.keras` + `FOOD_LABELS` | Harus cocok dengan urutan label dan preprocessing training. |
| `/api/search` | `SEARCH_VECTORIZER`, `SEARCH_MATRIX`, `SEARCH_DOCUMENTS` | TF-IDF nyata. **IndoBERT** membutuhkan adapter/model tambahan. |

**Temuan yang membantu:** repository publik `DeepLearning` memiliki `runs/segmentation_90_images_yolo_best/weights/best.pt` (checkpoint hasil training). Itu bisa dijadikan pilot model asli. Jangan gunakan `yolo11n-seg.pt` bawaan pretrain sebagai klaim trained khusus proyekmu.

1. Sebelum cloud, uji worker secara lokal:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-core.txt
pip install -r requirements-yolo.txt
$env:MODEL_API_KEY="SECRET-YANG-DIBUAT-SECARA-ACAK"
$env:YOLO_WEIGHTS="C:\Models\VisionSeg\best.pt"
uvicorn app:app --host 127.0.0.1 --port 8000
```

Untuk menyalin model **publik milikmu** dari GitHub saat uji lokal (cek kembali lisensi/model sebelum digunakan):

```powershell
New-Item -ItemType Directory -Force C:\Models\VisionSeg | Out-Null
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/R3tarb0y/DeepLearning/main/runs/segmentation_90_images_yolo_best/weights/best.pt" -OutFile "C:\Models\VisionSeg\best.pt"
```

Smoke check: `curl.exe http://127.0.0.1:8000/ping` → 200. `GET /health` dan `POST /api/segment` harus memakai header `X-Portfolio-Model-Key` sama dengan `MODEL_API_KEY` yang ada di server. **Jangan masukkan secret ini ke website.**

2. Pilih salah satu deployment worker:
   - **CPU Railway/VPS**: gunakan `backend/Dockerfile`, build-arg `MODEL_FLAVOR=search`, `food`, atau `yolo`, dengan file model di volume/path yang ditetapkan. Tidak perlu GPU untuk TF-IDF sederhana.
   - **GPU Runpod Load Balancing**: gunakan `backend/Dockerfile.gpu`; saat membangun lokal Docker, `docker build -f backend/Dockerfile.gpu --build-arg BUNDLE_PUBLIC_YOLO=1 -t DOCKER_USER/cosmic-yolo:v1 backend`. Ini opsionalnya mengambil checkpoint YOLO publik yang terverifikasi ada di GitHub. Lalu `docker push DOCKER_USER/cosmic-yolo:v1`. Pilih Runpod Serverless **Load Balancing**, pasang image, GPU kompatibel, `/ping` sebagai liveness dan port 8000; API akan diakses melalui domain HTTPS dari Runpod. **Anda wajib meninjau file pickle `.pt` yang akan dimuat dan hanya gunakan sumber terpercaya**.

Catatan: image CUDA dasar, library dan versi model mungkin perlu penyesuaian. Panduan ini adalah template yang harus diuji build/inference di akun GPU, bukan klaim telah terdeploy.

3. Buat token privat yang sama untuk gateway dan worker dengan:

```powershell
py -c "import secrets; print(secrets.token_urlsafe(32))"
```

Set `MODEL_API_KEY` di worker dan gateway melalui **host secrets**, bukan git maupun frontend.

## Bagian D — Gateway publik (agar token GPU tidak tampil di website)

1. Deploy folder `gateway/` sebagai service terpisah di Railway, root directory `gateway` (Dockerfile berada di situ). Generate domain HTTPS.
2. Set environment:

```text
ALLOWED_ORIGINS=https://URL-PORTFOLIO-VERCEL-TERVERIFIKASI
MODEL_API_KEY=<PRIVATE_RANDOM_SECRET_SAMA_DENGAN_WORKER>
SEGMENT_MODEL_URL=https://URL-PRIVATE-AI-WORKER-TERVERIFIKASI
SEARCH_MODEL_URL=
FOOD_MODEL_URL=
DEMO_REQUESTS_PER_MINUTE=6
DEMO_REQUESTS_PER_DAY=150
```

3. Uji `https://REAL-GATEWAY-DOMAIN/health`. Field `available` berisi capability dari worker yang sedang responsif. Cloud GPU **cold start** dapat membutuhkan waktu; klik ulang CHECK API STATUS saat worker siap. Test inference sebelum menandai final. Gateway menggunakan **in-process** limiter dan batas concurrency; untuk akses publik skala lebih besar, tambahkan Cloudflare WAF/Turnstile, kuota persisten di Redis, pencatatan usage, per-user limits, serta batas biaya GPU. CORS bukan autentikasi.
4. Jika gateway berjalan, isi di `public/assets/deployment-config.js` (yang aman untuk publik):

```js
export const modelGatewayUrl = 'https://REAL-GATEWAY-DOMAIN';
```

5. Commit, push, deploy ulang website Vercel. Model Playground akan mencoba menyambung otomatis, hanya membuka tombol model jika server melaporkan capability. UI browser tidak pernah mendapat token GPU.

**Flow:** Browser → public Railway gateway → private token header on server → Runpod/CPU trained-model worker → JSON/PNG result. Jangan akses Runpod langsung dari browser dengan API token.

## Checklist sebelum go live

- [ ] Vercel website, profil, animasi, halaman proyek, studio dan playground berfungsi di desktop + mobile.
- [ ] App Laravel asli boot tanpa debug/stack trace; database demo baru; admin/user terpisah; route update terlindung.
- [ ] URL asli diuji dan baru dicantumkan di `deployment-config.js`.
- [ ] Model asli, class labels/preprocessing sesuai eksperimen; cek 10-20 sample inferensi.
- [ ] Gateway API key server-side; CORS terbatas; rate limit WAF dan cap billing dikonfigurasi.
- [ ] Tidak ada checkpoint privat, foto karyawan, database internal, credential di git.
- [ ] Log model tidak menyimpan gambar pengguna; hapus file sementara, batasi ukuran, pertimbangkan privasi.
- [ ] Domain HTTPS dan status endpoint telah diuji dari jaringan eksternal.

## Yang dapat dan belum dapat dilakukan pada ZIP ini

**Ada sekarang:** source portofolio lengkap yang bisa di-deploy statis, enam preview interaktif, kode worker model FastAPI, dua Dockerfile model CPU/GPU, gateway API server, template deployment untuk tiga repository Laravel, script Windows mempersiapkan source asli, dan wiring frontend untuk URL hosting yang telah terverifikasi.

**Masih perlu konfigurasi pengguna/penyesuaian:** akun dan akses billing Vercel/Railway/Runpod, menyiapkan database demo, pemeriksaan model/bobot, autentikasi aplikasi dan seed demo, membangun Docker yang cocok untuk setiap codebase, menambahkan URL asli, pengujian beban dan izin publikasi kode/data.

## Bagian E — Verifikasi otomatis sebelum membagikan portofolio

Setelah semua server memiliki domain HTTPS **nyata**, jalankan (ganti dengan URL faktual):

```powershell
py scripts\verify_deployments.py --portfolio https://URL-VERCEL-ASLI --gateway https://URL-GATEWAY-ASLI --app https://URL-DRONE-ASLI --app https://URL-OC-JAYA-ASLI
```

Skrip hanya memeriksa keterjangkauan dan respons kesehatan/halaman, **bukan** menilai keakuratan YOLO atau menguji izin akses aplikasi. Pengujian inference dengan sampel, workflow database dan mobile browser tetap perlu dilakukan.
