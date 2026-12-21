# Komposit objek rumah tangga | Track M

Ustu Bina Syahdiba, 5054241001. EA234503 Visi Komputer, CPMK 4.
D1=1 memilih Track M, D2=0 piramida Laplacian buatan sendiri, D3=0 closed-form matting dengan trimap. Pembandingnya alpha feathering. Masing-masing diuji dengan dan tanpa harmonisasi Lab.

## Data 21 Desember 2026

Sebelas foto utama dan sebelas pendamping NRP disalin utuh ke data/raw. Pemetaan nama asli ada di data/checklist.csv. Foto di Tes adalah sumber lokal dan tidak diperlukan saat menjalankan program. Tidak tampak orang lain pada foto terpilih. Pemilik perlu mengonfirmasi izin dan memeriksa metadata lokasi sebelum berbagi.

| Set | Sumber | Latar tujuan | Evaluasi |
|---|---|---|---|
| 01 | Dinosaurus | wall_bg | Acuan 01_ref, posisi diperkirakan |
| 02 | Botol ungu | wall_bg | Visual, label pada 02_ref berputar |
| 03 | Boneka ikan | card_bg | Visual |
| 04 | Deodoran | card_bg | Visual |
| 05 | Botol semprot | card_bg | Visual |

Foto close_bg dan red_fg adalah dokumentasi tambahan. Empat foto tanpa pasangan lengkap tidak disertakan. Untuk set 03 sampai 05, foto objek tanpa kertas di depan tembok menjadi sumber. Tidak ada acuan bersih di depan karton. Dua kondisi beda cahaya nyata belum terverifikasi.

Set 01 digeser 94 piksel ke kiri pada lebar 960 berdasarkan letak hidung. Ukuran, refleksi dan posisi kamera masih berbeda. PSNR, SSIM, LPIPS dan ablation 1 sampai 4 reduksi hanya untuk set 01 dan perlu dibaca sebagai perkiraan. Statistik Lab dan perbandingan visual mencakup kelima set.

## Menjalankan dari akar repo dengan Python 3.12 (PowerShell)

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m unittest
.venv/Scripts/python.exe demo.py data/raw/03_fg.jpg data/annotations/03_trimap.png --bg data/raw/card_bg.jpg --levels 4 --sigma 1.5
.venv/Scripts/python.exe prepare_crops.py
.venv/Scripts/python.exe run_all.py --preview
```

Demo menerima foto dan mask berukuran sama. Gunakan --radius untuk mask biner, --levels untuk reduksi piramida, --sigma untuk pelembutan. Draf trimap memakai 0 untuk latar, 128 untuk tepi ambigu dan 255 untuk objek. Periksa terutama serat dan celah sebelum evaluasi akhir.

Pratinjau di outputs/preview melewati LPIPS dan melewati penilaian alpha bila anotasi belum ada. Gunakan outputs/annotation/01_crop.png dan 03_crop.png sebagai sumber anotasi manual independen. Gambar opasitas skala abu-abu 200 x 200 tanpa mengubah ukuran, hitam untuk latar, putih untuk objek, abu-abu untuk piksel campuran. Simpan sebagai data/annotations/01_alpha.png dan 03_alpha.png. Jangan menyalin prediksi model.

Jalankan `.venv/Scripts/python.exe run_all.py` setelah anotasi lengkap. Bobot AlexNet untuk LPIPS diunduh saat pertama kali digunakan. Hasil akhir masuk ke outputs/. SAD dan MSE dihitung hanya pada area ambigu. Bagikan hanya gambar R1_01.jpg sampai R5_05.jpg sesuai nomor responden. Minta pilihan paling realistis A sampai D untuk setiap set. Isi salinan data/votes.example.csv sebagai data/votes.csv lalu jalankan kembali. Seed 1001. Jangan bagikan key.csv kepada responden.

HIPOTESIS.md dan draf presentasi lama masih merujuk skenario robot. Hipotesis asli dipertahankan sebagai riwayat. Analisis kegagalan dan perbandingan hipotesis dengan hasil harus ditulis sendiri oleh mahasiswa.

## Catatan implementasi

- matting.py menghitung aksi Laplacian hanya pada jendela 3 × 3 yang
  menyentuh piksel unknown, lalu menyelesaikan sistem dengan gradien konjugat.
  Mask abu-abu yang sangat luas perlu dipersempit untuk membatasi memori.
- Piramida menyimpan selisih citra terhadap hasil downsample lalu upsample.
  Rekonstruksi memakai ukuran eksplisit agar resolusi ganjil tetap sesuai.
- Warna objek memakai RGB sumber, sehingga piksel transisi dapat membawa
  warna latar lama. Tidak ada estimasi warna foreground terpisah.
- Referensi metode: Levin, Lischinski & Weiss (2008), A Closed-Form Solution
  to Natural Image Matting. Burt & Adelson (1983), A Multiresolution Spline
  with Application to Image Mosaics. Zhang dkk. (2018), The Unreasonable
  Effectiveness of Deep Features as a Perceptual Metric.
