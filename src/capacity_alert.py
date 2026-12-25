"""Peringatan kapasitas TPA berdasarkan proyeksi volume sampah."""
import json
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parents[1]


def assess_capacity(forecast_df, capacity_ton=180000.0, current_fill_ton=150000.0, threshold_days=30):
    remaining = capacity_ton - current_fill_ton
    fc = forecast_df.copy().reset_index(drop=True)
    fc["cumulative"] = fc["yhat"].cumsum()
    over = fc[fc["cumulative"] >= remaining]
    days_left = int(over.index[0]) + 1 if len(over) else None
    daily_avg = float(fc["yhat"].mean())
    level = "KRITIS" if days_left is not None and days_left <= threshold_days else ("WASPADA" if days_left is not None and days_left <= 90 else "AMAN")
    return {"sisa_kapasitas_ton": round(remaining, 1), "rata_rata_harian_ton": round(daily_avg, 1),
            "perkiraan_hari_penuh": days_left, "status": level,
            "rekomendasi": "Perluas TPA / tingkatkan daur ulang" if level == "KRITIS" else "Pantau mingguan" if level == "WASPADA" else "Operasi normal"}


if __name__ == "__main__":
    from prophet_model import fit_forecast
    fc = fit_forecast(60)["forecast"]
    print(assess_capacity(fc))
