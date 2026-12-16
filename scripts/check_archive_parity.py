"""Compare les CSV publiés, sans données brutes, cache de prédictions ni réentraînement.

Exécution avec uv run python scripts/check_archive_parity.py

Pour la période de 2008 à 2024, compare chaque rendement quotidien américain de l'archive au mode
`as_published` de la v2. AdaBoost n'a pas de série archivée en CSV. Le Canada
change d'univers entre les versions et n'entre donc pas dans cette comparaison.

Dans les deux pays, vérifie si les classifieurs de l'archive utilisent le signe
(achats de la classe 1, ventes de la classe 0, à poids égaux) dans les trois
dossiers. Compare aussi leurs prévisions, poids et rendements entre dossiers.
Un écart de rendement est un résultat. Une date absente, un axe différent ou
une valeur non finie interrompent le contrôle avant l'écriture du tableau.
"""

from pathlib import Path

import numpy as np
import pandas as pd

RESULTS = Path(__file__).resolve().parents[1] / "results"
SIGNALS = {"top10": "Top 10", "top20": "Top 20", "positive": "Rendements positifs"}
REGRESSORS = ("ridge_regressor", "xgboost_regressor", "extra_trees_regressor")
CLASSIFIERS = (
    "logistic_regression_classifier",
    "xgboost_classifier",
    "hist_gradient_boosting_classifier",
    "extra_trees_classifier",
)
MONTHS = pd.date_range("2008-01-01", "2024-01-01", freq="MS")
RETURN_TOL = 1e-8  # rendements quotidiens en fraction, écart absolu
WEIGHT_TOL = 1e-12


def read(path: Path, dates: pd.Index | None = None, columns: pd.Index | None = None) -> pd.DataFrame:
    frame = pd.read_csv(path, index_col=0)
    frame.index = pd.to_datetime(frame.index, format="%Y-%m-%d")
    if frame.empty or frame.index.hasnans or not frame.index.is_unique or not frame.index.is_monotonic_increasing:
        raise ValueError(f"Calendrier vide, invalide, répété ou désordonné dans {path}")
    if dates is not None and not dates.equals(frame.index):
        raise ValueError(f"Dates différentes dans {path}")
    if columns is not None and not columns.equals(frame.columns):
        raise ValueError(f"Colonnes différentes dans {path}")
    if not np.isfinite(frame.to_numpy(dtype=float)).all():
        raise ValueError(f"Valeur non finie dans {path}")
    return frame


def sign_error(predictions: pd.DataFrame, buys: pd.DataFrame, sells: pd.DataFrame) -> float:
    """Reconstitue chaque jambe indépendamment du code de portefeuille, y compris les jambes vides."""
    if not predictions.isin([0, 1]).all().all():
        raise ValueError("Prévision de classe différente de 0 ou 1")
    errors = []
    for label, weights in [(1, buys), (0, sells)]:
        selected = predictions.eq(label)
        expected = selected.div(selected.sum(axis=1).clip(lower=1), axis=0)
        errors.append((expected - weights).abs().to_numpy().max())
    return float(max(errors))


def compare_country(country: str) -> list[dict]:
    archive = RESULTS / "archive_2024" / country / "2008-01 à 2024-01"
    returns_v2 = RESULTS / "v2" / "returns" / country / "2008-2024"
    # Le portefeuille équipondéré donne un calendrier indépendant des séries à comparer.
    daily = read(archive / "Top 10" / "equally_weighted_strategy_returns.csv.gz").loc["2008":].index
    tickers = read(archive / "Top 10" / "ridge_regressor_y_pred.csv.gz", MONTHS).columns
    models = REGRESSORS + CLASSIFIERS if country == "usa" else CLASSIFIERS
    rows = []
    for model in models:
        reference = None
        identical = True
        model_rows = []
        for signal, folder in SIGNALS.items():
            base = archive / folder
            old = read(base / f"{model}_strategy_returns.csv.gz", daily, pd.Index(["Portfolio_Returns"]))
            row = {"pays": country, "modele": model, "dossier": folder, "seances": len(daily)}
            if country == "usa":
                new = read(returns_v2 / f"{model}_{signal}_as_published.csv.gz", daily, old.columns)
                diff = (new - old).abs().to_numpy()
                row.update(
                    jours_ecart_sup_1e_8=int((diff > RETURN_TOL).sum()),
                    ecart_max=float(diff.max()),
                    valeur_finale_archive=float((1 + old.iloc[:, 0]).prod()),
                    valeur_finale_v2_as_published=float((1 + new.iloc[:, 0]).prod()),
                )
            if model in CLASSIFIERS:
                pred = read(base / f"{model}_y_pred.csv.gz", MONTHS, tickers)
                buys = read(base / f"{model}_long_weights.csv.gz", MONTHS, tickers)
                sells = read(base / f"{model}_short_weights.csv.gz", MONTHS, tickers)
                frames = (pred, buys, sells, old)
                if reference is None:
                    reference = frames
                identical &= all(a.equals(b) for a, b in zip(reference, frames, strict=True))
                error = sign_error(pred, buys, sells)
                n_buys, n_sells = buys.ne(0).sum(axis=1), sells.ne(0).sum(axis=1)
                row.update(
                    dates_de_poids=len(pred),
                    achats_premiere_date=int(n_buys.iloc[0]),
                    ventes_premiere_date=int(n_sells.iloc[0]),
                    dates_10_achats_10_ventes=int((n_buys.eq(10) & n_sells.eq(10)).sum()),
                    dates_20_achats_20_ventes=int((n_buys.eq(20) & n_sells.eq(20)).sum()),
                    poids_selon_le_signe=error <= WEIGHT_TOL,
                    ecart_max_poids_signe=error,
                )
            model_rows.append(row)
        if model in CLASSIFIERS:
            for row in model_rows:
                row["trois_dossiers_identiques"] = identical
        rows.extend(model_rows)
    return rows


def main() -> None:
    table = pd.DataFrame(compare_country("usa") + compare_country("canada")).convert_dtypes()
    out = RESULTS / "v2" / "tables" / "archive_parity.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(out, index=False, float_format="%.12g")

    us = table[table.pays == "usa"]
    matches = us.jours_ecart_sup_1e_8.eq(0).sum()
    print(f"États-Unis, {us.seances.iloc[0]} séances. {matches}/{len(us)} séries concordent à {RETURN_TOL:g} près.")
    classifiers = table[table.modele.isin(CLASSIFIERS)]
    checks = classifiers.groupby(["pays", "modele"])[["poids_selon_le_signe", "trois_dossiers_identiques"]].all()
    print("Classifieurs de l'archive, par pays et par modèle")
    print(checks.to_string())
    print(out)


if __name__ == "__main__":
    main()
