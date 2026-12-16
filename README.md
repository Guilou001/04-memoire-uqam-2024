# Peut-on prévoir le rendement des actions au Canada et aux États-Unis ?

Dans mon mémoire de maîtrise en économique à l’UQAM, j’ai comparé huit modèles qui utilisent les rendements passés des actions et des données macroéconomiques. **Les résultats de 2024 ne suffisent pas à démontrer que les modèles prévoyaient le rendement du mois suivant.**

En reprenant le code, j’ai trouvé que le portefeuille additionnait les rendements des titres achetés et de ceux vendus à découvert. Avec le modèle Ridge américain, corriger ce seul signe fait passer le rendement annuel composé de **19,33 % à −0,60 %**. Les titres et les dates restent les mêmes.

[Mémoire de 2024](reports/Vaudescal_2024_memoire_UQAM.pdf) · [Résumé original](reports/Vaudescal_2024_resume.pdf) · [Les 12 figures](reports/figures/README.md) · [Audit et références](docs/AUDIT_2026-12-16.md) · [Synthèse en PDF](rapport/rapport.pdf)

[![Tests Python](https://github.com/Guilou001/04-memoire-uqam-2024/actions/workflows/ci.yml/badge.svg)](https://github.com/Guilou001/04-memoire-uqam-2024/actions/workflows/ci.yml)

<details>
<summary>English summary</summary>

My 2024 MSc thesis at UQAM compared eight models for Canadian and US stock returns. The original code added the returns of stocks sold short. Subtracting them, with the same weights and dates, reduced the US Ridge portfolio’s compound annual return from 19.33% to −0.60%.

The 2026 review also found that forecasts targeted a period that had already ended, while some inputs contained information from later in the month. In the reconstructed portfolios, reversing the order of tied stocks changed the sign of 10 out of 16 annualized returns. The evidence does not establish out-of-sample predictability.

</details>

## Que se passe-t-il quand deux actions obtiennent la même prévision ?

Dans la simulation de 2026, le portefeuille « top 10 » achète chaque mois les dix actions les mieux classées et vend à découvert les dix dernières. Chaque titre a le même poids dans son groupe. Or, si quinze actions arrivent à égalité en tête, le code retient les dix premières dans le fichier.

Pour mesurer l’effet de ce choix, j’ai inversé l’ordre des colonnes après avoir calculé les prévisions. Chaque action garde sa prévision et son historique de prix.

![Rendements annuels composés des huit modèles dans chaque pays, selon l’ordre des titres à égalité.](results/v2/figures/ordre_des_titres.png)

Aux États-Unis, le portefeuille du classifieur Hist Gradient Boosting passe de 7,42 % à −3,89 % par an. Au Canada, la régression XGBoost reste à 5,63 %. Aucun ex æquo ne modifie sa sélection sur les 192 mois. [Consulter les 16 comparaisons](results/v2/tables/rank_order.csv).

## Que montre le mémoire de 2024 ?

Au Canada, j’utilise les données de la base macroéconomique canadienne de l’UQAM, LCDMA. Aux États-Unis, j’utilise la base mensuelle de la Réserve fédérale de Saint-Louis, FRED-MD. Aux observations sur l’emploi, les prix et les taux d’intérêt s’ajoutent les rendements passés de chaque action.

Quatre modèles de régression estiment le rendement d’une action. Quatre modèles de classification indiquent si ce rendement sera positif. La figure 4.2 du mémoire présente les portefeuilles formés selon cette seconde règle. Le nombre d’actions achetées et vendues varie alors chaque mois.

![Figure 4.2 du mémoire, page 47. Portefeuilles formés selon le signe prévu, au Canada puis aux États-Unis.](reports/figures/figure-4-2.png)

Les courbes montrent le logarithme de la valeur du portefeuille, ramenée à un au départ. Une ordonnée de zéro correspond à la mise initiale. Ces courbes conservent le calcul de 2024.

Une vente à découvert rapporte de l’argent quand le titre baisse. Pour chaque dollar de capital, supposons qu’on achète un dollar d’actions et qu’on en vende un autre à découvert. Si les actions achetées gagnent 2 % et les actions vendues gagnent 5 %, le portefeuille perd 3 %. Le calcul d’origine lui attribuait un gain de 7 %.

### Les mêmes prévisions donnent quatre résultats

Pour isoler chaque effet, j’ai repris les poids mensuels du portefeuille Ridge américain. Les quatre lignes utilisent les mêmes 4 027 séances et la même durée en années civiles. Les modifications se cumulent de haut en bas.

| Calcul appliqué au top 10 américain | Prises de position | Rendement annuel composé |
|---|---:|---:|
| Addition des deux groupes, comme en 2024 | 126 | 19,33 % |
| Soustraction du rendement des titres vendus | 126 | −0,60 % |
| Mise à jour des poids selon la variation des cours | 126 | −0,65 % |
| Rééquilibrage à la première séance de chaque mois | 192 | −0,92 % |

Le premier du mois tombe parfois un jour de fermeture. Le code historique sautait alors le rééquilibrage. La dernière ligne reporte l’opération à la première séance disponible. [Voir le calcul](scripts/check_ridge_returns.py) et [les résultats détaillés](results/v2/tables/ridge_returns.csv).

## Que savait le modèle au moment de choisir les titres ?

Prenons janvier 2008. Le modèle vise le rendement déjà réalisé entre les cours retenus pour le 1er décembre et le 1er janvier. Le portefeuille simulé ouvre ses positions le 2 janvier et commence à enregistrer leurs gains ou leurs pertes le 3 janvier.

Or, la ligne de données du 1er janvier contient déjà la variation du marché de Toronto jusqu’au 31 janvier. J’ai retrouvé cette correspondance sur les **192 mois étudiés**. La date inscrite sur une observation indique le mois qu’elle décrit. Pour prévoir, il faut aussi connaître la date à laquelle elle est devenue disponible.

![Figure 4.3 du mémoire, page 50, panneaux a et b. Importance moyenne des variables dans le modèle Hist Gradient Boosting.](reports/figures/figure-4-3-ab.png)

À gauche, les deux premières barres correspondent au plus bas et à la clôture du marché de Toronto. La méthode SHAP mesure la contribution des variables aux prévisions. Le [contrôle des dates](results/v2/tables/information_dates.csv) explique pourquoi une variable peut contribuer au modèle tout en restant inconnue le jour de la décision.

## Comment interpréter les résultats de 2026 ?

La nouvelle simulation porte sur 50 actions par pays, du 2 janvier 2008 au 29 décembre 2023. Le code produit 193 prévisions mensuelles par action. La dernière est datée du 1er janvier 2024, après la dernière séance disponible.

| Rendement annuel composé avant frais | Canada | États-Unis |
|---|---:|---:|
| Meilleur des huit portefeuilles top 10 dans l’ordre initial | 5,63 % | 7,42 % |
| Achat des 50 actions à parts égales | 11,45 % | 10,79 % |

Les dix achats et les dix ventes du premier portefeuille limitent son exposition nette au marché. Le second reste entièrement investi à la hausse. Leur risque diffère. Le tableau compare les [rendements observés dans la simulation](results/v2/metrics.csv), sans mesurer la valeur ajoutée du modèle à risque égal.

## Comment reprendre l’étude ?

Les réglages ont été choisis sur les mois qui servent ensuite à évaluer les résultats. Pour le classifieur américain Hist Gradient Boosting, certains arbres entraînés sur toute la période ont même servi à produire des prévisions antérieures. [L’expérience sur les données futures](results/v2/tables/warm_start.csv) montre comment cet effet modifie le choix des titres.

Je commencerais par fixer les dates de décision et de détention. Je choisirais les réglages sur une période antérieure au test, puis je classerais les actions selon leur probabilité de hausse. [L’audit méthodologique](docs/AUDIT_2026-12-16.md) détaille les contrôles à réussir avant de comparer les modèles.

## Comment vérifier les calculs ?

Avec Python 3.12 et [uv](https://docs.astral.sh/uv/), ces commandes vérifient les séries publiées sans télécharger de cours boursiers.

```bash
uv sync --locked --all-extras
uv run pytest
uv run python scripts/check_archive_parity.py
uv run python scripts/plot_rank_order.py
```

Les tests recalculent sept mesures de performance à partir de 384 séries quotidiennes. Parmi les 21 séries américaines comparables à l’archive de 2024, dix concordent avec le mode historique de la nouvelle version. [Voir les écarts par modèle](results/v2/tables/archive_parity.csv).

Pour réestimer les modèles, consulter le [guide des données](data/raw_data/README.md) et les [commandes de réplication](docs/REPRODUCTION.md). Le [code historique](src/ml_returns_pred/) et la [version de 2026](src/mlrp/) restent disponibles séparément.

## Crédits et citation

Guillaume Vaudescal, *Évaluation empirique d'actifs canadiens par l'apprentissage automatique*, UQAM, décembre 2024. Thomas Vaudescal a conçu l’infrastructure initiale du programme, notamment la lecture des configurations, la gestion des fichiers et la structure des modules.

Les cours proviennent de Yahoo Finance et les données macroéconomiques de [LCDMA](https://www.stevanovic.uqam.ca/DS_LCMD.html) et de [FRED-MD](https://www.stlouisfed.org/research/economists/mccracken/fred-databases). Le [code est sous licence MIT](LICENSE). Le mémoire et ses figures sont sous [licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Citer ce travail](CITATION.cff).
