# Matting dan blending objek rumah tangga

**Ustu Bina Syahdiba · 5054241001**

EA234503 Visi Komputer, CPMK 4

Eksperimen ini membandingkan *alpha feathering* dan piramida Laplacian untuk memindahkan lima objek ke latar baru. Setiap metode menghasilkan dua komposit, satu dengan warna asli dan satu dengan koreksi warna Lab.

Tiga digit terakhir NRP adalah **001**. Dari kanan, D1 = 1 menentukan Track M, D2 = 0 menentukan implementasi piramida Laplacian, dan D3 = 0 menentukan *closed-form matting* dengan trimap.

## Menjalankan demo

Jalankan perintah berikut dari direktori proyek di PowerShell dengan Python 3.12.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m unittest
.venv/Scripts/python.exe demo.py data/raw/03_fg.jpg data/annotations/03_trimap.png --bg data/raw/card_bg.jpg --levels 4 --sigma 1.5
```

Buka `outputs/demo/compare.png`. Baris atas memperlihatkan foto sumber dan latar. Dua baris berikutnya membandingkan feathering di kiri dan piramida di kanan, sebelum dan sesudah koreksi Lab.

Foto dan mask harus berukuran sama setelah koreksi orientasi EXIF. Tanpa `--bg`, program memakai latar abu-abu. Parameter `--levels` mengatur jumlah reduksi piramida, `--sigma` mengatur lebar transisi feathering, dan `--radius` menentukan lebar tepi saat program mengubah mask biner menjadi trimap.

Jika area latar pada trimap hanya memiliki satu warna di foto tujuan, program menampilkan pesan dan melewati koreksi Lab. Dalam kondisi ini, baris bawah `compare.png` sama dengan baris tengah. Gunakan foto latar yang bervariasi seperti pada perintah di atas untuk membandingkan efek koreksi warna.

## Data dan foto acuan

Saya memotret objek di rumah pada malam 21 Desember 2026. Dari 26 foto, 11 foto utama memiliki pendamping dengan NRP dan tanggal. [Daftar pasangan](data/checklist.csv) mencatat nama asli untuk 22 JPEG di `data/raw/`. Tidak ada orang lain yang tampak dalam foto terpilih. Berkas asli menyimpan EXIF, termasuk lokasi pemotretan.

| Set | Objek | Latar tujuan | Penggunaan |
|---|---|---|---|
| 01 | Boneka dinosaurus | Dinding | Perbandingan visual dan metrik terhadap `01_ref.jpg` |
| 02 | Botol ungu | Dinding | Visual. Arah label pada foto acuan berbeda. |
| 03 | Boneka ikan | Karton | Visual dan potongan untuk anotasi alpha |
| 04 | Deodoran | Karton | Visual |
| 05 | Botol semprot | Karton | Visual |

Set 03–05 memakai foto objek di depan dinding sebagai sumber karena versi di depan karton memuat kertas NRP. Foto `close_bg` dan `red_fg` menjadi dokumentasi tambahan.

Pada set 01, program menggeser foto sumber dan trimap 94 piksel ke kiri pada lebar kerja 960 piksel. Patokannya ujung hidung dinosaurus. Perbedaan skala, sudut kamera dan pantulan lantai masih memengaruhi skor. Dua pasangan dengan perbedaan pencahayaan nyata belum terverifikasi.

## Reproduksi eksperimen

| Perintah setelah `.venv/Scripts/python.exe` | Hasil |
|---|---|
| `run_all.py --preview` | Pratinjau tanpa LPIPS di `outputs/preview/` |
| `run_all.py --pending-alpha` | Pengukuran termasuk LPIPS di `outputs/experiment/` meski anotasi belum lengkap |
| `run_all.py` | Evaluasi lengkap di `outputs/` setelah kedua anotasi alpha tersedia |

LPIPS mengunduh bobot AlexNet saat pertama kali dijalankan. Setiap folder hasil memuat perbandingan gambar, potongan tepi, statistik Lab dan lembar survei. PSNR, SSIM, LPIPS serta uji 1–4 reduksi memakai set 01 saja. Hasil berikut berasal dari `outputs/composite.csv`.

| Metode | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|
| Feathering | 27,63 | 0,87896 | 0,08343 |
| Piramida Laplacian | 27,89 | 0,87917 | 0,08516 |
| Feathering + Lab | 24,25 | 0,87625 | 0,08834 |
| Piramida + Lab | 24,45 | 0,87675 | 0,08917 |

### Anotasi alpha

Trimap memisahkan latar (0), tepi ambigu (128) dan objek (255). Program memperkirakan alpha pada tepi dengan model warna lokal 3 × 3 dan metode gradien konjugat. Warna piksel sumber tetap dipakai sehingga warna latar lama bisa terbawa di tepi.

```powershell
.venv/Scripts/python.exe prepare_crops.py
.venv/Scripts/python.exe annotate.py 01
.venv/Scripts/python.exe annotate.py 03
```

Alat anotasi membuka potongan RGB 200 × 200 dari [koordinat sumber](data/crops.csv). Panel kiri untuk melukis opasitas dan panel kanan untuk melihat hasil. Putih berarti objek penuh, hitam berarti latar, dan abu-abu berarti campuran. Klik kiri untuk melukis, klik kanan untuk menghapus. Radius 0 menghasilkan goresan satu piksel. Tombol `u` membatalkan goresan, `s` menyimpan, dan `Esc` keluar tanpa menyimpan.

Program membaca `data/annotations/01_alpha.png` dan `03_alpha.png` sebagai acuan manual yang terpisah dari prediksi. SAD dan MSE hanya mencakup piksel ambigu dalam kedua potongan. Kedua acuan manual sudah tersedia. Perintah anotasi di atas hanya diperlukan jika membuat ulang acuan. Program melindungi berkas yang sudah ada dari penimpaan.

| Potongan 200 x 200 | Piksel ambigu | SAD | MSE |
|---|---:|---:|---:|
| 01 Dinosaurus | 5.771 | 1.187,91 | 0,13435 |
| 03 Boneka ikan | 4.639 | 635,73 | 0,06679 |

Kedua mask manual hanya berisi nilai 0 dan 255. Pengukuran di `outputs/matte.csv` membandingkan prediksi kontinu terhadap acuan biner pada skala 0 sampai 1. SAD merupakan jumlah galat absolut tanpa pembagian 1.000, sehingga nilainya juga dipengaruhi jumlah piksel. Acuan ini belum mengukur transparansi parsial serat.

### Penilaian visual

Google Form mencatat delapan jawaban untuk masing-masing dari lima objek. Semua pengisi melihat susunan gambar yang sama untuk satu objek. Urutan metode A sampai D mengikuti kunci R1 (seed 1001) dan berbeda antarobjek. Data yang tersedia berupa [jumlah suara per pilihan](data/form_counts.csv), tanpa identitas atau jawaban per individu.

| Objek | Feathering | Piramida | Feathering + Lab | Piramida + Lab |
|---|---:|---:|---:|---:|
| Dinosaurus | 7 | 1 | 0 | 0 |
| Botol ungu | 7 | 1 | 0 | 0 |
| Boneka ikan | 5 | 3 | 0 | 0 |
| Deodoran | 7 | 1 | 0 | 0 |
| Botol semprot | 6 | 2 | 0 | 0 |
| Total | 32 (80%) | 8 (20%) | 0 (0%) | 0 (0%) |

Feathering mendapat suara terbanyak pada setiap objek. Persentase dihitung dari 40 pilihan. Metrik citra di atas hanya mencakup dinosaurus.

Program membaca rekap Google Form dan menulis jumlah suara per metode ke `votes.csv` di folder hasil. Kunci R1 terdapat di lima baris pertama `key.csv`. Format lama `data/votes.csv` hanya untuk survei terpisah dengan urutan berbeda per orang. Jika berkas itu ada, program mendahulukannya. Jangan masukkan rekap Google Form ke format tersebut.

## Referensi

- Levin, Lischinski dan Weiss (2008). *A Closed-Form Solution to Natural Image Matting*.
- Burt dan Adelson (1983). *A Multiresolution Spline with Application to Image Mosaics*.
- Zhang dkk. (2018). *The Unreasonable Effectiveness of Deep Features as a Perceptual Metric*.

[Hipotesis awal](HIPOTESIS.md) · [Logbook](LOGBOOK.md) · [Deklarasi AI](AI_DECLARATION.md)
