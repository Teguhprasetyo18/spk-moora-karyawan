# SPK Pemilihan Karyawan Terbaik - Metode MOORA

Aplikasi Sistem Pendukung Keputusan untuk perangkingan karyawan menggunakan metode MOORA dan Streamlit.

## Deskripsi
Sistem Pendukung Keputusan (SPK) Karyawan Terbaik merupakan aplikasi berbasis web yang digunakan untuk membantu proses penilaian dan pemeringkatan karyawan menggunakan metode Multi-Objective Optimization on the Basis of Ratio Analysis (MOORA).

Aplikasi ini dikembangkan untuk menghasilkan perhitungan yang lebih objektif, terstruktur, dan transparan dalam menentukan karyawan terbaik berdasarkan beberapa kriteria penilaian.
Demo Aplikasi

https://spk-moora-karyawan.streamlit.app/

## Kriteria dan bobot awal

| Kode | Kriteria | Bobot | Atribut |
|---|---|---:|---|
| C1 | Kedisiplinan | 0.25 | Benefit |
| C2 | Kinerja Kerja | 0.30 | Benefit |
| C3 | Tanggung Jawab | 0.20 | Benefit |
| C4 | Kerja Sama | 0.15 | Benefit |
| C5 | Ketidakhadiran | 0.10 | Cost |

Total bobot = 1.00. C1-C4 dinilai pada skala 1-100. C5 berisi jumlah hari tidak hadir pada periode penilaian.
## Metode MOORA

Tahapan perhitungan metode MOORA:
1.Menentukan alternatif dan kriteria.
2.Menentukan bobot setiap kriteria.
3.Melakukan normalisasi matriks keputusan.
4.Menghitung nilai optimasi berdasarkan kriteria benefit dan cost.
5.Mengurutkan nilai akhir untuk menentukan peringkat karyawan.

## Fitur Aplikasi

1. Login Admin.
2. Pengelolaan data karyawan.
3. Input nilai berdasarkan kriteria.
4. Perhitungan menggunakan metode MOORA.
5. Hasil perankingan karyawan.
6. Visualisasi hasil perhitungan.
7. Import dan ekspor data CSV.
8. Logout Admin.

## Teknologi yang Digunakan

1. Python
2. Streamlit
3. Pandas
4. NumPy
5. GitHub
6. Streamlit Community Cloud

## Struktur Proyek
1. app.py — program utama dan antarmuka aplikasi.
2. moora.py — fungsi perhitungan metode MOORA.
3. requirements.txt — daftar kebutuhan library Python.
4. README.md — dokumentasi proyek.
5. notebook/ — notebook perhitungan MOORA.
6. data/ — data contoh karyawan.

## Menjalankan aplikasi di komputer

1. Instal Python.
2. Buka terminal pada folder proyek.
3. Buat dan aktifkan virtual environment (opsional tetapi disarankan).
4. Jalankan:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi akan terbuka di browser, biasanya pada `http://localhost:8501`.

## Menguji perhitungan di Google Colab

1. Unggah `notebook/perhitungan_moora.ipynb` ke Google Colab.
2. Jalankan semua sel dari atas ke bawah.
3. Notebook menggunakan data contoh dan menyediakan opsi mengunggah CSV.
4. Periksa matriks keputusan, normalisasi, normalisasi terbobot, nilai optimasi, dan ranking.

## Mengunggah ke GitHub

1. Buat repository baru bernama `spk-moora-karyawan`.
2. Unggah `app.py`, `moora.py`, `requirements.txt`, folder `data`, folder `notebook`, dan `README.md`.
3. Pastikan `app.py` berada di root repository.

## Deploy dengan Streamlit Community Cloud

1. Masuk ke Streamlit Community Cloud menggunakan akun GitHub.
2. Pilih **Create app**.
3. Pilih repository `spk-moora-karyawan`, branch `main`, dan file utama `app.py`.
4. Pilih **Deploy**.

## Catatan metodologi

Normalisasi MOORA menggunakan pembagi akar jumlah kuadrat pada setiap kolom. Nilai optimasi dihitung dengan menjumlahkan nilai normalisasi terbobot untuk kriteria benefit lalu mengurangkan jumlah nilai normalisasi terbobot untuk kriteria cost. Nilai optimasi tertinggi mendapat peringkat pertama.

Data Andi, Budi, Citra, Dedi, dan Eka di dalam proyek ini hanyalah data simulasi untuk menguji program, bukan hasil penilaian karyawan nyata.

## Penutup

Aplikasi ini diharapkan dapat membantu proses pengambilan keputusan dalam menentukan karyawan terbaik dengan menggunakan metode MOORA secara sistematis dan terkomputerisasi.
