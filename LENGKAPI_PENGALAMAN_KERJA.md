# Melengkapi Cerita Career Journey (V3)

Informasi yang sudah diverifikasi dari LinkedIn (jabatan, perusahaan, bulan/tahun, kota):

1. **Sep 2023 – Feb 2024:** Junior Web Developer — PT Pertamina Lubricants, Jakarta Utara.
2. **Nov 2024 – Jan 2026:** Officer Business Intelligence Analyst — Asian Agri, Medan.
3. **Feb 2026 – sekarang:** AI Business Analyst — PT Dharma Satya Nusantara Tbk, Jakarta Timur.

Posisi **Merch - Specialist tidak dimasukkan**, sesuai arahan. Deskripsi yang tampil saat ini adalah cerita transisi keahlian secara umum, **bukan klaim aktivitas khusus atau capaian yang sudah terverifikasi**.

## Detail yang bisa diberikan kapan pun

Untuk setiap perusahaan, ceritakan sebisanya (tidak harus semuanya):

- **Sistem / produk yang dikerjakan:** nama dan tujuannya; jelaskan apabila nama harus disamarkan.
- **Tanggung jawab pribadi:** fitur, modul, desain arsitektur, ETL, dashboard, model AI, pipeline, dsb. Pilih yang benar-benar dikerjakan.
- **Teknologi:** bahasa, framework, database, infrastruktur, tooling.
- **Problem dan kontribusi:** masalah awal, solusi yang diterapkan, tantangan teknis.
- **Dampak:** metrik sebelum–sesudah, penghematan waktu, cakupan data, atau kualitas hasil (jika boleh dipublikasi).
- **Bukti publik:** screenshot yang sudah disanitasi, diagram arsitektur umum, GitHub URL, atau live demo berbasis data contoh.

### Format paling mudah untuk bercerita

**Perusahaan / periode:**

**Apa masalah utama yang dihadapi tim:**

**Apa yang saya kerjakan:**

**Teknologi yang digunakan:**

**Hasil atau pencapaian yang boleh ditampilkan:**

**Proyek terkait di GitHub (jika ada):**

> Jangan mengunggah credential, informasi perusahaan yang belum diizinkan, server internal, atau data produksi ke website publik. Untuk proyek internal kita bisa membuat demo dengan data sintetis.

## Cara revisi data di website

1. Buka file `career_data.json` dari folder utama proyek.
2. Edit masing-masing objek di dalam `roles`. Gunakan urutan karier lama → baru.
3. Jalankan di PowerShell: `py update_career.py`.
4. Jalankan `py -m unittest discover -s tests -v`.
5. Tes lewat server lokal `py -m http.server 3000 --directory public` lalu `http://localhost:3000/#journey`.
6. Commit perubahan dan push ke GitHub agar Vercel deploy otomatis.

Anda tidak perlu menyunting kode CSS atau HTML jika hanya ingin mengganti tanggal, nama jabatan, fokus keahlian, atau deskripsi pekerjaan.


## Tambahkan profil diri sebelum perjalanan proyek

Bagian **Profile** sudah tersedia di `public/index.html`, pada section `id="profile"`. Saat kamu siap, tambahkan latar pendidikan (hanya jika sudah dikonfirmasi), motivasi profesional, bidang pekerjaan yang dipilih, permasalahan yang sering diselesaikan, filosofi kerja, keahlian inti, dan pencapaian yang aman ditampilkan.

Gunakan narasi natural dalam sudut pandang pertama ("I ...") dan pastikan setiap klaim adalah kontribusimu sendiri, bukan klaim keseluruhan tim. Jika ingin menambah halaman CV PDF, lakukan setelah datanya disepakati.

`/playground/` adalah eksperimen publik dengan data contoh dan pixel algorithm; untuk deploy checkpoint model terlatih, ikuti `backend/README.md`.
