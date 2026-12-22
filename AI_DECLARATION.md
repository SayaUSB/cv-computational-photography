# Deklarasi penggunaan AI

## Pekerjaan saya

Saya mengganti rencana pemotretan robot di laboratorium dengan objek yang bisa saya foto di rumah pada malam hari. Saya memotret ulang dengan kamera lebih stabil, menambahkan tanggal pada kertas NRP, dan menyimpan foto asli beserta EXIF.

Saya menggambar mask biner untuk potongan dinosaurus dan boneka ikan. Saya juga mengumpulkan penilaian lewat Google Form dan memberikan rekap delapan jawaban per objek.

Saya menulis analisis botol ungu, boneka ikan, dan botol semprot berdasarkan pengamatan saya. Untuk setiap kasus, saya menjelaskan bagian yang terlihat janggal, metode yang menimbulkannya, kemungkinan penyebab, dan usulan perbaikan. Saya membandingkan ketiga hipotesis dengan hasil pengukuran set dinosaurus. Saya merekam sendiri wajah dan suara untuk presentasi.

## Bantuan ChatGPT dan Codex (GPT-6)

Prompt utama saya, diringkas dari beberapa percakapan, adalah meminta bantuan memeriksa kelengkapan foto, mengimplementasikan metode Track M sesuai NRP 001, menguji hasilnya, dan menyiapkan presentasi dari data serta tulisan saya.

| Bagian | Bantuan yang digunakan |
|---|---|
| Data dan anotasi | Pencocokan pasangan foto, draf trimap dan koreksi set 02 serta 05, pemilihan potongan, alat anotasi, serta ekstraksi dua mask dari tangkapan layar (`prepare_crops.py`, `annotate.py`, `data/annotations/`). |
| Kode dan pengujian | Draf implementasi matting, blending dan Lab (`matting.py` baris 6–116), pembacaan masukan dan demo (`demo.py` baris 11–61), konfigurasi, tes, serta perbaikan Lab saat latar seragam. |
| Evaluasi | Perkiraan pergeseran set 01, perhitungan metrik termasuk LPIPS, pengacakan gambar dan pemetaan rekap suara (`run_all.py` baris 55–92 dan 105–243). |
| Dokumentasi dan presentasi | Draf hipotesis awal, README, logbook, deklarasi ini, panduan demo, slide 1–14 dan catatan pembicara. Untuk slide 10–12, AI membantu memeriksa angka, menyunting ejaan dan meringkas analisis saya. AI juga membantu menyusun naskah, merekam eksekusi program dan menyunting video. |

## Saran yang saya koreksi

AI sempat menyarankan penambahan 13 berkas foto. Saya perlu memastikan setiap foto utama punya pendamping di lokasi yang sama. Setelah objek, latar, dan kertas NRP dicocokkan dengan bantuan AI, ternyata 26 berkas hanya menghasilkan 11 pasangan lengkap. Tiga foto di depan karton hanya tersedia dengan kertas NRP dan foto acuan botol merah tidak memiliki pendamping.

Saya memakai [daftar pasangan](data/checklist.csv) untuk mendokumentasikan 22 foto yang dipilih. Set 03–05 menggunakan foto sumber di depan dinding dan karton kosong sebagai latar. Karena tidak ada foto acuan yang sesuai untuk ketiganya, saya membatasi pengukuran PSNR, SSIM, dan LPIPS pada set dinosaurus.
