"""Data loading and evaluation metrics shared by the notebooks."""

import numpy as np
import pandas as pd
from sklearn.metrics import r2_score

from . import config as C


def inv_logit(z):
    return 1.0 / (1.0 + np.exp(-np.asarray(z, dtype=float)))


def load_model_data():
    m = pd.read_csv(C.MODEL_CSV)
    folds = pd.read_csv(C.FOLDS_CSV)
    assert (m["row_id"].values == folds["row_id"].values).all()
    return m, folds


def concordance_index(y, pred, censored):
    """Harrell's C-index for right-censored targets (higher value = longer survival)."""
    y, pred, censored = map(np.asarray, (y, pred, censored))
    event = ~censored.astype(bool)
    comparable = (y[:, None] < y[None, :]) & event[:, None]
    concordant = (pred[:, None] < pred[None, :]) & comparable
    ties = (pred[:, None] == pred[None, :]) & comparable
    return (concordant.sum() + 0.5 * ties.sum()) / comparable.sum()


def score(y_logit, pred_logit, censored):
    """RMSE, MAE and R2 on uncensored rows, C-index on all rows (as in Tomsovic et al., 2026)."""
    y_logit, pred_logit, censored = map(np.asarray, (y_logit, pred_logit, censored))
    u = ~censored.astype(bool)
    r_obs, r_pred = inv_logit(y_logit[u]) * 100, inv_logit(pred_logit[u]) * 100
    return {
        "rmse_pct": float(np.sqrt(np.mean((r_pred - r_obs) ** 2))),
        "mae_pct": float(np.mean(np.abs(r_pred - r_obs))),
        "r2_logit": float(r2_score(y_logit[u], pred_logit[u])),
        "r2_pct": float(r2_score(r_obs, r_pred)),
        "c_index": float(concordance_index(y_logit, pred_logit, censored)),
        "n_scored": int(u.sum()),
    }
