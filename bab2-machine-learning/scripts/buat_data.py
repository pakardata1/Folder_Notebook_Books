"""Membangkitkan data simulasi 1.000 mahasiswa (data/data_mahasiswa_1000.csv).

Data ini rekaan, bukan data mahasiswa sungguhan. Pola yang ditanamkan:
IPK dan kehadiran yang rendah, serta bekerja paruh waktu, menaikkan risiko
terlambat lulus. Seed 42 membuat hasilnya selalu sama.
"""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000
df = pd.DataFrame({
    "ipk_sem1": np.clip(rng.normal(3.0, 0.45, n), 1.5, 4.0).round(2),
    "kehadiran": np.clip(rng.normal(82, 10, n), 40, 100).round(0),
    "sks": rng.integers(15, 25, n),
    "bekerja": rng.choice(["Ya", "Tidak"], n, p=[0.3, 0.7]),
    "jalur_masuk": rng.choice(["SNBP", "SNBT", "Mandiri"], n),
})
skor = (-1.8 * (df["ipk_sem1"] - 3.0) - 0.06 * (df["kehadiran"] - 82)
        + 0.8 * (df["bekerja"] == "Ya") - 0.05 * (df["sks"] - 20)
        + rng.normal(0, 0.8, n))
df["terlambat"] = (skor > 0.6).astype(int)
df["kehadiran"] = df["kehadiran"].astype(int)
df.insert(0, "id_mahasiswa", [f"M{i:04d}" for i in range(1, n + 1)])

keluar = Path(__file__).resolve().parents[1] / "data" / "data_mahasiswa_1000.csv"
df.to_csv(keluar, index=False)
print(df.shape, "| proporsi terlambat:", df["terlambat"].mean())
