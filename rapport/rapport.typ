#set document(title: "Évaluation empirique d’actifs canadiens par l’apprentissage automatique", author: "Guillaume Vaudescal")
#set page(
  paper: "a4",
  margin: (x: 2.0cm, y: 1.95cm),
  numbering: "1 / 1",
  footer: context [
    #set text(size: 8pt, fill: luma(90))
    #grid(columns: (1fr, auto), align: (left, right),
      [Guillaume Vaudescal   /   UQAM   /   Prévision des rendements boursiers], [#counter(page).display("1 / 1", both: true)])
  ],
)
#set text(font: ("Helvetica", "Arial", "DejaVu Sans"), size: 10pt, lang: "fr")
#set par(justify: false, leading: 0.53em, spacing: 0.92em)
#set heading(numbering: none)
#show heading.where(level: 2): it => block(above: 1.6em, below: 0.8em, text(size: 14pt, fill: rgb("#123953"), it))
#show heading.where(level: 3): it => block(above: 1.2em, below: 0.6em, text(size: 11pt, fill: rgb("#123953"), it))
#show raw.where(block: true): it => block(
  fill: luma(246), inset: 8pt, radius: 3pt, width: 100%, text(size: 8.5pt, it))
#show raw.where(block: false): it => text(size: 9pt, fill: rgb("#1a3f66"), it)
#show quote.where(block: true): it => block(
  inset: (left: 10pt), stroke: (left: 1.5pt + luma(180)),
  text(style: "italic", fill: luma(45), it.body))
// la table NE DOIT PAS être enfermée dans un par() : Typst 0.15 la supprime alors
// entièrement, sans erreur. Le réglage se pose donc dans la portée du bloc.
#show table: it => block(above: 1.1em, below: 1.1em,
  [#set par(justify: false); #text(size: 8.8pt, it)])
#show figure: it => block(above: 0.9em, below: 0.9em, it)
#show figure.caption: it => text(size: 8.5pt, fill: luma(70), it)
#show link: it => text(fill: rgb("#0072B2"), it)

#align(center)[
  #block(width: 100%)[
    #text(size: 18pt, fill: rgb("#142e45"), weight: "bold")[Évaluation empirique d’actifs canadiens par l’apprentissage automatique]
    #v(0.6em)
    #text(size: 10pt, fill: luma(70))[Guillaume Vaudescal · 2026-12-16 · #link("https://github.com/Guilou001/04-memoire-uqam-2024")[Guilou001/04-memoire-uqam-2024]]
  ]
]
#v(0.65em)
#line(length: 100%, stroke: 0.6pt + luma(190))
#v(0.4em)

*Guillaume Vaudescal · Mémoire de maîtrise en économique · Université du Québec à Montréal · Décembre 2024*

#link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf")[Mémoire intégral] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_resume.pdf")[Résumé déposé] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/figures/README.md")[Douze figures du mémoire] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/rapport/rapport.pdf")[Synthèse en PDF] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/AUDIT_2026-12-16.md")[Note méthodologique]

Dans ce mémoire, nous nous sommes intéressés à la prévision des rendements mensuels des titres canadiens à partir de données financières et macroéconomiques. Plus précisément, nous avons cherché à déterminer dans quelle mesure la précision des prévisions se traduit par une meilleure performance des portefeuilles.

Au Canada, *Hist Gradient Boosting* prévoit correctement le signe de *65,54 %* des rendements mensuels. Il s’agit de la proportion la plus élevée parmi les quatre modèles de classification que nous avons étudiés. Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf#page=53")[tableau 4.2 du mémoire, p. 45] rapporte un rendement annuel composé de *5,88 %* avant frais pour le portefeuille constitué à partir de ces prévisions.

Or, Hist Gradient Boosting prévoit la même direction pour les 49 titres canadiens pendant 180 des 193 mois étudiés. Comment le gestionnaire de portefeuille peut-il alors déterminer lesquels privilégier ?

== Dans quelle mesure les résultats américains s’appliquent-ils au Canada ?

#link("https://academic.oup.com/rfs/article/33/5/2223/5758276")[Gu, Kelly et Xiu (2020)] étudient la prévision des rendements excédentaires, soit les rendements obtenus au-delà du taux sans risque. Ils montrent notamment l’intérêt de tenir compte des relations non linéaires entre les caractéristiques des entreprises et les rendements. Pour leur part, #link("https://www.sciencedirect.com/science/article/abs/pii/S0377221716308657")[Krauss, Do et Huck (2017)] cherchent à déterminer quelles actions du S&P 500 feront mieux que le marché dès le lendemain.

Parmi les travaux recensés au #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf#page=15")[chapitre 1], peu portent sur la prévision mensuelle des rendements d’actions canadiennes à partir d’un grand nombre d’indicateurs de l’économie canadienne. Dans notre étude, nous avons comparé la prévision de la valeur du rendement à celle de son signe pour les mêmes titres et sur un horizon d’un mois.

Nous avons également réalisé l’exercice aux États-Unis en utilisant les indicateurs propres à l’économie américaine. Nous pouvons ainsi comparer, d’un pays à l’autre, les résultats d’un même modèle selon la façon dont nous sélectionnons les titres.

#pagebreak()
== De la prévision des rendements à la constitution des portefeuilles

Les #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/results/archive_2024/")[prévisions mensuelles] portent sur 49 titres distincts au Canada et 50 aux États-Unis. Nous avons d’abord estimé les modèles sur la période de janvier 2000 à décembre 2007. Nous avons ensuite élargi l’échantillon à mesure que de nouvelles observations s’ajoutaient. Les 193 dates de prévision s’échelonnent de janvier 2008 à janvier 2024. Les courbes des portefeuilles se terminent en décembre 2023.

Aux rendements passés de chaque titre, nous avons ajouté des indicateurs de l’activité économique, des prix, de l’emploi et des taux d’intérêt. Les données macroéconomiques proviennent de la #link("https://www.stevanovic.uqam.ca/DS_LCMD.html")[base canadienne LCDMA] et de la #link("https://www.stlouisfed.org/research/economists/mccracken/fred-databases")[base américaine FRED-MD].

En *régression*, nous cherchons à prévoir la valeur du rendement mensuel de chaque titre. Nous pouvons alors classer les titres par ordre décroissant de rendement prévu. En *classification*, nous cherchons à prévoir le signe du rendement. Les titres sont alors répartis en deux groupes selon que le modèle prévoit une hausse ou une baisse.

Nous avons constitué des portefeuilles comportant des positions longues et courtes. Prendre une position longue consiste à acheter un titre. Pour prendre une position courte, on emprunte le titre, on le vend et on le rachète plus tard pour le remettre au prêteur. Une baisse du cours est alors favorable au vendeur.

Pour les quatre modèles de régression, nous avons comparé trois façons de sélectionner les titres. La première consiste à acheter les dix premiers titres du classement et à vendre à découvert les dix derniers. La deuxième porte ce nombre à vingt de chaque côté. La troisième consiste à acheter les titres dont le rendement prévu est positif et à vendre les autres à découvert. Le nombre de titres achetés et vendus peut alors varier chaque mois.

#figure(image("../results/v2/figures/memoire/signaux.png", width: 100%), numbering: none, caption: [Rendements de Ridge selon les trois règles de sélection au Canada et aux États-Unis, calcul historique de 2024.])

Au Canada, le rendement annuel composé du portefeuille de Ridge passe de 16,51 % à 12,00 % lorsqu’on retient vingt titres par groupe au lieu de dix. Aux États-Unis, il passe de 12,97 % à 14,25 %. Dans chaque pays, les deux portefeuilles reposent sur les mêmes prévisions de Ridge.

Le rendement annuel composé exprime la croissance du portefeuille à un taux constant. Nous reprenons les taux publiés dans le mémoire, avant frais et selon sa #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/AUDIT_2026-12-16.md")[convention d’annualisation].

#pagebreak()
== Résultats des modèles de régression

La moyenne des rendements passés d’un titre constitue une première estimation de son rendement mensuel. Dans quelle mesure les modèles de régression permettent-ils d’obtenir une prévision plus précise que cette moyenne ?

Pour chaque titre, nous avons calculé le *coefficient de détermination hors échantillon (R²)*. Il compare la somme des écarts au carré entre les rendements prévus et réalisés à celle obtenue avec la moyenne historique. Un R² positif indique que le modèle réduit ces écarts. Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf#page=48")[tableau 4.1, p. 40] présente la moyenne des R² obtenus pour les titres de chaque pays.

La régression linéaire *Ridge* limite l’ampleur des coefficients que l’on attribue aux variables explicatives. Les trois autres modèles combinent plusieurs arbres de décision. Chaque arbre répartit les observations en groupes à partir de seuils appliqués aux variables. *Extra Trees* choisit une partie de ces seuils au hasard. *AdaBoost* et *XGBoost* construisent leurs arbres successivement en tenant compte des écarts observés aux étapes précédentes.

#figure(image("../results/v2/figures/memoire/regression.png", width: 100%), numbering: none, caption: [R² moyen par titre et rendement annuel composé pour les trois régressions dont les prévisions sont archivées. Chaque portefeuille comprend dix achats et dix ventes à découvert.])

Sur l’ensemble de la période, les quatre modèles présentent un R² moyen négatif dans les deux pays. Extra Trees se rapproche le plus de la moyenne historique, avec un #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/thesis_tables.csv")[R² moyen de −0,01] après arrondissement. Au Canada, celui de Ridge s’établit à −1,18.

Dans le cas des dix achats et dix ventes, le portefeuille canadien de Ridge affiche pourtant un rendement annuel composé de 16,51 %, comparativement à 10,99 % pour Extra Trees. Aux États-Unis, le portefeuille d’Extra Trees arrive au premier rang avec 14,56 %.

Pour comprendre cet écart de classement, il faut tenir compte de la façon dont nous constituons le portefeuille. Si l’on ajoute un point de pourcentage aux 49 rendements prévus par Ridge, les écarts de prévision changent. L’ordre des titres et la composition du portefeuille demeurent les mêmes.

#pagebreak()
== Figure 4.1 du mémoire. Effet de la règle de sélection sur les portefeuilles de Ridge et d’Extra Trees

#figure(image("../reports/figures/figure-4-1.png", width: 81%), numbering: none, caption: [Figure 4.1, page 43. Portefeuilles de Ridge, XGBoost, AdaBoost et Extra Trees au Canada à gauche et aux États-Unis à droite.])

La première rangée correspond aux dix achats et dix ventes, la deuxième aux vingt achats et vingt ventes et la dernière à la sélection selon le signe. L’ordonnée représente le logarithme de la valeur du portefeuille, ramenée à un au départ. Une ordonnée nulle correspond donc à la mise initiale.

Lorsqu’on retient les titres selon le signe, le rendement annuel composé d’Extra Trees au Canada s’établit à 11,34 %, contre 9,40 % pour Ridge. L’ordre de ces deux modèles s’inverse donc par rapport à la première règle de sélection.

#pagebreak()
== Résultats des modèles de classification

La *régression logistique* estime la probabilité que le rendement d’un titre soit positif. Nous l’avons comparée aux versions d’*Extra Trees* et de *XGBoost* adaptées à la classification, ainsi qu’à *Hist Gradient Boosting*. Ce dernier regroupe les valeurs des variables en intervalles avant de construire les arbres successifs.

Pour évaluer chaque modèle, nous avons divisé le nombre de signes correctement prévus par le nombre total de prévisions. Au Canada, Hist Gradient Boosting en prévoit correctement 6 198 sur 9 457, soit 65,54 %. Aux États-Unis, la régression logistique obtient la proportion la plus élevée, soit 58,21 %.

#figure(image("../results/v2/figures/memoire/classification.png", width: 100%), numbering: none, caption: [Proportion de signes correctement prévus et rendement annuel composé des portefeuilles d’Extra Trees, d’Hist Gradient Boosting, de la régression logistique et de XGBoost.])

Pour déterminer à quelle fréquence Hist Gradient Boosting distingue les titres canadiens entre eux, nous avons regroupé ses #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/archive_2024/canada/2008-01%20%C3%A0%202024-01/Rendements%20positifs/hist_gradient_boosting_classifier_y_pred.csv.gz")[49 prévisions à chaque date].

#table(
  columns: (1fr, 28mm, 37mm),
  stroke: (x, y) => if y == 0 { (bottom: 0.6pt) } else { none },
  align: (left, right, right),
  fill: (x, y) => if y == 0 { rgb("#e3eef4") } else if calc.even(y) { rgb("#f4f8fa") },
  inset: 5pt,
    [*Signe prévu par Hist Gradient Boosting au Canada*],
    [*Nombre de mois*],
    [*Part des mois*],
    [Hausse des 49 titres],
    [140],
    [72,54 %],
    [Baisse des 49 titres],
    [40],
    [20,73 %],
    [Hausse de certains titres et baisse des autres],
    [13],
    [6,74 %],
)

Le taux de 65,54 % tient compte de chaque titre séparément. Ainsi, un mois où le modèle prévoit une hausse des 49 titres, chaque titre qui s’apprécie compte pour une bonne prévision. Durant *13 mois sur 193*, Hist Gradient Boosting prévoit une hausse pour certains titres et une baisse pour les autres.

#pagebreak()
== Quel risque les portefeuilles de classification présentent-ils ?

#figure(image("../reports/figures/figure-4-2.png", width: 100%), numbering: none, caption: [Figure 4.2, page 47. Évolution des portefeuilles constitués d’après le signe prévu par les quatre modèles de classification.])

À la figure 4.2, on peut suivre l’évolution de la valeur des portefeuilles au cours de la crise financière de 2008 et de la pandémie. Pour mesurer l’ampleur des baisses, nous avons calculé la *perte maximale* de chaque portefeuille. Celle-ci correspond à la plus forte diminution de sa valeur entre un sommet et le creux qui le suit.

#table(
  columns: (1fr, 28mm, 37mm),
  stroke: (x, y) => if y == 0 { (bottom: 0.6pt) } else { none },
  align: (left, right, right),
  fill: (x, y) => if y == 0 { rgb("#e3eef4") } else if calc.even(y) { rgb("#f4f8fa") },
  inset: 5pt,
    [*Portefeuille du #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf#page=53")[tableau 4.2]*],
    [*Rendement annuel composé*],
    [*Perte maximale*],
    [Hist Gradient Boosting au Canada],
    [5,88 %],
    [37,96 %],
    [Régression logistique au Canada],
    [8,96 %],
    [65,99 %],
    [Régression logistique aux États-Unis],
    [8,81 %],
    [42,04 %],
    [XGBoost aux États-Unis],
    [11,36 %],
    [69,54 %],
)

Au Canada, le portefeuille de la régression logistique présente un rendement annuel composé supérieur de 3,08 points de pourcentage à celui d’Hist Gradient Boosting. Toutefois, au plus fort de sa baisse, il a perdu près des deux tiers de la valeur qu’il avait atteinte au sommet précédent.

Aux États-Unis, c’est la régression logistique qui présente la plus faible perte maximale parmi les quatre modèles de classification. Le portefeuille de XGBoost, dont le rendement annuel composé est le plus élevé, subit une baisse maximale de 69,54 %.

#pagebreak()
== Quelles variables contribuent aux prévisions ?

Afin de déterminer quelles variables contribuent le plus aux prévisions d’Hist Gradient Boosting, nous avons utilisé la méthode #link("https://papers.nips.cc/paper/2017/file/8a20a8621978632d76c43dfd28b67767-Paper.pdf")[SHAP de Lundberg et Lee (2017)]. Pour chaque observation, cette méthode répartit entre les variables l’écart entre la prévision du modèle et sa valeur de référence.

#figure(image("../reports/figures/figure-4-3.png", width: 63%), numbering: none, caption: [Figure 4.3, page 50. Importance moyenne des variables et contributions individuelles aux prévisions d’Hist Gradient Boosting au Canada et aux États-Unis.])

Dans la partie supérieure de la figure 4.3, la longueur des barres indique la contribution moyenne de chaque variable en valeur absolue. Au Canada, le cours le plus bas du mois et le cours de clôture de l’indice de la Bourse de Toronto occupent les deux premiers rangs. Aux États-Unis, ce sont les prix à la production des biens finis et le nombre de personnes au chômage depuis 15 à 26 semaines.

Dans la partie inférieure, chaque point représente une observation. Les points rouges correspondent aux valeurs élevées de la variable et les bleus, aux valeurs faibles. À droite de zéro, la contribution à la prévision est positive.

Pour le cours le plus bas du mois à Toronto, les points rouges se concentrent à droite de zéro. Aux États-Unis, les points rouges associés aux prix à la production des biens finis se situent généralement à gauche. Pour déterminer si ces variables améliorent la précision des prévisions, il faudrait réestimer le modèle en les retirant.

#pagebreak()
== Les résultats varient-ils d’une période à l’autre ?

Nous avons distingué trois sous-périodes afin d’étudier les résultats durant la crise financière, au cours des années qui ont suivi et à partir de 2020. Pour chacune de ces sous-périodes, les tableaux du mémoire présentent les résultats de simulations distinctes, avec la même mise initiale. Le Canada figure à gauche et les États-Unis à droite.

== Annexe A. Les portefeuilles de régression de 2008 à 2023

Pour dix achats et dix ventes au Canada, Ridge obtient le rendement annuel composé le plus élevé de 2008 à 2011 (10,07 %). Aux États-Unis, Extra Trees arrive au premier rang (7,47 %).

#figure(image("../reports/figures/figure-a-1.png", width: 77%), numbering: none, caption: [Figure A.1, page 55. Évolution des portefeuilles de régression de janvier 2008 à décembre 2011.])

#pagebreak()
De 2012 à 2019, en conservant dix titres de chaque côté, le portefeuille canadien de XGBoost affiche un rendement annuel composé de 19,26 %. Aux États-Unis, le portefeuille d’AdaBoost obtient 23,95 %.

#figure(image("../reports/figures/figure-a-2.png", width: 86%), numbering: none, caption: [Figure A.2, page 57. Évolution des portefeuilles de régression de janvier 2012 à décembre 2019.])

#pagebreak()
De 2020 à 2023, le choix du nombre de titres influe particulièrement sur les résultats de Ridge au Canada. Son rendement annuel composé passe de 21,45 % avec dix titres par groupe à 12,13 % avec vingt.

#figure(image("../reports/figures/figure-a-3.png", width: 86%), numbering: none, caption: [Figure A.3, page 59. Évolution des portefeuilles de régression de janvier 2020 à décembre 2023.])

#pagebreak()
== Annexe B. La prévision des hausses et des baisses de 2008 à 2023

Au Canada, Hist Gradient Boosting prévoit correctement le signe de 65 % des rendements de 2008 à 2011. Son portefeuille affiche un rendement annuel composé de 8,56 %.

#figure(image("../reports/figures/figure-b-1.png", width: 71%), numbering: none, caption: [Figure B.1, page 60. Portefeuilles des modèles de classification de janvier 2008 à décembre 2011.])

De 2012 à 2019, cette proportion s’établit à 58 % pour Hist Gradient Boosting et à 65 % pour la régression logistique. Leurs portefeuilles affichent des rendements annuels composés respectifs de 21,29 % et de 11,41 %.

#figure(image("../reports/figures/figure-b-2.png", width: 71%), numbering: none, caption: [Figure B.2, page 61. Portefeuilles des modèles de classification de janvier 2012 à décembre 2019.])

De 2020 à 2023, Hist Gradient Boosting prévoit correctement le signe de 75 % des rendements canadiens. Dans la simulation propre à cette sous-période, la perte maximale de son portefeuille atteint 63,56 % selon le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf#page=70")[tableau B.3].

#figure(image("../reports/figures/figure-b-3.png", width: 71%), numbering: none, caption: [Figure B.3, page 62. Portefeuilles des modèles de classification de janvier 2020 à décembre 2023.])

#pagebreak()
== Annexe C. Les variables qui contribuent le plus aux prévisions d’Hist Gradient Boosting

Au Canada, le cours le plus bas du mois à la Bourse de Toronto arrive au premier rang durant chacune des trois sous-périodes. Aux États-Unis, de 2008 à 2011, le rendement des obligations de sociétés cotées Baa contribue le plus aux prévisions.

#figure(image("../reports/figures/figure-c-1.png", width: 85%), numbering: none, caption: [Figure C.1, page 64. Contributions des variables aux prévisions de janvier 2008 à décembre 2011.])

#pagebreak()
De 2012 à 2019, le revenu personnel réel occupe le premier rang aux États-Unis. Le rendement des obligations de sociétés cotées Baa se situe au deuxième rang.

#figure(image("../reports/figures/figure-c-2.png", width: 88%), numbering: none, caption: [Figure C.2, page 65. Contributions des variables aux prévisions de janvier 2012 à décembre 2019.])

#pagebreak()
De 2020 à 2023, l’indice des prix à la production des biens finis se situe au premier rang aux États-Unis. Au Canada, les heures travaillées occupent le deuxième rang, devant le cours de clôture de l’indice de Toronto.

#figure(image("../reports/figures/figure-c-3.png", width: 88%), numbering: none, caption: [Figure C.3, page 66. Contributions des variables aux prévisions de janvier 2020 à décembre 2023.])

#pagebreak()
== Du mémoire de 2024 à la nouvelle étude

Dans la #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf#page=61")[conclusion du mémoire, p. 53], nous proposions d’ajouter le momentum, soit la tendance d’un titre à poursuivre sa progression ou son recul récent. Nous soulevions également la question du coût des opérations.

#quote(block: true)[Enfin, on pourrait intégrer des coûts de transaction pour un réalisme accru de nos stratégies.]

Dans #link("https://github.com/Guilou001/05-memoire-2.0")[Mémoire 2.0], nous estimons chacun des sept modèles à partir des cours boursiers, puis nous y ajoutons les données macroéconomiques. Pour déterminer si ces dernières facilitent la sélection des titres, nous comparons le classement prévu des actions à celui de leurs rendements réalisés. Nous calculons également le rendement des portefeuilles après les coûts de transaction.

== Reproduire les résultats

Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/src/ml_returns_pred/")[programme de 2024] et les #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/results/archive_2024/")[résultats archivés] correspondent aux simulations du mémoire. La #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/src/mlrp/")[réplication] comprend notamment une nouvelle estimation de Ridge aux États-Unis.

Avec Python 3.12 et #link("https://docs.astral.sh/uv/")[uv], les commandes suivantes vérifient les archives et produisent les graphiques sans télécharger de nouveaux cours.

#raw("uv sync --locked --all-extras\nuv run pytest\nuv run python scripts/check_thesis_tables.py\nuv run python scripts/check_archive_parity.py\nuv run python scripts/plot_rank_order.py\nuv run python scripts/plot_thesis.py", block: true, lang: "bash")

Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/REPRODUCTION.md")[guide de réplication] décrit les données requises pour réestimer les modèles. La #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/AUDIT_2026-12-16.md")[note méthodologique] détaille le calendrier des observations, le calcul des rendements et la lecture des tableaux 4.1 et 4.2.

== English summary

This UQAM master’s thesis examines monthly stock returns in Canada and the United States. We compare four regression models that estimate returns and four classifiers that predict their direction. We then study how portfolio performance varies with the number of stocks selected and the choice of long and short positions.

In Canada, Hist Gradient Boosting correctly classified 6,198 of 9,457 returns (65.54%). Table 4.2 reports a compound annual return of 5.88% before costs for the corresponding portfolio. In 180 of 193 months, the classifier assigned the same direction to all 49 Canadian securities. In the follow-up study, we examine how much domestic economic indicators contribute to ranking individual stocks and to portfolio returns after trading costs.

== Crédits et citation

Guillaume Vaudescal, _Évaluation empirique d’actifs canadiens par l’apprentissage automatique_, UQAM, décembre 2024. Thomas Vaudescal a conçu l’infrastructure initiale du programme, notamment la lecture des configurations, la gestion des fichiers et la structure des modules.

Les cours proviennent de Yahoo Finance. Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/LICENSE")[code est sous licence MIT]. Le mémoire et ses figures sont sous #link("https://creativecommons.org/licenses/by/4.0/")[licence CC BY 4.0]. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/CITATION.cff")[Citer ce travail].
