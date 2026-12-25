"""Peramalan volume sampah harian TPA dengan Prophet + regresor cuaca dan hari libur."""
from pathlib import Path
import numpy as np
import pandas as pd
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    df = pd.read_csv(ROOT / "data/daily_tonnage.csv", parse_dates=["date"])
    return df.rename(columns={"date": "ds", "tonnage": "y"})


def fit_forecast(horizon=30, verbose=False):
    df = load_data().sort_values("ds")
    train, test = df.iloc[:-60], df.iloc[-60:]

    def make_model():
        m = Prophet(weekly_seasonality=True, yearly_seasonality=True, daily_seasonality=False,
                    seasonality_mode="additive", changepoint_prior_scale=0.08)
        m.add_regressor("rainfall"); m.add_regressor("holiday")
        return m

    m = make_model(); m.fit(train)
    pred_test = m.predict(test[["ds", "rainfall", "holiday"]])
    mae = float(mean_absolute_error(test["y"], pred_test["yhat"]))
    rmse = float(mean_squared_error(test["y"], pred_test["yhat"]) ** 0.5)
    mape = float(np.mean(np.abs((test["y"].to_numpy() - pred_test["yhat"].to_numpy()) / test["y"].to_numpy())) * 100)
    # model final dilatih pada seluruh data
    full = make_model(); full.fit(df)
    future = full.make_future_dataframe(periods=horizon)
    future["rainfall"] = df["rainfall"].tail(30).mean()
    future["holiday"] = 0
    fc = full.predict(future).tail(horizon)[["ds", "yhat", "yhat_lower", "yhat_upper"]]
    return {"metrics": {"mae": round(mae, 2), "rmse": round(rmse, 2), "mape_pct": round(mape, 2)},
            "history": df, "forecast": fc, "model": full}


if __name__ == "__main__":
    res = fit_forecast(verbose=False)
    print("metrik holdout 60 hari:", res["metrics"])
    print(res["forecast"].round(1).to_string(index=False))
