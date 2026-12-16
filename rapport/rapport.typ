#set document(title: "Peut-on prévoir le rendement des actions au Canada et aux États-Unis ?", author: "Guillaume Vaudescal")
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
    #text(size: 18pt, fill: rgb("#142e45"), weight: "bold")[Peut-on prévoir le rendement des actions au Canada et aux États-Unis ?]
    #v(0.6em)
    #text(size: 10pt, fill: luma(70))[Guillaume Vaudescal · 2026-12-16 · #link("https://github.com/Guilou001/04-memoire-uqam-2024")[Guilou001/04-memoire-uqam-2024]]
  ]
]
#v(0.65em)
#line(length: 100%, stroke: 0.6pt + luma(190))
#v(0.4em)

Dans mon mémoire de maîtrise en économique à l’UQAM, j’ai comparé huit modèles qui utilisent les rendements passés des actions et des données macroéconomiques. *Les résultats de 2024 ne suffisent pas à démontrer que les modèles prévoyaient le rendement du mois suivant.*

En reprenant le code, j’ai trouvé que le portefeuille additionnait les rendements des titres achetés et de ceux vendus à découvert. Avec le modèle Ridge américain, corriger ce seul signe fait passer le rendement annuel composé de *19,33 % à −0,60 %*. Les titres et les dates restent les mêmes.

#link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf")[Mémoire de 2024] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_resume.pdf")[Résumé original] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/figures/README.md")[Les 12 figures] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/AUDIT_2026-12-16.md")[Audit et références] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/rapport/rapport.pdf")[Synthèse en PDF]

== Que se passe-t-il quand deux actions obtiennent la même prévision ?

Dans la simulation de 2026, le portefeuille « top 10 » achète chaque mois les dix actions les mieux classées et vend à découvert les dix dernières. Chaque titre a le même poids dans son groupe. Or, si quinze actions arrivent à égalité en tête, le code retient les dix premières dans le fichier.

Pour mesurer l’effet de ce choix, j’ai inversé l’ordre des colonnes après avoir calculé les prévisions. Chaque action garde sa prévision et son historique de prix.

#figure(image("../results/v2/figures/ordre_des_titres.png", width: 100%), numbering: none, caption: [Rendements annuels composés des huit modèles dans chaque pays, selon l’ordre des titres à égalité.])

Aux États-Unis, le portefeuille du classifieur Hist Gradient Boosting passe de 7,42 % à −3,89 % par an. Au Canada, la régression XGBoost reste à 5,63 %. Aucun ex æquo ne modifie sa sélection sur les 192 mois. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/rank_order.csv")[Consulter les 16 comparaisons].

#pagebreak()
== Que montre le mémoire de 2024 ?

Au Canada, j’utilise les données de la base macroéconomique canadienne de l’UQAM, LCDMA. Aux États-Unis, j’utilise la base mensuelle de la Réserve fédérale de Saint-Louis, FRED-MD. Aux observations sur l’emploi, les prix et les taux d’intérêt s’ajoutent les rendements passés de chaque action.

Quatre modèles de régression estiment le rendement d’une action. Quatre modèles de classification indiquent si ce rendement sera positif. La figure 4.2 du mémoire présente les portefeuilles formés selon cette seconde règle. Le nombre d’actions achetées et vendues varie alors chaque mois.

#figure(image("../reports/figures/figure-4-2.png", width: 100%), numbering: none, caption: [Figure 4.2 du mémoire, page 47. Portefeuilles formés selon le signe prévu, au Canada puis aux États-Unis.])

Les courbes montrent le logarithme de la valeur du portefeuille, ramenée à un au départ. Une ordonnée de zéro correspond à la mise initiale. Ces courbes conservent le calcul de 2024.

Une vente à découvert rapporte de l’argent quand le titre baisse. Pour chaque dollar de capital, supposons qu’on achète un dollar d’actions et qu’on en vende un autre à découvert. Si les actions achetées gagnent 2 % et les actions vendues gagnent 5 %, le portefeuille perd 3 %. Le calcul d’origine lui attribuait un gain de 7 %.

=== Les mêmes prévisions donnent quatre résultats

Pour isoler chaque effet, j’ai repris les poids mensuels du portefeuille Ridge américain. Les quatre lignes utilisent les mêmes 4 027 séances et la même durée en années civiles. Les modifications se cumulent de haut en bas.

#table(
  columns: (1fr, 28mm, 37mm),
  stroke: (x, y) => if y == 0 { (bottom: 0.6pt) } else { none },
  align: (left, right, right),
  fill: (x, y) => if y == 0 { rgb("#e3eef4") } else if calc.even(y) { rgb("#f4f8fa") },
  inset: 5pt,
    [*Calcul appliqué au top 10 américain*],
    [*Prises de position*],
    [*Rendement annuel composé*],
    [Addition des deux groupes, comme en 2024],
    [126],
    [19,33 %],
    [Soustraction du rendement des titres vendus],
    [126],
    [−0,60 %],
    [Mise à jour des poids selon la variation des cours],
    [126],
    [−0,65 %],
    [Rééquilibrage à la première séance de chaque mois],
    [192],
    [−0,92 %],
)

Le premier du mois tombe parfois un jour de fermeture. Le code historique sautait alors le rééquilibrage. La dernière ligne reporte l’opération à la première séance disponible. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/scripts/check_ridge_returns.py")[Voir le calcul] et #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/ridge_returns.csv")[les résultats détaillés].

#pagebreak()
== Que savait le modèle au moment de choisir les titres ?

Prenons janvier 2008. Le modèle vise le rendement déjà réalisé entre les cours retenus pour le 1er décembre et le 1er janvier. Le portefeuille simulé ouvre ses positions le 2 janvier et commence à enregistrer leurs gains ou leurs pertes le 3 janvier.

Or, la ligne de données du 1er janvier contient déjà la variation du marché de Toronto jusqu’au 31 janvier. J’ai retrouvé cette correspondance sur les *192 mois étudiés*. La date inscrite sur une observation indique le mois qu’elle décrit. Pour prévoir, il faut aussi connaître la date à laquelle elle est devenue disponible.

#figure(image("../reports/figures/figure-4-3-ab.png", width: 100%), numbering: none, caption: [Figure 4.3 du mémoire, page 50, panneaux a et b. Importance moyenne des variables dans le modèle Hist Gradient Boosting.])

À gauche, les deux premières barres correspondent au plus bas et à la clôture du marché de Toronto. La méthode SHAP mesure la contribution des variables aux prévisions. Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/information_dates.csv")[contrôle des dates] explique pourquoi une variable peut contribuer au modèle tout en restant inconnue le jour de la décision.

== Comment interpréter les résultats de 2026 ?

La nouvelle simulation porte sur 50 actions par pays, du 2 janvier 2008 au 29 décembre 2023. Le code produit 193 prévisions mensuelles par action. La dernière est datée du 1er janvier 2024, après la dernière séance disponible.

#table(
  columns: (1fr, 28mm, 37mm),
  stroke: (x, y) => if y == 0 { (bottom: 0.6pt) } else { none },
  align: (left, right, right),
  fill: (x, y) => if y == 0 { rgb("#e3eef4") } else if calc.even(y) { rgb("#f4f8fa") },
  inset: 5pt,
    [*Rendement annuel composé avant frais*],
    [*Canada*],
    [*États-Unis*],
    [Meilleur des huit portefeuilles top 10 dans l’ordre initial],
    [5,63 %],
    [7,42 %],
    [Achat des 50 actions à parts égales],
    [11,45 %],
    [10,79 %],
)

Les dix achats et les dix ventes du premier portefeuille limitent son exposition nette au marché. Le second reste entièrement investi à la hausse. Leur risque diffère. Le tableau compare les #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/metrics.csv")[rendements observés dans la simulation], sans mesurer la valeur ajoutée du modèle à risque égal.

#pagebreak()
== Comment reprendre l’étude ?

Les réglages ont été choisis sur les mois qui servent ensuite à évaluer les résultats. Pour le classifieur américain Hist Gradient Boosting, certains arbres entraînés sur toute la période ont même servi à produire des prévisions antérieures. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/warm_start.csv")[L’expérience sur les données futures] montre comment cet effet modifie le choix des titres.

Je commencerais par fixer les dates de décision et de détention. Je choisirais les réglages sur une période antérieure au test, puis je classerais les actions selon leur probabilité de hausse. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/AUDIT_2026-12-16.md")[L’audit méthodologique] détaille les contrôles à réussir avant de comparer les modèles.

== Comment vérifier les calculs ?

Avec Python 3.12 et #link("https://docs.astral.sh/uv/")[uv], ces commandes vérifient les séries publiées sans télécharger de cours boursiers.

#raw("uv sync --locked --all-extras\nuv run pytest\nuv run python scripts/check_archive_parity.py\nuv run python scripts/plot_rank_order.py", block: true, lang: "bash")

Les tests recalculent sept mesures de performance à partir de 384 séries quotidiennes. Parmi les 21 séries américaines comparables à l’archive de 2024, dix concordent avec le mode historique de la nouvelle version. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/archive_parity.csv")[Voir les écarts par modèle].

Pour réestimer les modèles, consulter le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/data/raw_data/README.md")[guide des données] et les #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/REPRODUCTION.md")[commandes de réplication]. Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/src/ml_returns_pred/")[code historique] et la #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/src/mlrp/")[version de 2026] restent disponibles séparément.

== English summary

My 2024 MSc thesis at UQAM compared eight models for Canadian and US stock returns. The original code added the returns of stocks sold short. Subtracting them, with the same weights and dates, reduced the US Ridge portfolio’s compound annual return from 19.33% to −0.60%.

The 2026 review also found that forecasts targeted a period that had already ended, while some inputs contained information from later in the month. In the reconstructed portfolios, reversing the order of tied stocks changed the sign of 10 out of 16 annualized returns. The evidence does not establish out-of-sample predictability.

== Crédits et citation

Guillaume Vaudescal, _Évaluation empirique d'actifs canadiens par l'apprentissage automatique_, UQAM, décembre 2024. Thomas Vaudescal a conçu l’infrastructure initiale du programme, notamment la lecture des configurations, la gestion des fichiers et la structure des modules.

Les cours proviennent de Yahoo Finance et les données macroéconomiques de #link("https://www.stevanovic.uqam.ca/DS_LCMD.html")[LCDMA] et de #link("https://www.stlouisfed.org/research/economists/mccracken/fred-databases")[FRED-MD]. Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/LICENSE")[code est sous licence MIT]. Le mémoire et ses figures sont sous #link("https://creativecommons.org/licenses/by/4.0/")[licence CC BY 4.0]. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/CITATION.cff")[Citer ce travail].
