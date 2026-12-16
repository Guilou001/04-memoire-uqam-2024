"""Isole les effets du signe, de la dérive et du calendrier sur Ridge aux États-Unis.

Les poids mensuels restent ceux de 2024. Les deux extrémités du calcul doivent
retrouver les séries quotidiennes publiées. Aucun modèle n'est réestimé.
"""

from pathlib import Path

import numpy as np
import pandas as pd

from mlrp.config import COUNTRIES, RAW_DIR, RESULTS_DIR
from mlrp.data import read_prices
from mlrp.metrics import cagr
from mlrp.portfolio import drifted_weights, rebalance_positions

ARCHIVE = RESULTS_DIR.parent / "archive_2024" / "usa" / "2008-01 à 2024-01" / "Top 10"


def read(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, index_col=0, parse_dates=True)


def main() -> None:
    buys = read(ARCHIVE / "ridge_regressor_long_weights.csv.gz")
    sales = read(ARCHIVE / "ridge_regressor_short_weights.csv.gz")
    prices = read_prices(RAW_DIR / COUNTRIES["usa"]["prices"])
    daily = prices.loc[:"2024-01-01"].ffill().pct_change(fill_method=None).iloc[1:]
    if not (buys.columns.equals(sales.columns) and buys.columns.equals(daily.columns)
            and buys.index.equals(sales.index)):
        raise ValueError("Les poids et les prix ne portent pas sur les mêmes titres ou les mêmes dates.")
    if not np.isfinite(daily.loc[buys.index[0]:].to_numpy()).all():
        raise ValueError("Rendement quotidien manquant sur la période de test.")

    rows = []
    for sign, drift, calendar in [(1, -1, "legacy"), (-1, -1, "legacy"), (-1, 1, "legacy"), (-1, 1, "next_trading_day")]:
        left = drifted_weights(buys, daily, drift, calendar)
        right = drifted_weights(sales, daily, drift, calendar)
        weights = left + sign * right
        returns = (weights.shift() * daily.loc[weights.index]).sum(axis=1)
        positions, _ = rebalance_positions(buys.index, returns.index, calendar)
        if sign == 1 or calendar == "next_trading_day":
            path = (ARCHIVE / "ridge_regressor_strategy_returns.csv.gz" if sign == 1 else
                    RESULTS_DIR / "returns/usa/2008-2024/ridge_regressor_top10_corrected.csv.gz")
            expected = read(path).iloc[:, 0]
            pd.testing.assert_series_equal(returns, expected, check_names=False, check_freq=False, rtol=0, atol=1e-10)
        rows.append({"signe_ventes": sign, "derive": "1+r" if drift == 1 else "1-r",
                     "calendrier": calendar, "prises_de_position": len(positions),
                     "seances": len(returns), "tcac_pct": 100 * cagr(returns)})
    table = pd.DataFrame(rows)
    dest = RESULTS_DIR / "tables" / "ridge_returns.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(dest, index=False, float_format="%.8f")
    print(table.to_string(index=False))


if __name__ == "__main__":
    main()
