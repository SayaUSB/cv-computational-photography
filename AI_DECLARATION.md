# Deklarasi penggunaan AI

| Bagian | Keterangan |
|---|---|
| Alat | ChatGPT, Codex berbasis GPT-6 |
| Tujuan | Membantu implementasi, pengujian, pemahaman metode dan penataan presentasi |
| Prompt utama (ringkasan) | Saya meminta panduan pengambilan foto, penilaian kualitas dataset, serta bantuan menyusun kode eksperimen dan slide presentasi. |
| Kontribusi | Seluruh draf awal matting.py, demo.py, run_all.py, prepare_crops.py, test_matting.py, konfigurasi dan dokumentasi awal termasuk hipotesis, serta draf slide 1–14 dan penyesuaian skenario robot humanoid untuk 50 foto utama dan pembuatan checklist. Bantuan lanjutan mencakup penataan foto rumah tangga, draf trimap, pemilihan crop, penyelarasan posisi, penyesuaian kode dan dokumentasi, serta uji pratinjau. |
| Perubahan mahasiswa | Saya mengganti skenario robot di laboratorium dengan objek yang bisa saya foto di rumah pada malam hari. Saya memotret ulang dengan posisi kamera lebih stabil, menambahkan tanggal pada kertas NRP, dan menyediakan berkas asli agar metadata EXIF tetap tersedia. |

## Pemeriksaan dan koreksi

AI sempat memperkirakan bahwa tambahan 13 berkas akan menghasilkan 13 pasangan lengkap. Saat foto dicocokkan secara visual berdasarkan objek, latar, dan keberadaan kertas NRP, ternyata hanya 11 pasangan yang lengkap. Tiga foto di depan karton hanya memiliki versi dengan kertas, sedangkan foto acuan botol merah tidak memiliki pendamping. Seleksi berbantuan AI menggunakan 11 pasangan yang dapat dicocokkan dan menyisihkan empat berkas lainnya.

Pemeriksaan metadata pada 20 salinan WhatsApp tidak menemukan EXIF. Pada 26 foto pengganti, waktu pemotretan dapat dibaca dari EXIF. Sebanyak 11 pasangan foto utama dan pendamping dipilih untuk dokumentasi.
