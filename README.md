# Évaluation empirique d’actifs canadiens par l’apprentissage automatique

**Guillaume Vaudescal · Mémoire de maîtrise en économique · Université du Québec à Montréal · Décembre 2024**

[Mémoire intégral](reports/Vaudescal_2024_memoire_UQAM.pdf) · [Résumé déposé](reports/Vaudescal_2024_resume.pdf) · [Douze figures du mémoire](reports/figures/README.md) · [Synthèse en PDF](rapport/rapport.pdf) · [Vérification des résultats](docs/AUDIT_2026-12-16.md)

Dans ce mémoire, nous nous sommes intéressés à la prévision des rendements mensuels des actions canadiennes à partir de données financières et macroéconomiques. Plus précisément, dans quelle mesure les modèles qui prévoient le mieux les rendements permettent-ils également de constituer les portefeuilles les plus rentables ?

Cette distinction est importante pour un gestionnaire de portefeuille. En effet, celui-ci peut anticiper une hausse du cours de deux actions et avoir raison dans les deux cas. Toutefois, s’il doit privilégier l’une d’entre elles, il lui importe également de savoir laquelle des deux offrira le rendement le plus élevé.

Au Canada, le modèle qui prévoit le mieux les hausses et les baisses obtient un rendement annuel de 5,88 % dans le mémoire. Un modèle moins précis rapporte 8,96 %. En reprenant les calculs en 2026, nous avons relevé des erreurs dans le traitement des ventes à découvert et dans les dates des prévisions. **La surperformance rapportée en 2024 ne permet donc pas de conclure que les modèles auraient permis de choisir les titres à l’avance.**

## Dans quelle mesure les résultats américains s’appliquent-ils au Canada ?

Une partie des études recensées au [chapitre 1](reports/Vaudescal_2024_memoire_UQAM.pdf#page=15) porte sur les actions américaines. Les auteurs ne cherchent toutefois pas tous à prévoir la même chose.

[Gu, Kelly et Xiu (2020)](https://academic.oup.com/rfs/article/33/5/2223/5758276) étudient la prévision des rendements excédentaires, soit les rendements obtenus au-delà du taux sans risque. Ils montrent notamment l’intérêt de tenir compte des relations non linéaires entre les caractéristiques des entreprises et les rendements. Pour leur part, [Krauss, Do et Huck (2017)](https://www.sciencedirect.com/science/article/abs/pii/S0377221716308657) cherchent à déterminer quelles actions du S&P 500 feront mieux que le marché dès le lendemain.

Dans les travaux que nous avions recensés en 2024, la prévision mensuelle des rendements d’actions canadiennes à partir d’un grand nombre d’indicateurs économiques canadiens demeurait relativement peu étudiée. Nous avons donc appliqué les mêmes méthodes aux deux pays, en utilisant les données économiques propres à chacun.

Cette comparaison nous permet d’étudier dans quelle mesure le choix du modèle et la façon de constituer les portefeuilles influencent les résultats d’un pays à l’autre. L’apport des données macroéconomiques prises séparément restait à mesurer. Nous reprenons cette question dans le [prolongement du mémoire](https://github.com/Guilou001/05-memoire-2.0).

## De la prévision des rendements à la constitution des portefeuilles

Pour chaque titre, nous avons utilisé ses rendements passés ainsi que des indicateurs de l’activité économique, des prix, de l’emploi et des taux d’intérêt. Les données mensuelles proviennent de la [base canadienne LCDMA](https://www.stevanovic.uqam.ca/DS_LCMD.html) et de la [base américaine FRED-MD](https://www.stlouisfed.org/research/economists/mccracken/fred-databases).

Le mémoire présente une sélection de 50 titres par pays. Les [fichiers de 2024](results/archive_2024/) contiennent 50 titres américains et 49 titres canadiens distincts. Au Canada, le code retenait deux fois Enbridge et incluait un fonds négocié en Bourse, le XIU.

Nous avons d’abord cherché à prévoir la valeur du rendement de chaque titre. Cet exercice de **régression** permet de classer les titres selon le rendement prévu. En **classification**, nous avons plutôt cherché à déterminer si le rendement serait positif.

Une position longue consiste à acheter un titre. Une position courte consiste à emprunter un titre, à le vendre, puis à le racheter pour le rendre. Dans le deuxième cas, une baisse du prix procure un gain au portefeuille.

Pour les régressions, nous avons retenu deux règles de classement. La première consiste à acheter les dix premiers titres et à vendre à découvert les dix derniers. La deuxième étend la sélection à vingt titres de chaque côté. Une troisième règle consiste à acheter les titres dont le rendement prévu est positif et à vendre les autres à découvert. Cette dernière règle s’applique également aux modèles de classification.

![Rendements de Ridge selon les trois règles de sélection au Canada et aux États-Unis, calcul historique de 2024.](results/v2/figures/memoire/signaux.png)

À prévisions identiques, le classement des stratégies varie selon le pays. Pour Ridge, le rendement publié le plus élevé est obtenu avec dix titres de chaque côté au Canada (16,51 %) et vingt aux États-Unis (14,25 %). Ces chiffres conservent les conventions de calcul du mémoire.

## Résultats des modèles de régression

La période d’entraînement initiale du mémoire s’étend de janvier 2000 à décembre 2007. Nous avons ensuite élargi l’échantillon d’entraînement à mesure que de nouvelles observations s’ajoutaient. Les fichiers comptent 193 dates de prévision, de janvier 2008 à janvier 2024. La dernière séance utilisée pour les portefeuilles se situe en décembre 2023.

Pour déterminer si les prévisions sont plus précises que la moyenne historique de chaque titre, nous avons comparé les erreurs au carré des deux méthodes. Le coefficient de détermination hors échantillon (R²) est positif lorsque le modèle réduit ces erreurs. Un coefficient négatif indique que la moyenne historique fait mieux.

Le [tableau 4.1, p. 40](reports/Vaudescal_2024_memoire_UQAM.pdf#page=48) compare Ridge, une régression linéaire qui limite l’ampleur des coefficients, à trois modèles qui combinent plusieurs arbres de décision. Un arbre répartit les observations en groupes selon les valeurs des variables explicatives. Extra Trees combine des arbres construits en partie au hasard. AdaBoost et XGBoost construisent les arbres successivement, en tenant compte des erreurs précédentes.

![R² moyen par titre et rendement annualisé des portefeuilles de dix achats et dix ventes. Les archives permettent de vérifier trois des quatre régressions.](results/v2/figures/memoire/regression.png)

Dans les deux pays, les quatre R² du tableau sont négatifs. Extra Trees présente le R² le moins négatif (−0,01 après arrondi). Pour comparer les portefeuilles, nous utilisons le taux de croissance annuel composé, soit le rendement annuel constant qui aurait donné la même valeur finale. Au Canada, avec dix achats et dix ventes, ce taux est plus élevé pour Ridge (16,51 %) que pour Extra Trees (10,99 %). Aux États-Unis, Extra Trees arrive en tête selon les deux critères, avec un rendement publié de 14,56 %.

Ces R² représentent la moyenne des coefficients calculés titre par titre. La [vérification des tableaux](results/v2/tables/thesis_tables.csv) montre qu’ils sont exprimés sans unité, malgré la mention de pourcentage dans le mémoire. Les fichiers individuels d’AdaBoost ne figurent pas dans l’archive.

<details>
<summary>Figure 4.1 du mémoire. Évolution des portefeuilles selon les trois règles de sélection</summary>

![Figure 4.1, page 43. Chaque rangée présente une règle de sélection. Le Canada apparaît à gauche et les États-Unis à droite.](reports/figures/figure-4-1.png)

L’ordonnée représente le logarithme de la valeur du portefeuille, ramenée à un au départ. Une valeur de zéro indique donc que le portefeuille a retrouvé sa mise initiale. Les courbes conservent le calcul de 2024.

</details>

## Résultats des modèles de classification

Lorsque l’on s’intéresse uniquement à la direction du rendement, on peut calculer la proportion de hausses et de baisses correctement prévues. Dans le [tableau 4.2, p. 45](reports/Vaudescal_2024_memoire_UQAM.pdf#page=53), nous avons comparé la régression logistique, qui estime la probabilité d’une hausse, à trois méthodes fondées sur des arbres.

![Proportion de signes correctement prévus et rendement du portefeuille associé pour les quatre modèles de classification.](results/v2/figures/memoire/classification.png)

Au Canada, Hist Gradient Boosting prévoit correctement le signe de 6 198 rendements sur 9 457 (65,54 %). La régression logistique en prévoit moins (56,41 %). Cependant, le rendement annualisé publié de cette dernière est plus élevé (8,96 % comparativement à 5,88 %).

On retrouve une distinction semblable aux États-Unis. La régression logistique obtient le meilleur taux de bonnes prévisions (58,21 %), alors que le portefeuille associé à XGBoost affiche le rendement publié le plus élevé (11,36 %).

![Figure 4.2, page 47. Valeur des portefeuilles constitués selon le signe prévu au Canada et aux États-Unis. Calcul de 2024, en logarithme de la valeur cumulée.](reports/figures/figure-4-2.png)

En effet, une hausse de 1 % et une hausse de 10 % comptent chacune pour une bonne prévision si le modèle avait anticipé une hausse. Leur contribution au rendement du portefeuille diffère. À cela s’ajoute ici l’erreur de calcul des positions courtes, que nous quantifions ci-dessous.

## Quelles variables contribuent aux prévisions ?

Afin de comprendre les résultats du modèle Hist Gradient Boosting, nous avons utilisé la méthode [SHAP, proposée par Lundberg et Lee (2017)](https://papers.nips.cc/paper/2017/file/8a20a8621978632d76c43dfd28b67767-Paper.pdf). Celle-ci attribue à chaque variable une part de l’écart entre la prévision du modèle et sa valeur de référence.

![Figure 4.3, page 50. Contribution moyenne en valeur absolue des variables aux prévisions de Hist Gradient Boosting, d’abord au Canada puis aux États-Unis.](reports/figures/figure-4-3-ab.png)

Au Canada, on observe que le cours le plus bas du mois et le cours de clôture de la Bourse de Toronto occupent les deux premiers rangs. Aux États-Unis, les prix à la production des biens finis et le nombre de personnes au chômage depuis 15 à 26 semaines ressortent davantage.

La longueur des barres mesure l’importance moyenne de chaque contribution, indépendamment de son signe. Elle ne permet pas d’établir un lien de causalité. Pour juger de l’utilité de ces variables en prévision, il faut également déterminer à quelle date elles étaient disponibles.

## Vérification du calendrier des prévisions en 2026

Prenons le portefeuille canadien constitué le 2 janvier 2008. Le rendement que le modèle cherchait à prévoir portait sur le mois de décembre, déjà écoulé. Le premier rendement du portefeuille constitué le 2 janvier était celui du 3 janvier.

![Dates du rendement visé, de la prise de position et de la publication du cours de clôture de Toronto en janvier 2008.](results/v2/figures/memoire/calendrier.png)

De plus, la variation de l’indice de Toronto inscrite au 1er janvier tenait déjà compte du cours de clôture du 31 janvier. Nous avons retrouvé cette correspondance pour les [192 mois de la simulation](results/v2/tables/information_dates.csv). Ainsi, une variable qui contribuait fortement aux prévisions n’était pas encore observable au moment de constituer le portefeuille.

Enfin, certains mois utilisés pour évaluer les modèles avaient également servi à choisir leurs paramètres. Pour mesurer la performance hors échantillon, il faut réserver à l’évaluation des observations qui n’ont pas servi à ce choix.

## Quelle est l’incidence du calcul des positions courtes ?

Les équations du mémoire attribuent un poids négatif aux positions courtes. Dans le [programme de 2024](src/ml_returns_pred/compute_strategy_returns/strategy_returns_calculator.py#L125-L145), les rendements des deux groupes de titres étaient toutefois additionnés.

Supposons que les titres achetés progressent de 2 % et ceux vendus à découvert de 5 %. Pour un dollar acheté et un dollar vendu par dollar de capital, le portefeuille perd 3 % avant frais. Le calcul initial lui attribuait un gain de 7 %.

![Portefeuille Ridge américain. Valeur de 100 dollars américains selon le calcul de 2024 et après correction du seul signe des ventes à découvert.](results/v2/figures/memoire/ridge.png)

Pour le portefeuille américain de Ridge, nous avons conservé les mêmes titres, dans les mêmes proportions et aux mêmes dates. En corrigeant uniquement le signe des positions courtes, la [valeur finale de 100 $ US](results/v2/tables/ridge_capital.csv) passe de 1 687,94 $ US à 90,87 $ US.

| Calculs successifs sur les mêmes 4 027 séances | Rééquilibrages | Rendement annuel composé |
|---|---:|---:|
| Addition des rendements, avec la durée en années civiles | 126 | 19,33 % |
| Soustraction du rendement des titres vendus | 126 | −0,60 % |
| Correction de la variation des poids avec les cours | 126 | −0,65 % |
| Rééquilibrage dès la première séance du mois | 192 | −0,92 % |

Le mémoire indiquait 12,97 % pour Ridge aux États-Unis. Le programme divisait le nombre de jours civils par 252. Pour les [quatre calculs](results/v2/tables/ridge_returns.csv), nous avons utilisé 365,25 jours par année.

## Dans quelle mesure les résultats dépendent-ils du classement ?

Dans le mémoire, les modèles de classification regroupaient les titres selon le signe prévu. Lors de la réplication de 2026, nous avons également imposé dix achats et dix ventes à ces modèles. Si quinze titres obtiennent la même prévision en tête du classement, lesquels faut-il retenir ?

![Sur les seize portefeuilles de la réplication, dix changent de signe lorsque l’ordre des titres à égalité est inversé.](results/v2/figures/ordre_des_titres.png)

En inversant uniquement l’ordre des colonnes, le rendement annualisé de Hist Gradient Boosting aux États-Unis passe de 7,42 % à −3,89 %. Les cours et les prévisions de chaque titre demeurent les mêmes. Dans [dix cas sur seize](results/v2/tables/rank_order.csv), le rendement change de signe.

![Meilleur rendement de la règle des dix achats et dix ventes dans l’ordre initial et rendement du portefeuille équipondéré, avant frais.](results/v2/figures/memoire/comparaison.png)

Dans cette réplication, le portefeuille équipondéré, qui investit la même somme dans chacune des 50 actions, rapporte davantage dans les deux pays. Cette comparaison concerne la règle des dix achats et dix ventes. Les positions courtes réduisent l’exposition nette aux actions, ce qui limite la portée d’une comparaison fondée sur le seul rendement.

## Du mémoire de 2024 à la nouvelle étude

Dans la [conclusion du mémoire, p. 53](reports/Vaudescal_2024_memoire_UQAM.pdf#page=61), nous proposions d’ajouter le momentum, soit la tendance d’un titre à poursuivre sa progression ou son recul récent. Nous soulevions également la question du coût des opérations.

> Enfin, on pourrait intégrer des coûts de transaction pour un réalisme accru de nos stratégies.

Nous reprenons ces deux propositions dans [Mémoire 2.0](https://github.com/Guilou001/05-memoire-2.0). Nous y comparons également chaque modèle à sa propre version estimée uniquement à partir des cours. Cette comparaison permet de mesurer ce que l’ajout des données économiques change à la précision des prévisions et au rendement après frais.

<details>
<summary>Résultats du mémoire par sous-période</summary>

Les trois figures suivantes reprennent la règle du signe. Chaque période commence avec la même mise. Les échelles diffèrent d’une figure à l’autre et le calcul des positions courtes demeure celui du mémoire.

![Figure B.1, page 60. De janvier 2008 à décembre 2011, période comprenant la crise financière.](reports/figures/figure-b-1.png)

![Figure B.2, page 61. De janvier 2012 à décembre 2019, avant la pandémie.](reports/figures/figure-b-2.png)

![Figure B.3, page 62. De janvier 2020 à décembre 2023, période comprenant la chute de mars 2020.](reports/figures/figure-b-3.png)

[Consulter les douze figures originales](reports/figures/README.md)

</details>

## Reproduire les résultats

Le [code de 2024](src/ml_returns_pred/) et les [résultats archivés](results/archive_2024/) conservent les calculs du mémoire. La [réplication de 2026](src/mlrp/) permet d’isoler les effets des différentes conventions. Nous avons réestimé Ridge aux États-Unis et effectué des vérifications ciblées pour les autres modèles.

Avec Python 3.12 et [uv](https://docs.astral.sh/uv/), les commandes suivantes vérifient les archives et produisent les graphiques sans télécharger de nouveaux cours.

```bash
uv sync --locked --all-extras
uv run pytest
uv run python scripts/check_thesis_tables.py
uv run python scripts/check_archive_parity.py
uv run python scripts/plot_rank_order.py
uv run python scripts/plot_thesis.py
```

Le [guide de réplication](docs/REPRODUCTION.md) décrit les données requises pour réestimer les modèles. L’[audit méthodologique](docs/AUDIT_2026-12-16.md) précise les écarts entre les archives et les tableaux, dont l’interprétation des valeurs p du tableau 4.2.

[![Tests Python](https://github.com/Guilou001/04-memoire-uqam-2024/actions/workflows/ci.yml/badge.svg)](https://github.com/Guilou001/04-memoire-uqam-2024/actions/workflows/ci.yml)

<details>
<summary>English summary</summary>

This 2024 UQAM master’s thesis studies monthly stock returns in Canada and the United States. We compared forecasts of return magnitudes and directions, then examined how the choice of securities affected portfolio performance. In Canada, the model with the highest directional accuracy differed from the one with the highest reported portfolio return.

A subsequent review identified errors in the timing of forecasts, the availability of predictors and the sign of short positions. The original results therefore cannot establish out-of-sample profitability. A separate study revisits the question using chronological validation, trading costs and a comparison with price-only models.

</details>

## Crédits et citation

Guillaume Vaudescal, *Évaluation empirique d’actifs canadiens par l’apprentissage automatique*, UQAM, décembre 2024. Thomas Vaudescal a conçu l’infrastructure initiale du programme, notamment la lecture des configurations, la gestion des fichiers et la structure des modules.

Les cours proviennent de Yahoo Finance. Le [code est sous licence MIT](LICENSE). Le mémoire et ses figures sont sous [licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Citer ce travail](CITATION.cff).
