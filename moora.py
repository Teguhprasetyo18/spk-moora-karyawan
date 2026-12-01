import pandas as pd
import numpy as np

DEFAULT_CRITERIA = [
    {"column": "Kedisiplinan", "name": "Kedisiplinan", "weight": 0.25, "type": "benefit"},
    {"column": "Kinerja Kerja", "name": "Kinerja Kerja", "weight": 0.30, "type": "benefit"},
    {"column": "Tanggung Jawab", "name": "Tanggung Jawab", "weight": 0.20, "type": "benefit"},
    {"column": "Kerja Sama", "name": "Kerja Sama", "weight": 0.15, "type": "benefit"},
    {"column": "Ketidakhadiran", "name": "Ketidakhadiran", "weight": 0.10, "type": "cost"},
]

def sample_data():
    return pd.DataFrame([
        ["Andi", 90, 88, 92, 85, 1],
        ["Budi", 85, 95, 88, 90, 2],
        ["Citra", 92, 90, 95, 92, 0],
        ["Dedi", 80, 84, 85, 88, 3],
        ["Eka", 88, 87, 90, 86, 1],
    ], columns=[
        "Nama Karyawan", "Kedisiplinan", "Kinerja Kerja",
        "Tanggung Jawab", "Kerja Sama", "Ketidakhadiran"
    ])

def calculate_moora(data: pd.DataFrame):
    required = ["Nama Karyawan"] + [c["column"] for c in DEFAULT_CRITERIA]
    missing = [col for col in required if col not in data.columns]
    if missing:
        raise ValueError("Kolom wajib tidak ditemukan: " + ", ".join(missing))
    if data.empty:
        raise ValueError("Masukkan minimal satu data karyawan.")
    if data["Nama Karyawan"].isna().any() or (data["Nama Karyawan"].astype(str).str.strip() == "").any():
        raise ValueError("Nama karyawan tidak boleh kosong.")

    matrix = data[[c["column"] for c in DEFAULT_CRITERIA]].apply(pd.to_numeric, errors="coerce")
    if matrix.isna().any().any():
        raise ValueError("Semua nilai kriteria harus berupa angka dan tidak boleh kosong.")
    if (matrix < 0).any().any():
        raise ValueError("Nilai kriteria tidak boleh negatif.")
    # Skala C1-C4 1..100; C5 jumlah hari absen 0 atau lebih.
    for col in ["Kedisiplinan", "Kinerja Kerja", "Tanggung Jawab", "Kerja Sama"]:
        if not matrix[col].between(1, 100).all():
            raise ValueError(f"{col} harus berada pada rentang 1 sampai 100.")
    if (matrix["Ketidakhadiran"] < 0).any():
        raise ValueError("Ketidakhadiran tidak boleh negatif.")

    denom = np.sqrt((matrix ** 2).sum(axis=0))
    if (denom == 0).any():
        zero_cols = denom[denom == 0].index.tolist()
        raise ValueError("Tidak dapat menormalisasi kolom yang seluruh nilainya nol: " + ", ".join(zero_cols))

    normalized = matrix / denom
    weights = pd.Series({c["column"]: c["weight"] for c in DEFAULT_CRITERIA})
    weighted = normalized * weights

    benefit_cols = [c["column"] for c in DEFAULT_CRITERIA if c["type"] == "benefit"]
    cost_cols = [c["column"] for c in DEFAULT_CRITERIA if c["type"] == "cost"]
    benefit_sum = weighted[benefit_cols].sum(axis=1)
    cost_sum = weighted[cost_cols].sum(axis=1)
    scores = benefit_sum - cost_sum

    ranking = pd.DataFrame({
        "Nama Karyawan": data["Nama Karyawan"].astype(str).values,
        "Nilai Benefit": benefit_sum.values,
        "Nilai Cost": cost_sum.values,
        "Nilai MOORA": scores.values,
    }).sort_values("Nilai MOORA", ascending=False).reset_index(drop=True)
    ranking.insert(0, "Peringkat", range(1, len(ranking) + 1))

    normalized.index = data["Nama Karyawan"].astype(str)
    weighted.index = data["Nama Karyawan"].astype(str)
    normalized.index.name = "Nama Karyawan"
    weighted.index.name = "Nama Karyawan"
    return ranking, normalized, weighted
