"""Teste si les prévisions américaines de la v2 dépendent des classes futures.

On fige les réglages publiés de HistGradientBoosting, sans relancer Optuna. On
rejoue l'ajustement final sur tout l'échantillon que skforecast 0.13.0 effectue
avec return_best=True, puis son véritable backtest. Seules les classes fournies
à ce premier ajustement changent. Le backtest reçoit toujours les mêmes données.

Une prévision passée qui change dans ce test révèle un transfert d'information
par l'état de l'estimateur. Le contrôle sans warm_start isole ce mécanisme. Il
ne corrige ni le choix des réglages ni le calendrier des séries macroéconomiques.
"""

from __future__ import annotations

import json

import numpy as np
import pandas as pd
from skforecast.model_selection_multiseries import backtesting_forecaster_multiseries

from mlrp.config import RESULTS_DIR, RunSpec, load_model_space
from mlrp.data import binarize, build_dataset
from mlrp.models import make_forecaster, split_index
from mlrp.portfolio import build_weights, strategy_returns

SPEC = RunSpec(country="usa", period="2008-2024", model="hist_gradient_boosting_classifier", signal="top10")
# La première ligne de tuning_results.parquet de ce modèle retient les retards 1 à 12.
# On vérifie les rendements quotidiens obtenus contre la série publiée sans exiger le cache.
LAGS = 12


def published_params() -> dict:
    metrics = pd.read_csv(RESULTS_DIR / "metrics.csv")
    rows = metrics.loc[
        (metrics.country == SPEC.country) & (metrics.period == SPEC.period) & (metrics.model == SPEC.model)
        & (metrics.signal == SPEC.signal) & (metrics["mode"] == "corrected") & (metrics.fee == 0)
        & (metrics.tuning == "bayes50"), "best_params"
    ]
    params = json.loads(rows.item())
    if params.get("warm_start") is not True:
        raise ValueError("Les réglages américains publiés ont changé. Ce contrôle concerne la v2 avec warm_start.")
    return {**load_model_space(SPEC.model)[0], **params}


def predict_prefix(
    series: pd.DataFrame, exog: pd.DataFrame, params: dict, months: int, invert_from: str | None = None
) -> tuple[pd.DataFrame, int]:
    train_size = split_index(series, SPEC.cutoff)
    forecaster = make_forecaster(SPEC.model, params, LAGS)
    full = series.copy()
    if invert_from:
        if pd.Timestamp(invert_from) != series.index[train_size + months]:
            raise ValueError("L'inversion doit commencer après le dernier mois contrôlé.")
        full.loc[invert_from:] = 1 - full.loc[invert_from:]
    # Dernier ajustement de _bayesian_search_optuna_multiseries, avec les paramètres déjà fixés.
    forecaster.fit(series=full, exog=exog, store_in_sample_residuals=True, suppress_warnings=True)
    initial_iterations = int(forecaster.regressor.n_iter_)
    # Même procédure que mlrp.models.predict. Seuls les plis postérieurs au contrôle
    # sont omis. La métrique descriptive n'intervient plus dans le choix du modèle.
    _, predictions = backtesting_forecaster_multiseries(
        forecaster=forecaster, series=series, exog=exog, initial_train_size=train_size,
        steps=1, refit=True, fixed_train_size=False, metric="mean_squared_error",
        skip_folds=list(range(months, len(series) - train_size)), n_jobs=1, show_progress=False,
        suppress_warnings=True,
    )
    if not predictions.index.equals(series.index[train_size:train_size + months]) or predictions.isna().any().any():
        raise ValueError("Dates ou prévisions incomplètes.")
    return predictions, initial_iterations


def verify_reference(predictions: pd.DataFrame, prices: pd.DataFrame) -> None:
    end = predictions.index[-1] + pd.offsets.MonthEnd()
    weights = build_weights(predictions, SPEC.signal, SPEC.family)
    replay = strategy_returns(*weights, prices.loc[:end], mode="corrected").returns
    path = RESULTS_DIR / "returns" / SPEC.country / SPEC.period / f"{SPEC.model}_{SPEC.signal}_corrected.csv.gz"
    published = pd.read_csv(path, index_col=0, parse_dates=True).iloc[:, 0].loc[:end]
    if not replay.index.equals(published.index) or not np.allclose(replay, published, rtol=0, atol=1e-12):
        raise ValueError("Le portefeuille de référence ne reproduit pas les rendements publiés. Vérifier les données.")


def compare(reference: pd.DataFrame, modified: pd.DataFrame, warm: bool, initial: int, altered: int) -> dict:
    reference = reference.loc[modified.index]
    long, short = build_weights(reference, SPEC.signal, SPEC.family)
    long_alt, short_alt = build_weights(modified, SPEC.signal, SPEC.family)
    changes = reference.ne(modified)
    return {
        "warm_start": warm,
        "premier_mois_inverse": (modified.index[-1] + pd.offsets.MonthBegin()).date(),
        "premiere_prevision": modified.index[0].date(),
        "derniere_prevision": modified.index[-1].date(),
        "iterations_avant_backtest": initial,
        "iterations_avant_backtest_apres_inversion": altered,
        "classes_comparees": changes.size,
        "classes_modifiees": int(changes.sum().sum()),
        "mois_compares": len(changes),
        "mois_avec_changement_de_classe": int(changes.any(axis=1).sum()),
        "mois_avec_changement_de_portefeuille": int((long.ne(long_alt) | short.ne(short_alt)).any(axis=1).sum()),
        "achats_remplaces": int(long.gt(long_alt).sum().sum()),
        "ventes_a_decouvert_remplacees": int(short.gt(short_alt).sum().sum()),
    }


def audit() -> pd.DataFrame:
    ds = build_dataset(SPEC.country, SPEC.max_date)
    series = binarize(ds.returns_monthly)
    exog = ds.exog_monthly
    params = published_params()
    rows = []
    for warm in (True, False):
        settings = {**params, "warm_start": warm}
        # Le contrôle négatif se limite au premier mois. Sans réutilisation des arbres,
        # chaque mois impose de réestimer le modèle entier.
        windows = [(1, "2008-02-01"), (144, "2020-01-01")] if warm else [(1, "2008-02-01")]
        baseline, initial = predict_prefix(series, exog, settings, windows[-1][0])
        if warm:
            verify_reference(baseline, ds.prices_daily)
        for months, cutoff in windows:
            changed, altered = predict_prefix(series, exog, settings, months, cutoff)
            result = compare(baseline, changed, warm, initial, altered)
            if not warm and result["classes_modifiees"]:
                raise ValueError("Le contrôle négatif sans warm_start dépend lui aussi du futur.")
            rows.append(result)
    return pd.DataFrame(rows)


def main() -> None:
    try:
        table = audit()
    except FileNotFoundError as exc:
        raise SystemExit(f"Fichier manquant / {exc.filename}. Voir data/raw_data/README.md et results/v2/.") from exc
    path = RESULTS_DIR / "tables" / "warm_start.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(path, index=False)
    print(table.to_string(index=False))


if __name__ == "__main__":
    main()
