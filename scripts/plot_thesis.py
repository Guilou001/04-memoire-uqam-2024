"""Résultats du mémoire et contrôles rétrospectifs à partir des archives publiées."""

from __future__ import annotations

import matplotlib
import pandas as pd
from matplotlib.patches import FancyBboxPatch

from mlrp.config import COUNTRY_LABELS, RESULTS_DIR

matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402

OUT = RESULTS_DIR / "figures" / "memoire"
TABLES = RESULTS_DIR / "tables"
INK, SOFT, GRID = "#142E45", "#455F70", "#CADBE4"
BLUE = "#006798"
RUST = "#AD421A"
PAPER = "#FFFFFF"


def canvas(height):
    """Coordonnées en points depuis le coin supérieur gauche."""
    fig = plt.figure(figsize=(1100 / 72, height / 72), facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 1100), ylim=(height, 0))
    ax.set_axis_off()
    return ax


def save(ax, name):
    OUT.mkdir(exist_ok=True, parents=True)
    ax.figure.savefig(OUT / f"{name}.png", dpi=144, facecolor=PAPER, transparent=False)
    plt.close(ax.figure)


def label(ax, x, y, text, size=21, color=INK, *, bold=False, align="left"):
    ax.text(
        x,
        y,
        text,
        ha=align,
        va="center",
        color=color,
        fontsize=size,
        fontfamily="DejaVu Sans",
        fontweight="bold" if bold else "normal",
        parse_math=False,
    )


def box(ax, x, y, w, h, color, radius=12):
    ax.add_patch(
        FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radius}", facecolor=color, linewidth=0)
    )


def universe_size():
    # Les titres sont des places dans le classement, pas des symboles boursiers.
    scores = pd.read_csv(TABLES / "prediction_scores.csv")
    dates = pd.read_csv(TABLES / "information_dates.csv")
    counts = scores.merge(dates, left_on="country", right_on="pays")
    sizes = (counts.n_predictions / counts.dates_prevision).unique()
    if sizes.tolist() != [50]:
        raise ValueError("Le dessin suppose un classement de cinquante actions.")
    return int(sizes[0])


def timeline():
    ca = pd.read_csv(TABLES / "information_dates.csv").set_index("pays").loc["canada"]
    n = int(ca.mois_dans_la_tolerance)
    ax = canvas(350)
    label(
        ax,
        33,
        41,
        f"Clôture du mois incluse avant sa publication ({n} mois sur {int(ca.mois_reequilibres)})",
        26,
        bold=True,
    )
    steps = [
        ("31 déc.", "2007", "Fin de la période", "Rendement visé\npar le modèle"),
        ("2 janv.", "2008", "Prise de position", "Achats et ventes\nà la clôture"),
        ("3 janv.", "2008", "Première variation", "Premier rendement\ndu portefeuille"),
        ("31 janv.", "2008", "Fin du mois", "Clôture du TSX\nenfin observable"),
    ]
    ax.plot([146, 953], [150, 150], lw=4, color=GRID, zorder=0)
    for i, (date, year, title, note) in enumerate(steps):
        x = 146 + 269 * i
        dark = [SOFT, BLUE, BLUE, RUST][i]
        box(ax, x - 98, 92, 196, 89, dark, 15)
        label(ax, x, 122, date, 25, "white", align="center", bold=True)
        label(ax, x, 156, year, 19, "white", align="center")
        label(ax, x, 219, title, 20, dark, align="center", bold=True)
        label(ax, x, 280, note, 20, align="center")
    save(ax, "calendrier")


def number(value):
    return f"{value:,.2f}".replace(",", " ").replace(".", ",").replace("-", "−")


def ridge():
    data = pd.read_csv(TABLES / "ridge_capital.csv", parse_dates=["date"]).set_index("date")
    start, end = data.index[[0, -1]]
    ax = canvas(496)
    label(
        ax,
        33,
        40,
        f"Effet du signe des ventes sur {data.addition_usd.iloc[0]:.0f} $ US de capital initial",
        29,
        bold=True,
    )
    label(ax, 34, 83, f"Ridge aux États-Unis, du {start:%d/%m/%Y} au {end:%d/%m/%Y}, avant frais", 21, SOFT)
    plot = ax.figure.add_axes([0.108, 0.135, 0.635, 0.60], facecolor=PAPER)
    plot.spines[:].set_visible(False)
    plot.set_axisbelow(True)
    plot.grid(axis="y", color=GRID, lw=1.2)
    plot.set_xlim(start, end)
    plot.set_ylim(0, data.max().max() * 1.08)
    plot.set_ylabel(f"Valeur en USD (100 USD le {start:%d/%m/%Y})", fontsize=15, color=SOFT, labelpad=8)
    plot.tick_params(length=0, labelcolor=SOFT, labelsize=16, pad=8)
    plot.yaxis.set_major_formatter(lambda x, _: f"{x:,.0f}".replace(",", " "))
    ticks = pd.DatetimeIndex([start, *pd.date_range(f"{start.year + 3}-01-01", end, freq="3YS")])
    plot.set_xticks(ticks, [str(d.year) for d in ticks])
    for key, color, desc in [
        ("addition_usd", RUST, "Calcul de 2024"),
        ("soustraction_usd", BLUE, "Signe corrigé"),
    ]:
        values = data[key]
        plot.plot(data.index, values, lw=3.4, color=color)
        plot.scatter(end, values.iloc[-1], color=color, s=62, clip_on=False)
        offset = 496 * (1 - 0.135 - 0.60 * values.iloc[-1] / plot.get_ylim()[1])
        label(ax, 842, offset - 14, desc, 19, color)
        label(ax, 842, offset + 18, f"{number(values.iloc[-1])} $ US", 24, color, bold=True)
    save(ax, "ridge")


def benchmark():
    dates = pd.read_csv(TABLES / "ridge_capital.csv", parse_dates=["date"]).date
    data = pd.read_csv(RESULTS_DIR / "metrics.csv").query(
        "period == '2008-2024' and signal == 'top10' and mode == 'corrected' and fee == 0 and tuning == 'bayes50'"
    )
    if len(data) != 16 or data.duplicated(["country", "model"]).any():
        raise ValueError("Un résultat attendu par modèle et par pays.")
    ax = canvas(392)
    label(ax, 34, 41, f"Dix achats et dix ventes ou achat des {universe_size()} actions", 28, bold=True)
    label(
        ax,
        35,
        81,
        f"Réplication de 2026, rendement annuel composé avant frais, de {dates.min().year} à {dates.max().year}",
        21,
        SOFT,
    )
    width = 453 / data[["CAGR", "ew_CAGR"]].max().max()
    for i, (country, sub) in enumerate(data.groupby("country")):
        y = 147 + 138 * i
        label(ax, 35, y + 27, COUNTRY_LABELS[country], 23, bold=True)
        for j, (text, val, color) in enumerate(
            [("Meilleur modèle", sub.CAGR.max(), BLUE), ("Équipondération", sub.ew_CAGR.unique().item(), SOFT)]
        ):
            line = y + 53 * j
            label(ax, 226, line, text, 21, color)
            box(ax, 434, line - 15, width * val, 30, color, 4)
            label(ax, 450 + width * val, line, f"{number(100 * val)} %", 22, color, bold=True)
    save(ax, "comparaison")


LABELS = {
    "extra_trees_classifier": "Extra Trees",
    "logistic_regression_classifier": "Régression\nlogistique",
    "hist_gradient_boosting_classifier": "Hist. Gradient\nBoosting",
    "xgboost_classifier": "XGBoost",
    "extra_trees_regressor": "Extra Trees",
    "ridge_regressor": "Ridge",
    "xgboost_regressor": "XGBoost",
}


def historical(classification):
    """Juxtapose les mesures d’erreur et le taux de croissance archivé, avec des axes distincts."""
    kind, rule = ("classification", "Rendements positifs") if classification else ("regression", "Top 10")
    metrics = pd.read_csv(RESULTS_DIR.parent / "tables" / f"tableau_4_{2 if classification else 1}_{kind}.csv")
    scores = pd.read_csv(TABLES / "thesis_tables.csv")
    data = scores.merge(
        metrics.loc[metrics.signal == rule],
        left_on=["pays", "modele"],
        right_on=["pays", "strategie"],
        validate="one_to_one",
    )
    key = "proportion_correcte_moyenne_par_titre" if classification else "r2_moyen_par_titre"
    if classification:
        data[key] *= 100
    n = data.modele.nunique()
    assert len(data) == n * 2
    ax = canvas(195 + n * 95)
    label(
        ax,
        31,
        39,
        f"{n} modèles de {kind.replace('regression', 'régression')} dans les archives de 2024",
        28,
        bold=True,
    )
    label(
        ax, 32, 84, "Canada et États-Unis, 2008 à 2023  ·  Rendements avant frais selon le calcul historique", 19, SOFT
    )
    for x, title in [
        (322, "Signes bien prévus" if classification else "R² moyen par titre"),
        (710, "Rendement annualisé"),
    ]:
        label(ax, x, 139, title, 22, bold=True)
    for j, (country, color) in enumerate([("canada", BLUE), ("usa", RUST)]):
        selected = data[data.pays == country].set_index("modele")
        for i, model in enumerate(sorted(selected.index)):
            y = 195 + i * 95 + j * 32
            if j == 0:
                label(ax, 32, y + 16, LABELS[model], 19, bold=True)
            label(ax, 210, y, "Canada" if not j else "É.-U.", 17, color, bold=True)
            for x, col in [(322, key), (710, "CAGR")]:
                value = float(selected.at[model, col])
                scale = 234 / data[col].abs().max()
                zero = x + 234 if col == key and not classification else x
                dx = scale * value
                box(ax, min(zero, zero + dx), y - 8, abs(dx), 16, color, 3)
                label(
                    ax,
                    x + 247,
                    y,
                    number(value) + (" %" if col == "CAGR" or classification else ""),
                    18,
                    color,
                    bold=True,
                )
    save(ax, kind)


def rules():
    """Effet du signal dans le calcul historique, à modèle et pays fixés."""
    archive = pd.read_csv(RESULTS_DIR.parent / "tables/tableau_4_1_regression.csv")
    selection = archive.loc[archive.strategie == "ridge_regressor"].pivot(index="signal", columns="pays", values="CAGR")
    ax = canvas(340)
    label(ax, 32, 42, f"Ridge selon les {len(selection)} règles de sélection du mémoire", 27, bold=True)
    label(ax, 32, 84, "Rendement annuel composé avant frais selon le calcul historique, 2008 à 2023", 19, SOFT)
    for j, (country, color) in enumerate([("canada", BLUE), ("usa", RUST)]):
        x = 291 + 410 * j
        label(ax, x, 137, COUNTRY_LABELS[country], 22, bold=True)
        for i, (rule, name) in enumerate(
            [
                ("Top 10", "Dix titres par groupe"),
                ("Top 20", "Vingt titres par groupe"),
                ("Rendements positifs", "Signe du rendement"),
            ]
        ):
            y = 190 + 53 * i
            val = selection.at[rule, country]
            if j == 0:
                label(ax, 31, y, name, 19, bold=True)
            dx = val * 247 / selection.max().max()
            box(ax, x, y - 12, dx, 24, color, 4)
            label(ax, x + dx + 12, y, number(val) + " %", 20, color, bold=True)
    save(ax, "signaux")


if __name__ == "__main__":
    rules()
    historical(False)
    historical(True)
    timeline()
    ridge()
    benchmark()
