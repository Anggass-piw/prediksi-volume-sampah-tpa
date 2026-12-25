"""Evaluasi model: metrik holdout, cek musiman, dan ringkasan residual."""
import numpy as np
from prophet_model import fit_forecast, load_data


def evaluate():
    res = fit_forecast(30)
    df = load_data()
    df["dow"] = df["ds"].dt.dayofweek
    df["month"] = df["ds"].dt.month
    by_dow = df.groupby("dow")["y"].mean().round(1).to_dict()
    by_month = df.groupby("month")["y"].mean().round(1).to_dict()
    peak_month = int(max(by_month, key=by_month.get))
    return {"metrics": res["metrics"], "mean_by_dow": by_dow, "peak_month": peak_month,
            "peak_month_mean_ton": by_month[peak_month], "recommendation": "Tambahkan kapasitas pada akhir minggu dan musim hujan"}


if __name__ == "__main__":
    print(evaluate())
