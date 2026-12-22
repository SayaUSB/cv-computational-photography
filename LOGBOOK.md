# Logbook CPMK 4

Ustu Bina Syahdiba · 5054241001 · Track M

## 12 Desember 2026

Rancangan awal memakai robot humanoid di Lab Ichiro ITS dengan kuas sebagai contoh tepi halus. [Hipotesis awal](HIPOTESIS.md) membahas feathering pada bulu kuas, koreksi Lab saat pencahayaan berbeda, dan jumlah reduksi piramida.

Lima uji unit lulus, termasuk rekonstruksi citra berukuran ganjil dan penolakan mask yang tidak valid. Empat pola piksel sementara dipakai untuk memeriksa ekspor gambar, tabel, grafik, dan pengacakan pilihan. Pengujian LPIPS tertunda karena bobot model belum tersedia.

## 13 Desember 2026

Rencana pemotretan mencakup 17 foto objek, 17 latar kosong dan 16 foto acuan. Saat itu belum ada foto di `data/raw/`. Urutan pemotretan yang direncanakan adalah latar kosong, objek di lokasi tujuan, lalu objek di depan karton dengan posisi kamera tetap.

## 21 Desember 2026

### Perubahan lokasi dan pemilihan foto

Saya mengganti objek laboratorium dengan benda yang bisa saya foto di rumah pada malam hari. Dua puluh salinan WhatsApp tidak memiliki EXIF. Saya memotret ulang dengan kamera lebih stabil, menambahkan tanggal pada kertas NRP dan memindahkan berkas asli.

Dari 26 JPEG, 11 pasangan lengkap masuk ke [daftar foto](data/checklist.csv). Tiga foto objek di depan karton hanya tersedia dengan kertas NRP. Satu foto acuan botol merah tidak memiliki pendamping. Keempatnya tidak masuk ke data terpilih.

### Pengolahan dan pengujian

- Lima objek menghasilkan 20 komposit. Pemeriksaan trimap menemukan bagian yang perlu dikoreksi pada label botol ungu dan celah pemicu botol semprot. Eksperimen dijalankan ulang setelah koreksi.
- Hanya dinosaurus yang digunakan untuk metrik citra. Pergeseran 94 piksel ke kiri mendekatkan posisi hidung pada foto sumber ke foto acuan. Arah label botol ungu berbeda, sedangkan tiga objek lain tidak memiliki acuan bersih di depan karton.
- LPIPS AlexNet berhasil dijalankan untuk keempat komposit dinosaurus. Nilainya berkisar antara 0,08343 dan 0,08917. Uji piramida dengan koreksi Lab mencakup satu sampai empat reduksi.
- Pada demo boneka ikan, perubahan dari empat ke dua reduksi mengubah hasil piramida. Hasil feathering tetap identik. Kelima uji unit lulus.
- Lima paket survei telah disiapkan, masing-masing berisi lima perbandingan.

[Hipotesis awal](HIPOTESIS.md) tetap memuat rencana sebelum perubahan lokasi. Data rumah tangga belum memverifikasi dua pasangan dengan perbedaan pencahayaan nyata.

### Rekap Google Form

Setiap objek mendapat delapan jawaban. Pemeriksaan terhadap 20 gambar pilihan memastikan urutan A sampai D sesuai dengan kunci R1. Feathering menerima 32 dari 40 pilihan dan piramida Laplacian menerima 8. Kedua metode dengan koreksi Lab memperoleh 0 suara. Rekap disimpan per objek tanpa merekonstruksi jawaban individu.

### Evaluasi alpha

Dua anotasi manual berasal dari panel kanan tangkapan layar set 01 dan 03. Setiap blok 3 x 3 piksel identik dipetakan kembali ke satu piksel sehingga ukuran acuan menjadi 200 x 200. Pemeriksaan ulang panel kiri cocok dengan kedua foto sumber. Nilai acuan hanya 0 dan 255.

Ketujuh uji unit lulus. Pengukuran pada area ambigu menghasilkan SAD 1.187,91 dan MSE 0,13435 untuk dinosaurus (5.771 piksel), serta SAD 635,73 dan MSE 0,06679 untuk boneka ikan (4.639 piksel).

## 22 Desember 2026

Saya menulis analisis tiga kasus dari set 02, 03 dan 05. Untuk setiap objek, saya mencatat bagian yang terlihat kurang alami, metode yang digunakan, dugaan penyebab dan usulan perbaikan. Slide 11–12 memuat ringkasan dan catatan pembicara memuat uraian tiap kasus. Usulan perbaikan belum diuji pada ketiga set tersebut.

Saya membandingkan tiga prediksi awal dengan pengukuran set dinosaurus. Slide 10 merangkum selisih SSIM kedua metode, perubahan LPIPS setelah koreksi Lab dan hasil uji satu sampai empat reduksi. Pengukuran hanya memakai satu acuan. Kondisi bulu kuas dan perbedaan pencahayaan pada rencana awal belum diuji secara langsung.

Saat persiapan demo, pengujian dengan potongan dinosaurus dan mask biner tanpa foto latar menghasilkan dua gambar Lab abu-abu polos. Penyebabnya adalah simpangan baku warna latar yang nol. Dengan bantuan Codex, fungsi `harmonize` diperbaiki agar melewati koreksi pada latar seragam dan memberi tahu pengguna. Pengujian ulang pada dua dan empat reduksi mempertahankan warna objek. Koreksi Lab tetap berjalan dengan latar karton. Delapan tes lulus dan 69 berkas hasil eksperimen tetap identik. Saat demo, perubahan jumlah reduksi bisa diperlihatkan dengan membandingkan kedua hasil piramida.
