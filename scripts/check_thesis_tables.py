"""Confronte les tableaux 4.1 et 4.2 aux scores individuels archivés en 2024.

Exécution hors ligne avec uv run python scripts/check_thesis_tables.py

On reconstitue les moyennes à poids égaux entre titres, sans réestimer
les prévisions ni recalculer les rendements réalisés. Une moyenne de valeurs p
individuelles ne constitue pas la valeur p d'un test global. Les colonnes
du mémoire sont transcrites séparément pour ne pas masquer les écarts.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import ndtr

RESULTS = Path(__file__).resolve().parents[1] / "results"
MONTHS = pd.date_range("2008-01-01", "2024-01-01", freq="MS")
N_TITLES = {"canada": 49, "usa": 50}
# Tableau 4.1, page 40, première section (10 achats et 10 ventes). R² sans unité.
# Aucun CSV de scores individuels pour la régression AdaBoost dans cette archive.
R2_PRINTED = {
    "ridge_regressor": {"canada": -1.18, "usa": -0.39},
    "xgboost_regressor": {"canada": -0.25, "usa": -0.21},
    "extra_trees_regressor": {"canada": -0.01, "usa": -0.01},
}
# Tableau 4.2, page 45. Colonnes SP (proportion de signes corrects) et PT (hors étoiles).
SP_PT_PRINTED = {
    "logistic_regression_classifier": {"canada": (0.56, 0.13), "usa": (0.58, 0.11)},
    "xgboost_classifier": {"canada": (0.57, 0.18), "usa": (0.51, 0.52)},
    "hist_gradient_boosting_classifier": {"canada": (0.66, 0.01), "usa": (0.52, 0.52)},
    "extra_trees_classifier": {"canada": (0.56, 0.20), "usa": (0.51, 0.72)},
}


def compare(country: str, model: str) -> dict:
    reg = model in R2_PRINTED
    folder = "Top 10" if reg else "Rendements positifs"
    base = RESULTS / "archive_2024" / country / "2008-01 à 2024-01" / folder
    scores = pd.read_csv(base / f"{model}_metrics_levels.csv", index_col="levels")
    pred = pd.read_csv(base / f"{model}_y_pred.csv.gz", index_col=0, parse_dates=True)
    titles = scores.drop(index=["average", "weighted_average", "pooling"])
    if not (titles.index.is_unique and len(titles) == N_TITLES[country] and titles.index.equals(pred.columns)):
        raise ValueError(f"Liste des titres incohérente pour {country} / {model}.")
    if not (pred.index.equals(MONTHS) and np.isfinite(pred).all().all() and np.isfinite(scores).all().all()):
        raise ValueError(f"Calendrier ou valeurs incomplets pour {country} / {model}.")

    means = titles.mean()
    # Les trois lignes de synthèse ne doivent jamais entrer dans les moyennes.
    np.testing.assert_allclose(means, scores.loc["average"], atol=1e-12, rtol=0)
    row = dict(
        pays=country,
        modele=model,
        tableau="4.1" if reg else "4.2",
        titres=len(titles),
        mois=len(pred),
        previsions=pred.size,
    )
    if reg:
        r2 = means.r_squared_modified
        printed = R2_PRINTED[model][country]
        row.update(
            r2_moyen_par_titre=r2,
            r2_groupe_archive=scores.at["pooling", "r_squared_modified"],
            r2_memoire=printed,
            concordance_r2=round(r2, 2) == printed,
        )
    else:
        if not pred.isin([0, 1]).all().all() or not titles.accuracy_score.between(0, 1).all():
            raise ValueError(f"Classes ou proportions invalides pour {country} / {model}.")
        # Vérification titre par titre de la valeur p unilatérale et de l'effectif entier
        # correspondant au taux de bonnes prévisions sur les 193 observations.
        np.testing.assert_allclose(
            ndtr(-titles.pesaran_timmermann_stat), titles.pesaran_timmermann_p_value, atol=1e-12, rtol=0
        )
        counts = titles.accuracy_score * len(pred)
        np.testing.assert_allclose(counts, np.rint(counts), atol=1e-10, rtol=0)
        correct = int(np.rint(counts).sum())
        np.testing.assert_allclose(correct / pred.size, scores.at["pooling", "accuracy_score"], atol=1e-12, rtol=0)
        sp, pt = SP_PT_PRINTED[model][country]
        row.update(
            signes_corrects=correct,
            proportion_correcte_moyenne_par_titre=means.accuracy_score,
            sp_memoire=sp,
            concordance_sp=round(means.accuracy_score, 2) == sp,
            pt_statistique_moyenne_par_titre=means.pesaran_timmermann_stat,
            pt_valeur_p_moyenne_par_titre=means.pesaran_timmermann_p_value,
            pt_memoire=pt,
            concordance_pt_avec_moyenne_p=round(means.pesaran_timmermann_p_value, 2) == pt,
        )
    return row


def main() -> None:
    table = pd.DataFrame(compare(c, m) for c in N_TITLES for m in (*R2_PRINTED, *SP_PT_PRINTED))
    dest = RESULTS / "v2" / "tables" / "thesis_tables.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(dest, index=False, float_format="%.15g")
    for col in ("concordance_r2", "concordance_sp", "concordance_pt_avec_moyenne_p"):
        checks = table[col].dropna().astype(bool)
        print(f"{col} ({checks.sum()}/{len(checks)} valeurs concordent à deux décimales)")
    print(dest)


if __name__ == "__main__":
    main()
