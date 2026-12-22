# Deklarasi penggunaan AI

**Alat yang digunakan**

ChatGPT dan Codex dengan GPT-6.

**Tujuan dan ringkasan prompt utama**

Saya meminta bantuan untuk merencanakan pemotretan, memeriksa kualitas foto, menyusun kode matting dan blending, serta menyiapkan presentasi.

## Bagian yang dibantu AI

| Bagian | Bentuk bantuan |
|---|---|
| Implementasi | AI menyusun draf awal `matting.py`, `demo.py`, `run_all.py`, `prepare_crops.py`, `test_matting.py` dan konfigurasi proyek. AI juga membuat alat anotasi `annotate.py`. |
| Data dan evaluasi | AI membantu mencocokkan pasangan foto, membuat draf trimap, memilih potongan tepi dan memperkirakan pergeseran set 01. Bantuan pengujian mencakup koreksi trimap set 02 dan 05, perhitungan LPIPS, pembuatan lembar survei dan pemetaan rekap Google Form ke metode sesuai kunci R1. |
| Dokumentasi | AI membantu menyusun draf hipotesis, README, logbook, deklarasi ini, panduan demo, serta isi dan catatan pembicara slide 1–14. |

## Perubahan yang saya lakukan

Saya mengganti rencana pemotretan robot di laboratorium dengan objek rumah tangga agar pemotretan bisa dilakukan di rumah pada malam hari. Saya mengambil foto sendiri. Setelah memeriksa set pertama, saya memotret ulang dengan posisi kamera lebih stabil, mencantumkan tanggal di samping NRP dan menyediakan berkas asli agar EXIF tetap terbaca.

## Contoh pemeriksaan saran AI

AI menyarankan penambahan 13 berkas untuk melengkapi rencana pemotretan. Jumlah itu saja belum menjamin setiap foto punya pendamping. Pemeriksaan visual dengan mencocokkan objek, latar dan kertas NRP menunjukkan bahwa 26 berkas hanya membentuk 11 pasangan lengkap. Tiga foto di depan karton tidak memiliki versi tanpa kertas, sedangkan foto acuan botol merah tidak memiliki pendamping.

Dengan bantuan AI, pemilihan data diubah menjadi pemeriksaan per pasangan. Hasilnya tercatat di [daftar foto](data/checklist.csv). Untuk set 03–05, foto di depan dinding digunakan sebagai sumber dan karton kosong sebagai latar. Ketiga set tersebut hanya dipakai untuk perbandingan visual komposit karena tidak ada foto acuan yang sesuai.

Rekap Google Form berasal dari jawaban responden. Saya menggambar dua mask biner secara manual. AI membantu mengekstrak panel mask dari tangkapan layar tanpa mengubah nilai piksel, memeriksa kesesuaian dengan foto sumber, serta menghitung SAD dan MSE.

Saya menulis perbandingan ketiga hipotesis dengan hasil eksperimen serta analisis kasus botol ungu, boneka ikan dan botol semprot. AI membantu mencocokkan angka dengan CSV, menyunting ejaan, menyesuaikan istilah dengan kode, serta meringkas dan menata tulisan saya di slide 10–12 dan catatan pembicara.
