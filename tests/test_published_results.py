"""Contrôles hors ligne des fichiers publiés. Aucune donnée de marché externe."""

from itertools import product

import numpy as np
import pandas as pd
import pytest
from PIL import Image

from mlrp.config import COUNTRIES, LONG_SHORT_MODES, PERIODS, RESULTS_DIR, SIGNALS, THESIS_MODELS
from mlrp.portfolio import strategy_returns


def test_thesis_figures_have_opaque_white_backgrounds():
    folder = RESULTS_DIR / "figures" / "memoire"
    for name in ("calendrier", "classification", "comparaison", "regression", "ridge", "signaux"):
        with Image.open(folder / f"{name}.png") as image:
            pixels = np.asarray(image.convert("RGBA"))
            assert (pixels[:, :, 3] == 255).all(), name
            white = (pixels[:, :, :3] == 255).all(axis=2)
            assert white.mean() > 0.5 and white[[0, -1], :].all() and white[:, [0, -1]].all(), name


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


def test_ridge_capital_matches_archive_and_annualized_returns():
    """Rapproche les clôtures mensuelles de l’archive quotidienne et vérifie les deux taux annuels."""
    archive = RESULTS_DIR.parent / "archive_2024/usa/2008-01 à 2024-01/Top 10/ridge_regressor_strategy_returns.csv.gz"
    daily = pd.read_csv(archive, index_col="Date", parse_dates=True)["Portfolio_Returns"]
    tables = RESULTS_DIR / "tables"
    capital = pd.read_csv(tables / "ridge_capital.csv", index_col="date", parse_dates=True)
    assert list(capital) == ["addition_usd", "soustraction_usd"]
    assert capital.iloc[0].eq(100).all() and (capital > 0).all().all()
    last_days = daily.index.to_series().resample("ME").max()
    assert capital.index.equals(daily.index[:1].append(pd.DatetimeIndex(last_days)))
    historical = 100 * np.exp(np.log1p(daily).cumsum())
    np.testing.assert_allclose(capital.addition_usd, historical.loc[capital.index], atol=1e-8, rtol=0)

    scenarios = pd.read_csv(tables / "ridge_returns.csv").query("derive == '1-r' and calendrier == 'legacy'")
    annual = scenarios.set_index("signe_ventes").loc[[1, -1], "tcac_pct"]
    years = (daily.index[-1] - daily.index[0]).days / 365.25
    rates = 100 * np.expm1(np.log(capital.iloc[-1] / 100) / years)
    np.testing.assert_allclose(rates, annual, atol=1e-8, rtol=0)
