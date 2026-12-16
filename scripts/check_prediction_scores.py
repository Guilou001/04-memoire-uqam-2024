"""Contrôle les R² de la période principale, à prévisions et cible historiques fixes.

Le R² moyen donne le même poids à chaque titre. Le R² groupé additionne
les erreurs quadratiques sur l'ensemble des titres avant de faire le rapport.
"""

import numpy as np
import pandas as pd

from mlrp.config import COUNTRIES, REGRESSORS, RESULTS_DIR, RunSpec
from mlrp.data import Dataset, build_dataset
from mlrp.metrics import r2_oos_by_level
from mlrp.runner import load_cached


def scores(spec: RunSpec, ds: Dataset, published: pd.Series) -> dict:
    cached = load_cached(spec.prediction_key(), expected_fingerprint=ds.fingerprint())
    if cached is None:
        raise ValueError(f"{spec.label()} / prévisions absentes ou périmées.")
    y = ds.returns_monthly
    train, test = y.iloc[:cached.train_size], y.iloc[cached.train_size:]
    pred = cached.y_pred
    if not (pred.index.equals(test.index) and pred.columns.equals(test.columns)
            and np.isfinite(pred).all().all() and np.isfinite(test).all().all()):
        raise ValueError("Panel de prévisions incomplet ou mal aligné.")

    # Les trois références utilisent uniquement des moyennes d'entraînement ou zéro.
    sse = (test - pred).pow(2).sum()
    by_stock = 1 - sse / (test - train.mean()).pow(2).sum()
    pooled = 1 - sse.sum() / (test - np.nanmean(train.to_numpy())).pow(2).to_numpy().sum()
    zero = 1 - sse.sum() / test.pow(2).to_numpy().sum()
    current = r2_oos_by_level(y, pred, train)
    np.testing.assert_allclose([by_stock.mean(), pooled], current[["average", "pooling"]], atol=1e-12, rtol=0)
    complete = by_stock[train.notna().all()]
    # Les tables antérieures au correctif des valeurs manquantes
    # excluaient les historiques incomplets et laissaient le R² groupé vide.
    if pd.isna(published.r2_oos_pooling):
        np.testing.assert_allclose(complete.mean(), published.r2_oos_average, atol=1e-12, rtol=0)
    else:
        np.testing.assert_allclose([by_stock.mean(), pooled], [published.r2_oos_average, published.r2_oos_pooling],
                                   atol=1e-12, rtol=0)
    tuning = cached.tuning_results["r_squared_modified__average"]
    return {
        "country": spec.country, "model": spec.model, "n_predictions": test.size,
        "n_complete_training_series": len(complete), "average_published": published.r2_oos_average,
        "pooled_published": published.r2_oos_pooling, "average_all": by_stock.mean(),
        "pooled_train_mean": pooled, "pooled_zero": zero, "tuning_first": tuning.iloc[0], "tuning_max": tuning.max(),
    }


def main() -> None:
    base = pd.read_csv(RESULTS_DIR / "metrics.csv").query(
        "period == '2008-2024' and mode == 'corrected' and signal == 'top10' and fee == 0 and tuning == 'bayes50'"
    ).set_index(["country", "model"], verify_integrity=True)
    rows = []
    for country in COUNTRIES:
        ds = build_dataset(country, RunSpec(country=country).max_date)
        for model in REGRESSORS:
            rows.append(scores(RunSpec(country=country, model=model), ds, base.loc[(country, model)]))
    table = pd.DataFrame(rows)
    dest = RESULTS_DIR / "tables" / "prediction_scores.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(dest, index=False, float_format="%.10g")
    print(table.round(5).to_string(index=False))


if __name__ == "__main__":
    main()
