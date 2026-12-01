"""Economic analysis helpers (Section 4.3.4 of the manuscript).

- OLS with HC3 heteroskedasticity-robust standard errors (manual implementation,
  no statsmodels dependency).
- Leave-one-scenic-spot-out cross-validation returning per-spot predictions
  (enables matched paired RMSE comparison and paired bootstrap between two
  sentiment-score sources).
Usage:  python economic_regression.py <data.csv>
  data.csv must contain: tourist_volume_2024_thousand, sentiment_score_2024
  and any control columns to include.
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

def ols_hc3(y, X):
    X1 = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(X1, y, rcond=None)
    resid = y - X1 @ beta
    XtX_inv = np.linalg.inv(X1.T @ X1)
    meat = X1.T @ ((resid ** 2)[:, None] * X1)
    h = np.sum(X1 * (X1 @ XtX_inv), axis=1)
    meat = X1.T @ (((resid / (1 - h)) ** 2)[:, None] * X1)   # HC3
    cov = XtX_inv @ meat @ XtX_inv
    se = np.sqrt(np.diag(cov))
    t = beta / se
    p = 2 * (1 - stats.t.cdf(np.abs(t), len(y) - X1.shape[1]))
    return beta, se, p

def loo_predictions(y, X):
    X1 = np.column_stack([np.ones(len(X)), X])
    preds = np.zeros(len(y))
    for i in range(len(y)):
        m = np.ones(len(y), bool); m[i] = False
        beta, *_ = np.linalg.lstsq(X1[m], y[m], rcond=None)
        preds[i] = X1[i] @ beta
    return preds

if __name__ == "__main__":
    df = pd.read_csv(sys.argv[1])
    y = df["tourist_volume_2024_thousand"].to_numpy(float)
    controls = [c for c in df.columns
                if c not in ("spot_id", "tourist_volume_2024_thousand", "income_data_type")]
    X = df[controls].to_numpy(float)
    X = (X - X.mean(0)) / X.std(0)                    # standardize continuous variables
    beta, se, p = ols_hc3(y, X)
    names = ["intercept"] + controls
    for n, b, s, pv in zip(names, beta, se, p):
        print(f"{n:32s} beta={b:+.3f}  se(HC3)={s:.3f}  p={pv:.4f}")
    pred = loo_predictions(y, X)
    rmse = np.sqrt(np.mean((y - pred) ** 2))
    print(f"\nLeave-one-scenic-spot-out RMSE: {rmse:.2f} (ten thousand)")
