"""Contrôles hors ligne des fichiers publiés. Aucune donnée de marché externe."""

from itertools import product

import numpy as np
import pandas as pd
import pytest

from mlrp.config import COUNTRIES, LONG_SHORT_MODES, PERIODS, RESULTS_DIR, SIGNALS, THESIS_MODELS
from mlrp.portfolio import strategy_returns


def test_daily_series_reconcile_to_published_metrics():
    """Recalcule les sept statistiques à partir des rendements, indépendamment de mlrp.metrics."""
    metrics = pd.read_csv(RESULTS_DIR / "metrics.csv")
    base = metrics.query("fee == 0 and tuning == 'bayes50'")
    keys = ["country", "period", "model", "signal", "mode"]
    expected = set(product(COUNTRIES, PERIODS, THESIS_MODELS, SIGNALS, LONG_SHORT_MODES))
    assert not base.duplicated(keys).any()
    assert set(base[keys].itertuples(index=False, name=None)) == expected
    for row in base.itertuples():
        folder = RESULTS_DIR / "returns" / row.country / row.period
        path = folder / f"{row.model}_{row.signal}_{row.mode}.csv.gz"
        series = pd.read_csv(path, index_col=0, parse_dates=True)["Portfolio_Returns"]
        assert series.index.is_monotonic_increasing and series.index.is_unique, path
        r = series.to_numpy()
        assert np.isfinite(r).all() and (r > -1).all(), path
        years = (series.index[-1] - series.index[0]).days / 365.25
        wealth = np.cumsum(np.log1p(r))
        annual_sd = np.std(r, ddof=1) * np.sqrt(252)
        downside = np.linalg.norm(r[r < 0]) * np.sqrt(252 / len(r))
        observed = [
            np.expm1(wealth[-1]),
            np.expm1(wealth[-1] / years),
            np.mean(r) * 252 / annual_sd,
            annual_sd,
            np.expm1(np.min(wealth - np.maximum.accumulate(wealth))),
            np.mean(r) * 252 / downside,
            r[r > 0].sum() / -r[r < 0].sum(),
        ]
        published = [row.Cumulative_Returns, row.CAGR, row.Sharpe, row.Volatility,
                     row.Max_Drawdown, row.Sortino, row.Omega_Ratio]
        np.testing.assert_allclose(observed, published, atol=1e-9, rtol=0, err_msg=str(path))


def test_rank_control_uses_the_same_portfolios():
    """Le contrôle des ex æquo doit partir des séries de référence du dépôt."""
    metrics = pd.read_csv(RESULTS_DIR / "metrics.csv")
    base = metrics.query(
        "period == '2008-2024' and signal == 'top10' and mode == 'corrected' and fee == 0 and tuning == 'bayes50'"
    )
    audit = pd.read_csv(RESULTS_DIR / "tables" / "rank_order.csv")
    joined = base.merge(audit, on=["country", "model"], validate="one_to_one", how="outer")
    np.testing.assert_allclose(joined.CAGR * 100, joined.cagr_pct, atol=1e-8, rtol=0, equal_nan=False)
    assert (joined.n_months == 16 * 12).all()
    unambiguous = joined.query("either_cutoff_tied == 0")
    assert not unambiguous.empty
    np.testing.assert_allclose(unambiguous.cagr_pct, unambiguous.reversed_cagr_pct, atol=1e-8, rtol=0)


def test_short_price_increase_costs_money_after_the_trade():
    """Le signal du samedi prend effet le lundi à la clôture. Le mardi, 2 % moins 5 % donne −3 %."""
    dates = pd.to_datetime(["2008-02-28", "2008-02-29", "2008-03-03", "2008-03-04"])
    prices = pd.DataFrame({"A": [88, 90, 100, 102], "B": [78, 80, 100, 105]}, index=dates)
    buy = pd.DataFrame({"A": [1.0], "B": [0.0]}, index=pd.to_datetime(["2008-03-01"]))
    sell = 1.0 - buy
    result = strategy_returns(buy, sell, prices, mode="corrected")
    assert result.returns.index.equals(dates[2:])
    assert result.returns.tolist() == pytest.approx([0.0, -0.03])
