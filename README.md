# SPK Pemilihan Karyawan Terbaik - Metode MOORA

Aplikasi Sistem Pendukung Keputusan untuk perangkingan karyawan menggunakan metode MOORA dan Streamlit.

## Kriteria dan bobot awal

| Kode | Kriteria | Bobot | Atribut |
|---|---|---:|---|
| C1 | Kedisiplinan | 0.25 | Benefit |
| C2 | Kinerja Kerja | 0.30 | Benefit |
| C3 | Tanggung Jawab | 0.20 | Benefit |
| C4 | Kerja Sama | 0.15 | Benefit |
| C5 | Ketidakhadiran | 0.10 | Cost |

Total bobot = 1.00. C1-C4 dinilai pada skala 1-100. C5 berisi jumlah hari tidak hadir pada periode penilaian.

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
