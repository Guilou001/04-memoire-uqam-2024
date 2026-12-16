"""Vérifie les dates des prix et le contenu de deux séries macro du mémoire.

Les données locales de data/raw_data/ sont nécessaires. Aucun modèle n'est ajusté.
Les concordances portent sur les données du mois de la prise de position. Elles ne
mesurent ni l'usage de la variable par chaque modèle ni son effet sur le rendement.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from mlrp.config import COUNTRIES, RAW_DIR, RESULTS_DIR, RunSpec
from mlrp.data import build_dataset, read_macro
from mlrp.models import split_index
from mlrp.portfolio import rebalance_positions


def audit(country: str) -> dict:
    spec = RunSpec(country=country, period="2008-2024")
    files = COUNTRIES[country]
    ds = build_dataset(country, spec.max_date)
    macro = read_macro(RAW_DIR / files["macro"], files["macro_kind"])
    feature = "TSX_CLO" if country == "canada" else "S&P 500"
    if feature not in ds.exog_monthly:
        raise ValueError(f"{feature} absente des séries retenues par le modèle.")
    if not ds.returns_monthly.index.equals(ds.exog_monthly.index):
        raise ValueError(f"{country} / les dates des variables et des rendements diffèrent.")

    train_size = split_index(ds.returns_monthly, spec.cutoff)
    dates = ds.returns_monthly.index[train_size:]
    expected = pd.date_range("2008-01-01", "2024-01-01", freq="MS")
    if not dates.equals(expected):
        raise ValueError(f"{country} / il faut une observation par mois de janvier 2008 à janvier 2024.")

    days = ds.prices_daily.index
    pos, rows = rebalance_positions(dates, days, "next_trading_day")
    months = dates[rows]
    if not months.equals(expected[:-1]) or not days[pos].to_period("M").equals(months.to_period("M")):
        raise ValueError(f"{country} / calendrier de rééquilibrage incomplet.")
    # Le prix mensuel utilise la dernière séance au plus tard le 1er. Le portefeuille
    # utilise la première séance à compter du 1er. Les deux peuvent différer.
    previous = days.searchsorted(months, side="right") - 1
    if (previous < 0).any():
        raise ValueError(f"{country} / prix manquants avant la première date de test.")

    index = ds.benchmark_daily.iloc[:, 0].loc["2007-12":"2023-12"]
    if not index.index.equals(days[(days >= "2007-12-01") & (days < "2024-01-01")]):
        raise ValueError(f"{country} / les calendriers de l'indice et des actions diffèrent.")
    if not np.isfinite(index).all() or (index <= 0).any():
        raise ValueError(f"{country} / clôtures de l'indice manquantes ou invalides.")
    if country == "canada":
        reference = np.log(index.resample("MS").last()).diff()
        quantity = "rendement logarithmique mensuel du S&P/TSX composite en fraction"
        tolerance = 5e-10
    else:
        reference = index.resample("MS").mean()
        quantity = "moyenne mensuelle des clôtures du S&P 500 en points d’indice"
        tolerance = 0.005
    error = (ds.exog_monthly.loc[months, feature] - reference.reindex(months)).abs()
    if not np.isfinite(error).all():
        raise ValueError(f"{country} / série mensuelle ou indice incomplet.")

    retained = ds.exog_monthly.shape[1]
    return {
        "pays": country,
        "variable": feature,
        "comparaison": quantity,
        "tolerance_absolue": tolerance,
        "mois_dans_la_tolerance": int((error <= tolerance).sum()),
        "ecart_absolu_max": float(error.max()),
        "dates_prevision": len(dates),
        "mois_reequilibres": len(months),
        "mois_prix_et_reequilibrage_a_dates_distinctes": int((pos != previous).sum()),
        "derniere_seance": days[-1].date(),
        "series_macro_brutes": macro.shape[1],
        "series_macro_retenues": retained,
        "series_ecartees_uniquement_apres_la_fin_du_test": macro.loc[:spec.max_date].dropna(axis=1).shape[1] - retained,
        "rendements_manquants_actifs_entrainement_initial": int(ds.returns_monthly.iloc[:train_size].isna().sum().sum()),
    }


def main() -> None:
    try:
        table = pd.DataFrame(audit(country) for country in ("canada", "usa"))
    except FileNotFoundError as exc:
        raise SystemExit(f"Fichier manquant / {exc.filename}. Voir data/raw_data/README.md.") from exc
    path = RESULTS_DIR / "tables" / "information_dates.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(path, index=False, float_format="%.10g")
    print(table.to_string(index=False))


if __name__ == "__main__":
    main()
