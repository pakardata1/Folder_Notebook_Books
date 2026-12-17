# Bab 2 Machine Learning: Kode dan Data Pendamping

Repositori ini berisi kode, data, dan hasil untuk **Bab 2. Machine Learning: Pembelajaran Mesin untuk Analisis Data** (Bakti Siregar) dalam buku *AI 5.0: Kecerdasan Buatan, Inovasi, dan Masyarakat Masa Depan*.

Setiap tabel hasil di bab dapat dihasilkan ulang dengan menjalankan notebook di folder `notebooks/`. Semua proses acak memakai *seed* tetap, sehingga angka yang diperoleh sama dengan angka di buku.

## Isi repositori

```
bab2-machine-learning/
├── data/
│   └── data_mahasiswa_1000.csv          # data simulasi 1.000 mahasiswa
├── scripts/
│   └── buat_data.py                     # membangkitkan ulang data
├── notebooks/
│   ├── 01_supervised_learning.ipynb     # Subbab E: Tabel 2.2 dan 2.3
│   ├── 02_unsupervised_learning.ipynb   # Subbab F: Tabel 2.4 dan 2.5
│   └── 03_reinforcement_learning.ipynb  # Subbab G: Tabel 2.6 dan 2.7
├── hasil/
│   ├── tabel/                           # tabel hasil (CSV)
│   └── gambar/                          # grafik hasil (PNG)
├── requirements.txt
└── README.md
```

## Kaitan dengan isi bab

| Notebook | Subbab | Isi | Tabel di buku |
|---|---|---|---|
| `01_supervised_learning.ipynb` | E | Membandingkan 8 model klasifikasi: regresi logistik, Naive Bayes, k-NN, SVM, pohon keputusan, *random forest*, *gradient boosting*, MLP | Tabel 2.2, Tabel 2.3 |
| `02_unsupervised_learning.ipynb` | F | Membandingkan k-Means, hierarkis, DBSCAN, GMM; profil klaster; deteksi anomali | Tabel 2.4, Tabel 2.5 |
| `03_reinforcement_learning.ipynb` | G | *Bandit* (acak, ε-greedy, UCB1, Thompson Sampling); Q-learning dan SARSA untuk irigasi | Tabel 2.6, Tabel 2.7 |

Notebook 01 dan 02 juga memuat jawaban Latihan 1, 2, dan 3.

## Ringkasan hasil

| Jenis | Metrik utama | Model terbaik |
|---|---|---|
| *Supervised* | F1 validasi silang (↑) | Regresi logistik, 0,759 |
| *Unsupervised* | Silhouette (↑) | DBSCAN, 0,304 (2 klaster, 35 titik derau) |
| *Reinforcement* | Regret (↓) | Thompson Sampling, 19,9 |

## Cara menjalankan

### Di Google Colab

Buka notebook di Colab, lalu jalankan semua sel. Jika berkas `data/` tidak ditemukan, notebook otomatis membaca data dari GitHub.

### Di komputer sendiri

```bash
git clone <URL-repositori-ini>
cd bab2-machine-learning
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/
```

Jalankan notebook dari dalam folder `notebooks/` agar jalur `../data` dan `../hasil` terbaca dengan benar.

## Data

`data/data_mahasiswa_1000.csv` adalah **data simulasi**, bukan data mahasiswa sungguhan. Data dibangkitkan oleh `scripts/buat_data.py` dengan *seed* 42. Data yang sama juga tersedia di <https://github.com/pakardata1/dataset/blob/master/data_mahasiswa_1000.csv>.

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_mahasiswa` | Teks | Kode unik mahasiswa (M0001 sampai M1000) |
| `ipk_sem1` | Numerik | Indeks prestasi semester 1 (1,50 sampai 4,00) |
| `kehadiran` | Numerik | Persentase kehadiran kuliah (40 sampai 100) |
| `sks` | Numerik | Jumlah SKS yang diambil (15 sampai 24) |
| `bekerja` | Kategorik | Status bekerja paruh waktu (Ya atau Tidak) |
| `jalur_masuk` | Kategorik | Jalur penerimaan (SNBP, SNBT, atau Mandiri) |
| `terlambat` | Label | 1 = terlambat lulus, 0 = tepat waktu (42,5% bernilai 1) |

Simulasi *reinforcement learning* (program pendampingan dan irigasi) juga rekaan dan dibuat langsung di dalam notebook 03.

## Versi pustaka

Hasil di buku diperoleh dengan Python 3.13, scikit-learn 1.9.1, pandas 3.0.5, NumPy 2.5.3, dan Matplotlib 3.11.2. Versi lain mungkin menghasilkan angka yang sedikit berbeda pada digit terakhir.

## Sitasi

Siregar, B. (2026). Machine learning: Pembelajaran mesin untuk analisis data. Dalam *AI 5.0: Kecerdasan Buatan, Inovasi, dan Masyarakat Masa Depan* (Bab 2). CV. Nulis Hemat Indonesia.
