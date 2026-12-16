"""Le choix des titres dépend-il de l’ordre des colonnes en cas d’égalité ?

On conserve les prédictions et les prix. Seul l’ordre de départage des ex æquo
change. Les deux portefeuilles appliquent le mode corrigé, sans frais. Le signal
de signe sert à compter les mois où tous les titres sont du même côté.

Exécution depuis la racine avec les données et les caches de la réplication
    uv run python scripts/check_rank_order.py
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from mlrp.config import RESULTS_DIR, THESIS_MODELS, RunSpec
from mlrp.data import Dataset, build_dataset
from mlrp.metrics import cagr
from mlrp.portfolio import build_weights, rebalance_positions, strategy_returns
from mlrp.runner import load_cached

PERIOD = "2008-2024"
EXPECTED_DATES = pd.date_range("2008-01-01", "2024-01-01", freq="MS")


def predictions(spec: RunSpec, data: Dataset) -> pd.DataFrame:
    """Vérifie le cache et conserve les seuls mois où la position peut s’ouvrir."""
    cached = load_cached(spec.prediction_key(), expected_fingerprint=data.fingerprint())
    if cached is None:
        raise ValueError(f"{spec.label()} / cache absent ou incompatible avec les données brutes.")
    scores = cached.y_pred
    prices = data.prices_daily
    if not scores.index.equals(EXPECTED_DATES):
        raise ValueError(f"{spec.label()} / les 193 dates de prévision attendues sont introuvables.")
    if not (scores.columns.equals(prices.columns) and scores.columns.is_unique and len(scores.columns) == 50):
        raise ValueError(f"{spec.label()} / les 50 titres doivent correspondre aux prix, dans le même ordre.")
    if not np.isfinite(scores.to_numpy()).all():
        raise ValueError(f"{spec.label()} / prédictions manquantes ou non finies.")
    _, rows = rebalance_positions(scores.index, prices.index[1:], "next_trading_day")
    if not scores.index[rows].equals(EXPECTED_DATES[:-1]):
        raise ValueError(f"{spec.label()} / 192 rééquilibrages attendus de janvier 2008 à décembre 2023.")
    return scores.iloc[rows]


def verify_returns(spec: RunSpec, signal: str, actual: pd.Series) -> None:
    """Compare les dates et les rendements quotidiens aux séries du dépôt."""
    folder = RESULTS_DIR / "returns" / spec.country / spec.period
    path = folder / f"{spec.model}_{signal}_corrected.csv.gz"
    reference = pd.read_csv(path, index_col=0, parse_dates=True)["Portfolio_Returns"]
    if not actual.index.equals(reference.index):
        raise ValueError(f"{path} / les dates de rendement diffèrent.")
    error = np.max(np.abs(actual.to_numpy() - reference.to_numpy()))
    if not np.isfinite(error) or error > 1e-8:
        raise ValueError(f"{path} / écart absolu maximal de {error:.3g}, tolérance de 1e-8.")


def audit_model(spec: RunSpec, data: Dataset) -> dict:
    """Mesure les égalités aux deux seuils et rejoue le top 10 dans les deux ordres."""
    scores = predictions(spec, data)
    ordered = np.sort(scores.to_numpy(), axis=1)
    # Une égalité entre le 10e et le 11e titre change la sélection.
    long_tie = ordered[:, -10] == ordered[:, -11]
    short_tie = ordered[:, 9] == ordered[:, 10]

    def portfolio(pred: pd.DataFrame, signal: str) -> pd.Series:
        long, short = build_weights(pred, signal, spec.family)
        return strategy_returns(long, short, data.prices_daily, mode="corrected", fee=0.0).returns

    original = portfolio(scores, "top10")
    verify_returns(spec, "top10", original)
    reversed_order = portfolio(scores.iloc[:, ::-1], "top10")
    base_cagr, reversed_cagr = cagr(original), cagr(reversed_order)
    if not np.isfinite(reversed_order).all() or not np.isfinite([base_cagr, reversed_cagr]).all():
        raise ValueError(f"{spec.label()} / taux de croissance annuel composé indéfini.")

    verify_returns(spec, "positive", portfolio(scores, "positive"))
    long, short = build_weights(scores, "positive", spec.family)
    return {
        "country": spec.country,
        "model": spec.model,
        "n_months": len(scores),
        "all_tied": int((ordered[:, 0] == ordered[:, -1]).sum()),
        "long_cutoff_tied": int(long_tie.sum()),
        "short_cutoff_tied": int(short_tie.sum()),
        "either_cutoff_tied": int((long_tie | short_tie).sum()),
        "cagr_pct": 100 * base_cagr,
        "reversed_cagr_pct": 100 * reversed_cagr,
        "positive_long_only": int((long > 0).all(axis=1).sum()),
        "positive_short_only": int((short > 0).all(axis=1).sum()),
    }


def main() -> None:
    rows = []
    for country in ("usa", "canada"):
        data = build_dataset(country, RunSpec(country=country, period=PERIOD).max_date)
        prices = data.prices_daily.loc[EXPECTED_DATES[0]:]
        if not prices.index.is_unique or not prices.index.is_monotonic_increasing:
            raise ValueError(f"{country} / vérifier les dates des cours quotidiens.")
        if not np.isfinite(prices.to_numpy()).all() or (prices <= 0).any().any():
            raise ValueError(f"{country} / les cours doivent être complets, finis et positifs.")
        for model in THESIS_MODELS:
            rows.append(audit_model(RunSpec(country=country, period=PERIOD, model=model), data))

    table = pd.DataFrame(rows)
    path = RESULTS_DIR / "tables" / "rank_order.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(path, index=False, float_format="%.8f")
    print(table.to_string(index=False))
    print(f"\n{2 * len(rows)} séries quotidiennes vérifiées. Tableau enregistré dans {path}.")


if __name__ == "__main__":
    main()
