# Vérifier les résultats et réestimer les modèles

La [synthèse](../README.md) renvoie aux résultats de 2026. Les [figures du mémoire](../reports/figures/README.md) et les [séries archivées en 2024](../results/archive_2024/) restent consultables séparément. L’[audit du 16 décembre](AUDIT_2026-12-16.md) précise les limites des deux versions.

## 1. Vérifications sans données externes

Depuis la racine du dépôt, utiliser Python 3.12 avec [uv](https://docs.astral.sh/uv/). La première installation télécharge les dépendances verrouillées dans `uv.lock`. Les vérifications suivantes fonctionnent hors ligne.

```bash
uv sync --locked --all-extras
uv run ruff check src tests scripts
uv run pytest
uv run ml-returns-pred list
uv run python scripts/check_archive_parity.py
uv run python scripts/check_thesis_tables.py
uv run python scripts/plot_rank_order.py
uv run python scripts/plot_thesis.py
```

Les [tests](../tests/test_published_results.py) recalculent le rendement cumulé, le rendement annuel composé, la volatilité, la perte maximale et les ratios de Sharpe, de Sortino et d’Oméga. Ils lisent les rendements quotidiens des deux pays, pour huit modèles, quatre périodes, trois signaux et deux modes de calcul.

Le [contrôle des archives](../scripts/check_archive_parity.py) exige les mêmes dates et les mêmes titres pour les séries qu’il rapproche. Un écart de rendement est un résultat de l’audit. Une série incomplète interrompt le calcul. Le [contrôle des tableaux 4.1 et 4.2](../scripts/check_thesis_tables.py) reconstitue les moyennes par titre à partir des archives. Les deux dernières commandes redessinent le graphique des [classements](../results/v2/tables/rank_order.csv) et les [comparaisons du mémoire](../results/v2/figures/memoire/). La courbe des 100 $ US reprend le [capital en fin de mois](../results/v2/tables/ridge_capital.csv) calculé par `check_ridge_returns.py`.

## 2. Réplication avec les cours et les données macroéconomiques

Travailler dans une copie distincte pour que les nouveaux résultats restent séparés des tableaux publiés. Consulter le [guide des fichiers](../data/raw_data/README.md) avant toute réestimation. Le script de téléchargement récupère les prix. Il indique où obtenir les deux bases macroéconomiques à déposer manuellement.

```bash
uv run python scripts/fetch_data.py
```

Une fois les fichiers réunis, les contrôles suivants s’exécutent sans le cache de prédictions.

```bash
uv run python scripts/check_information_dates.py
uv run python scripts/check_ridge_returns.py
uv run python scripts/check_v2_equivalence.py --no-cache --n-jobs 1
uv run python scripts/check_warm_start.py
```

| Vérification | Résultats à consulter |
|---|---|
| Dates de négociation et information disponible | [Concordance des indices](../results/v2/tables/information_dates.csv) |
| Signe, dérive des poids et calendrier | [Ridge américain, quatre calculs](../results/v2/tables/ridge_returns.csv) |
| Réestimation complète de Ridge américain, 50 essais et 193 dates | [Écarts avec l’archive](../results/v2/equivalence_v1_v2.csv) |
| Réutilisation des arbres dans le classifieur américain | [Expérience à réglages fixes](../results/v2/tables/warm_start.csv) |

Lors de la revue, la réestimation de Ridge américain a pris 86 secondes sur la machine locale avec un seul processus. Les contrôles qui comparent les rendements aux séries du dépôt peuvent échouer si les données téléchargées diffèrent des fichiers de référence.

## 3. Refaire les portefeuilles

Le paquet [mlrp](../src/mlrp/) réutilise les prévisions d’un même modèle pour plusieurs portefeuilles. La première commande ci-dessous calcule les 16 jeux de prévisions de la période principale si le cache est vide. Elle écrit les résultats dans `results/v2/`. Le [journal de 2026](V2_ARCHITECTURE.md) rapporte 2 h 40 avec huit processus et un jeu déjà en cache.

```bash
uv run mlrp run --country both --period 2008-2024 --models thesis --signals all --jobs 8
uv run python scripts/check_prediction_scores.py
uv run python scripts/check_prediction_ties.py
uv run python scripts/check_rank_order.py
uv run python scripts/plot_rank_order.py
```

Le [contrôle des scores](../results/v2/tables/prediction_scores.csv) compare les prédictions du cache à la table v2 du répertoire de travail. La table publiée précède le correctif des valeurs manquantes. Une nouvelle estimation inclut les historiques incomplets dans le calcul des scores. Les [égalités complètes](../results/v2/tables/prediction_ties.csv) portent sur les 193 dates prévues. Le [test des seuils](../results/v2/tables/rank_order.csv) retient les 192 décisions exécutables.

Pour inclure les trois sous-périodes, lancer `uv run mlrp thesis --country both --jobs 8`. Pour une seule spécification, consulter `uv run mlrp run --help`. Le paquet historique [ml_returns_pred](../src/ml_returns_pred/) propose aussi la commande `uv run ml-returns-pred run --help`.

- `as_published` reprend l’addition des rendements, la dérive et le calendrier historiques. L’équivalence dépend du modèle, du signal et des données.
- `corrected` soustrait les rendements du groupe vendu, met à jour les poids avec les variations des prix et reporte les ordres aux jours de bourse.
- `--select-best` retient le plus grand R² pour les régressions. Les dates de sélection restent celles du test.
- `--fee` exprime les frais en fraction du montant échangé. L’[audit](AUDIT_2026-12-16.md) précise les limites de la rotation et le risque d’écrasement entre variantes.

## 4. Retrouver les documents et les figures

Le [mémoire](../reports/Vaudescal_2024_memoire_UQAM.pdf) et son [résumé](../reports/Vaudescal_2024_resume.pdf) sont les documents de 2024. Les [douze figures](../reports/figures/README.md) en sont extraites. Les [tableaux de régression](../results/tables/tableau_4_1_regression.csv) et de [classification](../results/tables/tableau_4_2_classification.csv) viennent des fichiers archivés disponibles. La colonne de rendement annuel d’origine exprime les portefeuilles en pourcentage et les indices en fraction.

La [note intermédiaire](../reports/memoire_v1.1/memoire_v1_1.pdf) et le [journal d’août](VERIFICATION_2026-08-23.md) précèdent les contrôles de décembre. Les [figures de la seconde version](../results/v2/figures/) comprennent aussi les [contributions SHAP](../results/v2/figures/shap/). Le [rapport de synthèse](../rapport/rapport.pdf) reprend le README. Sa [source Typst](../rapport/rapport.typ) se compile depuis la racine avec `typst compile --root . rapport/rapport.typ`.
