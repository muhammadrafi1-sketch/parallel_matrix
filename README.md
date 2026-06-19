# Parallel Matrix Multiplication

Repository ini berisi implementasi perkalian matriks menggunakan pemrosesan paralel (`multiprocessing`) di Python. Program ini membandingkan kinerja komputasi perkalian matriks secara sekuensial dengan paralel, serta menghitung *speedup* dan *efficiency* yang diperoleh.

## Struktur Proyek

* `parallel_matrix.py` - Script Python utama yang melakukan perkalian matriks 300x300 secara sekuensial dan paralel.

## Cara Menjalankan

1. Pastikan Anda memiliki Python 3 terinstal di sistem Anda.
2. Jalankan perintah berikut di terminal:

```bash
python parallel_matrix.py
```

## Hasil Analisis Kinerja (Contoh)

```text
==================================================
     KOMPUTASI PARALEL - PERKALIAN MATRIKS        
     NRP: 152024126 (NRP Genap)                      
==================================================
Menggenerasi matriks acak berukuran 300x300...

[SEKUENSIAL] Memulai perkalian matriks...
[SEKUENSIAL] Selesai dalam: 6.6845 detik

[PARALEL] Memulai perkalian matriks dengan 2 Core...
[PARALEL] Selesai dalam: 4.7938 detik

Verifikasi Hasil: COCOK (SAMA PERSIS)

---------------- Analisis Kinerja ----------------
Waktu Sekuensial : 6.6845 detik
Waktu Paralel    : 4.7938 detik
Speedup          : 1.39x
Efisiensi        : 69.72%
==================================================
```
