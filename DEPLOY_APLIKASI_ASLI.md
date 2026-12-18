# MENAYANGKAN APLIKASI WEB ASLI (LARAVEL) — TANPA KLAIM PALSU

Di V4, folder `public/apps/` berisi **rekonstruksi antarmuka interaktif** dengan data sintetis (bisa diklik, tambah sample record, ubah status/stok, ekspor CSV). Ini **bukan** Laravel yang sedang berjalan di Vercel. Source repo Laravel asli **tidak** dibundel dan server aslinya **belum** dideploy.

Berikut repositori PHP/Laravel yang memiliki fitur lebih kompleks berdasarkan route publik:

- `https://github.com/R3tarb0y/Drone-Operation` — aset drone, sparepart, request/approval, budget & reports.
- `https://github.com/R3tarb0y/OC-Jaya` — procurement (PO), product catalog, inbound/outbound goods.
- `https://github.com/R3tarb0y/pertamina-lube-app` — pencatatan oil, inventory, barcode dan export.

## Tiga jenis 'live' yang sengaja dibedakan

| Mode | Bisa diklik? | Butuh PHP/database? | Sudah disediakan dalam ZIP? |
|---|---|---|---|
| Preview rekonstruksi | Ya | Tidak | Ya, enam preview di `/live-apps/` |
| Aplikasi web asli berfungsi | Ya | Untuk Laravel: ya | Belum, perlu deploy repo asli satu per satu |
| Model ML asli | Ya, setelah API aktif | Backend model/weights | Kerangka adapter backend tersedia, bobot model belum |

## Cara menghidupkan satu aplikasi Laravel asli

1. **Audit repository**: cek `composer.json`, versi PHP/Laravel, route, controller, asset/build frontend, `.env.example`, SQL migrations/seeds dan keterkaitan storage. Periksa dependensi, duplikasi project, permission/authorization, keamanan upload, kredensial yang pernah ter-commit, serta apakah aplikasi memakai data/aset milik perusahaan.
2. **Siapkan data demo**, jangan salin database operasional atau data pribadi perusahaan ke internet. Seed akun visitor read-only atau data sintetis. Jangan biarkan seluruh pengunjung mengakses fitur tambah/hapus transaksi dengan hak admin pada database yang sama.
3. **Hosting**: pilih penyedia yang mendukung aplikasi PHP/Laravel dan database, misalnya Railway (panduan resmi `https://docs.railway.com/guides/laravel`) atau Render Docker (`https://render.com/docs/deploy-php-laravel-docker`). Vercel portfolio statis tidak otomatis menjadi PHP-FPM server.
4. **Konfigurasi** pada server aplikasi asli: `APP_ENV=production`, `APP_DEBUG=false`, `APP_URL=https://<HOST_ASLI>`, `APP_KEY` yang dibuat dengan `php artisan key:generate --show`, koneksi DB, HTTPS, upload storage yang persisten, serta proteksi rate-limit & session.
5. **Jalankan deploy**: build asset frontend, instal Composer dependencies, jalankan migrations ke database *demo yang memang sudah disiapkan*, konfigurasi storage path dan worker bila diperlukan. Jalankan tes login, CRUD aman, export dan health check. Periksa log tanpa mengekspos stack trace.
6. **Aktifkan URL produksi yang benar-benar hidup** dengan membuka `public/assets/live-apps.js` dan mengganti `liveUrl:null` untuk aplikasi yang bersangkutan:

```js
// Contoh KONFIGURASI SAJA: ganti setelah ada URL HTTPS nyata dan sudah diuji.
{
  id: 'drone-operations',
  // properti lain tetap ...
  liveUrl: 'https://URL-ASLI-APP-DRONE.example.com'
}
```

Penting: contoh URL di atas **bukan** situs aktif. Setelah berisi URL riil, studio otomatis menampilkan `REAL DEPLOYMENT ↗`, dan halaman case study menampilkan `OPEN ORIGINAL DEPLOYMENT ↗`. Pengunjung tetap bisa menggunakan preview statis yang selalu tersedia.

## Mengapa tidak selalu pakai iframe untuk aplikasi asli?

Aplikasi asli bisa memasang `X-Frame-Options: DENY` atau CSP `frame-ancestors`, mempunyai autentikasi, dan cookie third-party sehingga embed dari domain lain tidak selalu bisa. Karena itu **URL asli dibuka di tab baru**. Hanya preview yang dimiliki oleh portofolio dan berada pada origin yang sama yang ditampilkan di iframe.

## Catatan keamanan

- Pisahkan data publik-demo dengan produksi. Jangan membuka PostgreSQL lokal atau SQL Server internal langsung ke internet.
- Tidak ada password, token, `.env`, private key, hasil perusahaan sensitif atau data pegawai dalam portofolio publik.
- Gunakan akun read-only atau sample data yang dapat di-reset; hindari pendaftaran publik bila belum aman.
- Untuk mengatasi beban dan spam, aktifkan rate-limit dan batas operasi pada hosted web app maupun hosted AI API.
- Jika ada hak milik atau pembatasan perusahaan/klien, publikasi source dan aplikasi asli harus mendapatkan izin.

## Halaman demo publik yang langsung bisa diakses begitu portofolio V4 dideploy

- `/live-apps/` — studio 6 aplikasi, frame desktop/mobile dan link source.
- `/apps/drone-operations/` — sample asset/spare/request, tambah catatan, approve, export CSV.
- `/apps/procurement-platform/` — sample PO/product/movement, cari, tambah, export.
- `/apps/lubricant-inventory/` — sample oil/inventory/transaction.
- `/apps/product-api-explorer/` — memanggil Fake Store API jika online; fallback sampel jelas.
- `/apps/tic-tac-toe/` — permainan melawan computer AI algoritmis sederhana.
- `/apps/rock-paper-scissors/` — permainan melawan pilihan acak.

URL final adalah *base URL Vercel kamu + path* di atas, baru ada setelah proyek **berhasil dideploy ke akunmu**.
