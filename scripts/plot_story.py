"""Graphiques du récit. Le jeu de cartes est fictif, les simulations viennent des CSV publiés."""

from __future__ import annotations

import matplotlib
import numpy as np
import pandas as pd
from matplotlib.patches import Arc, Circle, Ellipse, FancyBboxPatch, Polygon

from mlrp.config import COUNTRY_LABELS, RESULTS_DIR

matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402

OUT = RESULTS_DIR / "figures" / "recit"
TABLES = RESULTS_DIR / "tables"
INK, SOFT, GRID = "#142E45", "#455F70", "#CADBE4"
BLUE, CYAN, ICE = "#006798", "#69CBE3", "#E4F4FA"
RUST, GOLD, SAND = "#AD421A", "#FFD17B", "#FFF0DE"
PAPER = "#F7FAFC"
START, ROCKET, PLANET = 10, 12, 15  # Nombre de billes dans l'exemple imaginé pour le récit.


def canvas(height):
    """Coordonnées en points depuis le coin supérieur gauche."""
    fig = plt.figure(figsize=(1100 / 72, height / 72), facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 1100), ylim=(height, 0))
    ax.set_axis_off()
    return ax


def save(ax, name):
    OUT.mkdir(exist_ok=True, parents=True)
    ax.figure.savefig(OUT / f"{name}.png", dpi=144)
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


def circle(ax, x, y, r, color):
    ax.add_patch(Circle((x, y), r, fc=color, lw=0))


def marble(ax, x, y, r, dark, light):
    circle(ax, x, y, r, dark)
    circle(ax, x - r * 0.14, y - r * 0.18, r * 0.72, light)
    circle(ax, x - r * 0.31, y - r * 0.4, r * 0.24, "white")


def card(ax, x, y, rocket):
    """Deux pictogrammes originaux pour suivre chaque carte d'un graphique à l'autre."""
    dark, light = (BLUE, CYAN) if rocket else (RUST, GOLD)
    box(ax, x - 52, y - 55, 110, 123, GRID)
    box(ax, x - 55, y - 60, 110, 123, dark)
    box(ax, x - 49, y - 54, 98, 111, INK, 8)
    for dx, dy, r in [(-34, -34, 4), (34, 32, 5), (32, -36, 2), (-39, 18, 2), (-13, 41, 2), (12, -42, 2)]:
        for angle in (0, 90):
            ax.add_patch(Ellipse((x + dx, y + dy), r * 0.7, r * 2.7, angle=angle, fc="white", lw=0))
    if rocket:

        def shape(coords, color):
            ax.add_patch(Polygon(np.array(coords) + [x, y], fc=color, lw=0))

        shape([(-28, 10), (-8, 27), (-39, 41)], "#FF9761")
        shape([(-24, 14), (-14, 24), (-32, 34)], GOLD)
        shape([(-24, 8), (-38, 8), (-26, -5), (-10, -8), (9, 11), (7, 27), (-5, 39), (-6, 24)], light)
        shape([(-26, 9), (-17, -7), (2, -26), (28, -33), (24, -9), (6, 12), (-10, 25)], "white")
        shape([(2, -26), (28, -33), (24, -9)], "#FF9761")
        circle(ax, 3 + x, y - 5, 9, dark)
        circle(ax, 3 + x, y - 5, 5, light)
    else:
        ax.add_patch(Ellipse((x, y), 91, 22, angle=-24, fill=False, ec="white", lw=4))
        circle(ax, x, y, 28, "#E77C43")
        circle(ax, x - 4, y - 4, 23, light)
        ax.add_patch(Arc((x, y), 91, 22, angle=-24, theta1=0, theta2=180, ec="white", lw=4))
        circle(ax, x - 12, y - 13, 5, "#FFE6B4")


def cards():
    ax = canvas(408)
    label(ax, 288, 42, "Aujourd’hui", 25, bold=True)
    label(ax, 628, 42, "Un mois plus tard", 25, bold=True)
    for y, name, total, rocket in [(150, "Fusée", ROCKET, True), (311, "Planète", PLANET, False)]:
        dark, light = (BLUE, CYAN) if rocket else (RUST, GOLD)
        box(ax, 18, y - 74, 1064, 148, "white", 18)
        card(ax, 92, y, rocket)
        label(ax, 167, y, name, 23, dark, bold=True)
        for x, count in [(288, START), (628, total)]:
            label(ax, x, y - 23, f"{count} billes", 25, bold=True)
            for j in range(count):
                marble(ax, x + 10 + j * 26 + (j // 5) * 9, y + 23, 10, dark, light)
        label(ax, 580, y, "→", 35, SOFT, align="center")
    save(ax, "cartes")


def missing_marbles():
    ax = canvas(284)
    gap = PLANET - ROCKET
    label(ax, 35, 41, f"Il manque {gap} billes pour rendre la carte Planète", 30, bold=True)
    for y, name, n, dark, light in [(119, "Tu as", ROCKET, BLUE, CYAN), (213, "Il faut", PLANET, RUST, GOLD)]:
        label(ax, 36, y, f"{name} {n} billes", 23, dark, bold=True)
        for j in range(PLANET):
            x = 303 + j * 50 + (j // 5) * 20
            if j < n:
                marble(ax, x, y, 18, dark, light)
            else:
                ax.add_patch(Circle((x, y), 18, fill=False, edgecolor=RUST, lw=2.5, linestyle="--"))
    save(ax, "billes")


def universe_size():
    # Les titres sont des places dans le classement, pas des symboles boursiers.
    scores = pd.read_csv(TABLES / "prediction_scores.csv")
    dates = pd.read_csv(TABLES / "information_dates.csv")
    counts = scores.merge(dates, left_on="country", right_on="pays")
    sizes = (counts.n_predictions / counts.dates_prevision).unique()
    if sizes.tolist() != [50]:
        raise ValueError("Le dessin suppose un classement de cinquante actions.")
    return int(sizes[0])


def baskets():
    ax = canvas(294)
    label(ax, 34, 40, f"Que fait le programme avec les {universe_size()} actions ?", 29, bold=True)
    for left, cols, title, dark, bg in [
        (25, 5, "10 à acheter", BLUE, ICE),
        (267, 15, "30 de côté", SOFT, "#E6EDF2"),
        (837, 5, "10 à vendre", RUST, SAND),
    ]:
        width = 238 if cols == 5 else 566
        box(ax, left, 80, width, 189, "white")
        center = left + width / 2
        label(ax, center, 117, title, 23, dark, bold=True, align="center")
        for j in range(cols * 2):
            x = center + (j % cols - (cols - 1) / 2) * 35
            y = 175 + 51 * (j // cols)
            box(ax, x - 13, y - 19, 26, 38, dark, 4)
            circle(ax, x, y, 5, bg)
    save(ax, "classement")


def timeline():
    ca = pd.read_csv(TABLES / "information_dates.csv").set_index("pays").loc["canada"]
    n = int(ca.mois_dans_la_tolerance)
    ax = canvas(350)
    label(
        ax,
        33,
        41,
        f"Le programme voit la fin du mois à l’avance, {n} mois sur {int(ca.mois_reequilibres)}",
        26,
        bold=True,
    )
    steps = [
        ("31 déc.", "2007", "Décembre se termine", "Le résultat visé\nest déjà connu."),
        ("2 janv.", "2008", "Jour du choix", "Le portefeuille\nachète et vend."),
        ("3 janv.", "2008", "Premier résultat", "Les gains et pertes\ncommencent ici."),
        ("31 janv.", "2008", "Fin du mois", "On connaît enfin\nle bilan de janvier."),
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


def ties():
    """Les deux cartes ont la même prévision. Le programme achète la première."""
    ax = canvas(321)
    for i, (buy, sell) in enumerate([(ROCKET, PLANET), (PLANET, ROCKET)]):
        left = 18 + i * 540
        box(ax, left, 16, 524, 288, "white", 18)
        label(ax, left + 262, 57, "Fusée en premier" if i == 0 else "Planète en premier", 25, bold=True, align="center")
        card(ax, left + 108, 153, i == 0)
        card(ax, left + 306, 153, i != 0)
        label(ax, left + 207, 153, "−", 35, align="center")
        label(ax, left + 390, 153, "=", 28, align="center")
        label(
            ax,
            left + 454,
            153,
            f"{buy - sell:+d}".replace("-", "−"),
            38,
            BLUE if buy > sell else RUST,
            bold=True,
            align="center",
        )
        label(ax, left + 262, 259, f"{buy} billes reçues, {sell} dépensées", 21, align="center")
    save(ax, "egalite")


def number(value):
    return f"{value:,.2f}".replace(",", " ").replace(".", ",").replace("-", "−")


def ridge():
    data = pd.read_csv(TABLES / "ridge_capital.csv", parse_dates=["date"]).set_index("date")
    start, end = data.index[[0, -1]]
    ax = canvas(496)
    label(ax, 33, 40, f"Que deviennent {data.addition_usd.iloc[0]:.0f} $ US avec les mêmes actions ?", 29, bold=True)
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
        ("addition_usd", RUST, "Avec l’addition"),
        ("soustraction_usd", BLUE, "Avec la soustraction"),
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
    label(ax, 34, 41, f"Choisir dix titres de chaque côté ou acheter les {universe_size()} actions ?", 28, bold=True)
    label(ax, 35, 81, f"Rendement annuel composé avant frais, de {dates.min().year} à {dates.max().year}", 21, SOFT)
    width = 453 / data[["CAGR", "ew_CAGR"]].max().max()
    for i, (country, sub) in enumerate(data.groupby("country")):
        y = 147 + 138 * i
        label(ax, 35, y + 27, COUNTRY_LABELS[country], 23, bold=True)
        for j, (text, val, color) in enumerate(
            [("Meilleur top 10", sub.CAGR.max(), BLUE), ("Les 50 actions", sub.ew_CAGR.unique().item(), SOFT)]
        ):
            line = y + 53 * j
            label(ax, 226, line, text, 21, color)
            box(ax, 434, line - 15, width * val, 30, color, 4)
            label(ax, 450 + width * val, line, f"{number(100 * val)} %", 22, color, bold=True)
    save(ax, "comparaison")


if __name__ == "__main__":
    cards()
    missing_marbles()
    baskets()
    timeline()
    ridge()
    ties()
    benchmark()
