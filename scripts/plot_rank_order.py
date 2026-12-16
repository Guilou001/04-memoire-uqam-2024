"""Compare le rendement du top 10 selon le traitement des ex æquo. Aucune donnée externe."""

import matplotlib
import numpy as np
import pandas as pd

from mlrp.config import COUNTRY_LABELS, RESULTS_DIR, THESIS_MODELS

matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402

INK, MUTED = "#142E45", "#455F70"
BLUE, RUST = "#006798", "#B24319"
NAMES = ["Ridge", "XGBoost", "AdaBoost", "Extra Trees", "Logistique", "XGBoost", "Hist. Gradient Boosting", "Extra Trees"]


def main() -> None:
    table = pd.read_csv(RESULTS_DIR / "tables" / "rank_order.csv")
    base = pd.read_csv(RESULTS_DIR / "metrics.csv").query(
        "mode == 'corrected' and period == '2008-2024' and signal == 'top10' and fee == 0 and tuning == 'bayes50'"
    )
    merged = table.merge(base, on=["country", "model"], how="outer", validate="one_to_one")
    np.testing.assert_allclose(merged.cagr_pct, merged.CAGR * 100, rtol=0, atol=1e-8, equal_nan=False)
    changes = (np.sign(merged.cagr_pct) != np.sign(merged.reversed_cagr_pct)).sum()
    example = base.iloc[0]
    path = RESULTS_DIR / "returns" / example.country / example.period / f"{example.model}_top10_corrected.csv.gz"
    days = pd.to_datetime(pd.read_csv(path)["Date"])
    fig, axes = plt.subplots(1, 2, figsize=(12, 6.5))
    fig.subplots_adjust(left=0.27, right=0.984, top=0.68, bottom=0.13, wspace=0.12)
    fig.text(0.028, 0.92, f"Le rendement change de signe dans {changes} cas sur {len(merged)}",
             color=INK, size=19, weight="bold")
    fig.text(0.029, 0.855, f"10 achats et 10 ventes à découvert par mois   /   {days.min().year} à {days.max().year}"
             "   /   Rendement annuel composé avant frais", color=MUTED, size=12)
    y = np.array([0, 1, 2, 3, 5, 6, 7, 8])
    for ax, country in zip(axes, ("canada", "usa"), strict=True):
        sub = merged.query("country == @country").set_index("model").loc[THESIS_MODELS]
        a, b = sub.cagr_pct, sub.reversed_cagr_pct
        ax.set_title(COUNTRY_LABELS[country], loc="center", color=INK, fontsize=14, weight="bold", pad=8)
        ax.set_ylim(8.6, -0.65)
        ax.set_xlim(-10.25, 10.25)
        ax.set_xticks([-8, -4, 0, 4, 8], ["−8 %", "−4 %", "0 %", "4 %", "8 %"])
        ax.tick_params(length=0, pad=8, labelcolor=MUTED, labelsize=10.5)
        ax.set_yticks([])
        ax.grid(axis="x", color="#E3EBF0", lw=1)
        ax.axvline(0, color="#869DA9", lw=1.15)
        ax.spines[:].set_visible(False)
        ax.hlines(y, a, b, lw=2.6, color="#B6C6CE", zorder=2)
        ax.scatter(a, y, s=90, c=BLUE, label="Ordre d’origine", zorder=4)
        ax.scatter(b, y, s=41, c=RUST, edgecolor="white", lw=0.9, marker="D", label="Ordre inversé", zorder=5)
        for pos, x, z in zip(y, a, b, strict=True):
            # Un seul chiffre lorsque les rendements coïncident.
            labels = [(x, BLUE, x >= z), (z, RUST, z > x)] if x != z else [(x, INK, x >= 0)]
            for value, color, right in labels:
                ax.annotate(f"{value:.2f}".replace(".", ",").replace("-", "−"), (value, pos),
                            xytext=(8 if right else -8, 0), textcoords="offset points",
                            color=color, ha="left" if right else "right", va="center", fontsize=10.5, weight="bold")
    labels = axes[0]
    for pos, name in zip(y, NAMES, strict=True):
        labels.text(-0.05, pos, name, ha="right", va="center", color=INK,
                    fontsize=11, transform=labels.get_yaxis_transform())
    for pos, name in [(-0.92, "RÉGRESSION"), (4, "CLASSIFICATION")]:
        labels.text(-0.05, pos, name, ha="right", va="center", color=MUTED, weight="bold",
                    fontsize=10, transform=labels.get_yaxis_transform())
    fig.legend(*labels.get_legend_handles_labels(), loc="center left", bbox_to_anchor=(0.014, 0.787),
               ncol=2, frameon=False, labelcolor=INK, fontsize=11.5, handletextpad=0.2)
    fig.text(0.029, 0.024, "Les prédictions et les prix restent les mêmes. Seul l’ordre des titres à égalité change.",
             fontsize=11, color=MUTED)
    out = RESULTS_DIR / "figures" / "ordre_des_titres.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
