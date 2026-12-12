# Komposit Robot Humanoid Lab Robotika Ichiro ITS

Ustu Bina Syahdiba, NRP 5054241001. EA234503 Visi Komputer, CPMK 4.

D1 = 1 (ganjil) memberi Track M. D2 = 0 memilih piramida Laplacian buatan
sendiri. D3 = 0 memilih closed-form matting dengan trimap manual. Pembanding
dasarnya alpha feathering. Kedua metode diuji dengan dan tanpa harmonisasi Lab.

## Pemotretan

Target **50 foto utama** = 17 foreground (fg) + 17 latar kosong (bg) +
16 foto acuan (ref). Siapkan juga 50 foto pendamping, total 100 JPEG.
Gunakan [checklist 50 pasangan](data/checklist.csv) saat memotret.
Nomor 01–16 masing-masing membutuhkan tiga foto utama. Nomor 17 hanya dua.


Gunakan kamera utama, JPEG asli, orientasi mendatar 4:3, tripod dan timer.
Matikan mode potret. Pilih satu robot humanoid yang bisa difoto dalam posisi
statis dengan izin lab. Siapkan kuas pembersih elektronik berbulu halus,
karton polos yang kontras, lampu meja, serta kertas NRP 5054241001 dan tanggal.
Pakai robot yang sama untuk 17 set. Sudut kamera boleh berubah antarset.

| Set | Komposisi dan cahaya | Nama dasar foto |
|---|---|---|
| 01 | Tampak depan, kuas tegak di samping tangan. Sumber lampu hangat, target lampu putih lab. | 01_fg, 01_bg, 01_ref |
| 02 | Tampak serong, kuas di samping lengan. Sumber cahaya samping terang, target cahaya lab merata. | 02_fg, 02_bg, 02_ref |
| 03–05 | Celah lengan dan torso di depan rak. Ambil dari kiri, kanan, lalu serong. | NN_fg, NN_bg, NN_ref |
| 06–08 | Kaki robot di lapangan. Variasikan garis lurus, sudut, dan lingkaran lapangan. | NN_fg, NN_bg, NN_ref |
| 09–11 | Badan robot di meja kerja. Gunakan latar polos, rak kabel, dan papan komponen. | NN_fg, NN_bg, NN_ref |
| 12–14 | Kepala dan bahu. Variasikan arah cahaya sumber dari kiri, kanan, dan atas. | NN_fg, NN_bg, NN_ref |
| 15–16 | Siluet seluruh robot dari depan dan belakang dengan latar lab yang ramai. | NN_fg, NN_bg, NN_ref |
| 17 | Tampak serong di lokasi baru untuk uji visual dan suara responden saja. | 17_fg, 17_bg |

Ganti NN dengan nomor dua digit. Setiap variasi memakai satu nomor tersendiri.

**Dua foto tepi halus.** Untuk set 01 dan 02, letakkan kuas pada dudukan
terpisah di samping robot. Bulu harus tampak jelas dengan latar di sela-selanya
pada resolusi kerja 960 px. Dekatkan kamera jika bulu terlalu kecil.
Masukkan robot, kuas dan dudukannya sebagai satu kelompok objek saat membuat
trimap. Warnai daerah bulu yang ambigu dengan abu-abu. Pilih crop 200 × 200
di ujung bulu pada masing-masing set. Tepi keras bodi saja tidak cukup.

1. Pilih lokasi tujuan dan kunci posisi kamera, fokus, white balance dan
   eksposur. Ambil bg sebelum menempatkan robot dan kuas. Jika robot harus
   tetap di tempat, gunakan latar terpisah yang dapat dipindah dan foto latar
   itu tanpa robot dari sudut, jarak dan pencahayaan yang sama.
2. Untuk 01–16, ambil ref dengan robot beserta aksesori di posisi akhir di bawah
   cahaya tujuan. Pastikan robot diam dan kuas tidak bergeser.
3. Untuk fg, selipkan karton di belakang seluruh siluet objek sampai mengisi
   latar. Pada 01 dan 02 ubah cahaya sesuai tabel. Jangan menggeser kamera,
   robot atau kuas antara ref dan fg. Set 17 cukup bg dan fg.
4. **Setiap** selesai satu foto utama, ambil foto kedua dengan kertas terlihat
   di lokasi yang sama sebelum mengubah adegan. Contoh 01_fg.jpg dan
   01_fg_nrp.jpg. Total 50 foto utama dan 50 pendamping di data/raw/.
   Salin langsung lewat kabel atau transfer file asli. Ganti nama saja,
   jangan ekspor ulang. Kode mengecek keberadaan EXIF, periksa sendiri
   tanggal, keterbacaan kertas, keaslian dan keselarasan gambar.
5. Jika memakai data pembanding tambahan, beri awalan ext_ dan pisahkan dari 50 foto.

**Izin foto** — Belum ada foto pribadi dalam repo. Setelah pemotretan, tulis
pernyataan yang benar di sini tentang ada tidaknya orang lain dan persetujuan
mereka. Hindari wajah dan data sensitif. Periksa GPS di EXIF sebelum berbagi.
Pertimbangkan repo privat dengan akses dosen agar file asli tetap utuh.

## Instalasi dan demo

Gunakan Python 3.12 dan terminal di akar repo. Contoh untuk Windows PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest -v
python demo.py data/raw/01_fg.jpg data/annotations/01_trimap.png --bg data/raw/01_bg.jpg --levels 4 --sigma 1.5
```

Untuk demo ringan cukup numpy, Pillow dan opencv-python. Dua argumen pertama
menerima foto dan mask baru. Tanpa --bg, latar abu-abu membantu memeriksa tepi.
Mask biner putih untuk objek otomatis mendapat pita tak pasti selebar radius
--radius 5 di tiap sisi. Untuk penilaian tetap gunakan trimap manual.
Bandingkan --sigma 0.7 dengan --sigma 3 atau --levels 2 dengan --levels 4.
Ganti --out untuk menyimpan tiap percobaan. Di compare.png, kolom kiri adalah
feathering dan kanan piramida, dengan masukan pada baris pertama dan koreksi
Lab pada baris terakhir. Saat memakai latar abu-abu konstan, simpangan baku
target nol sehingga koreksi Lab menghilangkan variasi. Pakai latar foto untuk evaluasi.

## Anotasi dan evaluasi

1. Buat data/annotations/01_trimap.png hingga 17_trimap.png secara manual
   di editor gambar. Samakan ukuran dengan fg setelah orientasi EXIF. Gunakan
   255 untuk objek pasti, 0 untuk latar pasti dan 128 untuk area tepi ambigu.
   Simpan PNG abu-abu tanpa transparansi. Sisakan area hitam dan putih.
2. Jalankan python prepare_crops.py. Lihat outputs/annotation/*_full.png.
   Ubah x,y di data/crops.csv sesuai pojok kiri atas crop di foto kerja
   (sisi terpanjang maksimal 960 px). Jalankan ulang sampai semua 17 crop memuat tepi.
3. Anotasi alpha dari 01_crop.png dan 02_crop.png secara independen pada
   resolusi 200 × 200. Pertahankan detail tepi dengan nilai kontinu dari
   0 sampai 255. Simpan di data/annotations/01_alpha.png dan 02_alpha.png.
   Hindari menyalin prediksi model atau memakai trimap sebagai acuan.
4. Jalankan **python run_all.py**. Saat pertama kali dipakai, LPIPS memuat
   bobot AlexNet lewat Torch. Siapkan koneksi sebelum hari demo. Untuk cek
   offline tanpa LPIPS, gunakan python run_all.py --preview (outputs/preview/).
5. Tunjukkan 17 lembar R1_01.jpg sampai R1_17.jpg kepada responden pertama,
   lalu R2 untuk orang kedua dan seterusnya. Tanyakan pilihan paling realistis
   A/B/C/D per set. Jangan tunjukkan key.csv. Salin data/votes.example.csv
   ke data/votes.csv dan isi pilihan 5 orang. Jalankan ulang perintah lengkap.
   Untuk lebih dari lima, tambah baris dan gunakan --respondents N secara konsisten.

| Keluaran di outputs/ | Isi dan pemakaian pada slide |
|---|---|
| photos.jpg, photos_nrp.jpg | Kolase slide 3 |
| matte.csv | SAD tanpa pembagi dan MSE pada alpha 0–1 di piksel unknown dua crop |
| composite.csv | PSNR (dB), SSIM RGB, LPIPS AlexNet pada citra penuh set 01–16 |
| lab.csv | Selisih absolut rerata dan simpangan baku tiap kanal objek pasti vs latar di luar objek |
| votes.csv | Suara tiap metode per set setelah data responden lengkap |
| 01/ sampai 17/ | grid.jpg, zoom.png, alpha dan empat hasil PNG |
| ablation.csv, ablation.png | SSIM dan PSNR piramida + Lab, grafik rerata SSIM ± 1 simpangan baku untuk 1–4 reduksi |

Pindahkan hasil ke slide 7–9. Laporkan cara merangkum 16 set beracuan dan jumlah
suara. Lengkapi sendiri slide 10–12 dan kesimpulan slide 14 lalu ekspor PDF
baru. Draf PowerPoint tidak berubah otomatis. Perbarui deklarasi dan logbook
pada minggu berikutnya. Rekam demo maksimal 8 menit dengan wajah, suara,
layar dan penjelasan satu fungsi inti baris demi baris.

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
