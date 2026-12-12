# Deklarasi penggunaan AI

| Bagian | Keterangan |
|---|---|
| Alat | ChatGPT, Codex berbasis GPT-6 |
| Tujuan | Membantu implementasi, pengujian, pemahaman metode dan penataan presentasi |
| Prompt utama (ringkasan) | Saya meminta panduan untuk menyiapkan dataset serta bantuan menyusun kode eksperimen dan slide presentasi. |
| Kontribusi | Seluruh draf awal matting.py, demo.py, run_all.py, prepare_crops.py, test_matting.py, konfigurasi dan dokumentasi awal termasuk hipotesis, serta draf slide 1–14 dan penyesuaian skenario robot humanoid untuk 50 foto utama dan pembuatan checklist |
| Perubahan mahasiswa | Belum tercatat. Lengkapi dengan perubahan nyata, alasan dan pengujian sebelum dikumpulkan. |

## Contoh koreksi saat pengembangan

Versi awal fungsi run pada run_all.py memaksa semua foto kolase menjadi
320 × 240. Pemeriksaan kode menunjukkan gambar dengan rasio selain 4:3
akan terdistorsi. Asisten menggantinya dengan ImageOps.pad agar
proporsi tetap terjaga. Perubahan ini dilakukan oleh asisten. Verifikasi
sendiri dengan foto yang tidak berasio 4:3 dan catat hasil pemeriksaan
serta koreksi yang kamu lakukan sendiri.

Foto, anotasi personal, jawaban responden, analisis kasus gagal dan
perbandingan hipotesis dengan hasil belum tersedia. Analisis tersebut
harus ditulis sendiri oleh mahasiswa.
