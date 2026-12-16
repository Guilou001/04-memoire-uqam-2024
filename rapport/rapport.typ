#set document(title: "Quelle action va monter le plus le mois prochain ?", author: "Guillaume Vaudescal")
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
    #text(size: 18pt, fill: rgb("#142e45"), weight: "bold")[Quelle action va monter le plus le mois prochain ?]
    #v(0.6em)
    #text(size: 10pt, fill: luma(70))[Guillaume Vaudescal · 2026-12-16 · #link("https://github.com/Guilou001/04-memoire-uqam-2024")[Guilou001/04-memoire-uqam-2024]]
  ]
]
#v(0.65em)
#line(length: 100%, stroke: 0.6pt + luma(190))
#v(0.4em)

Tu as deviné que ta carte Fusée allait prendre de la valeur. Un mois plus tard, elle vaut deux billes de plus. Pourtant, quand tu vides tes poches, *il te manque trois billes*. Où sont-elles passées ?

Dans mon mémoire de maîtrise en économique à l’UQAM, j’ai voulu savoir si un ordinateur pouvait choisir les bonnes actions au Canada et aux États-Unis. Pour comprendre ce que j’ai trouvé en vérifiant mes calculs, il suffit de deux cartes.

#link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf")[Mémoire de 2024] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_resume.pdf")[Résumé original] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/figures/README.md")[Les 12 figures du mémoire] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/AUDIT_2026-12-16.md")[Audit et références] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/rapport/rapport.pdf")[L’histoire en PDF]

== La carte qu’il faut rendre

On joue aux cartes à la récré. Une Fusée coûte dix billes. Une Planète aussi.

Je te prête ma Planète. Tu peux l’échanger comme tu veux, à condition de me rendre une carte Planète dans un mois. Tu échanges la mienne contre dix billes. Avec ces dix billes, tu achètes la Fusée.

#figure(image("../results/v2/figures/recit/cartes.png", width: 100%), numbering: none, caption: [Au départ, chaque carte coûte dix billes. Un mois plus tard, la Fusée en vaut douze et la Planète quinze.])

Un mois passe. Tu revends ta Fusée et tu reçois douze billes. Tu vas chercher une Planète pour me la rendre. Le marchand en veut quinze.

#figure(image("../results/v2/figures/recit/billes.png", width: 100%), numbering: none, caption: [Douze billes dans ta poche, quinze pour racheter la Planète. Les trois places vides montrent ce qui manque.])

Tu avais vu juste pour la Fusée. Mais la Planète a pris encore plus de valeur. *Pour gagner, il fallait que ta Fusée monte plus que ma Planète.*

#pagebreak()
== Et si on jouait avec des entreprises ?

Une action, c’est une toute petite part d’une entreprise. Comme les cartes, les actions ont un prix qui change. On peut aussi emprunter une action, la vendre et la racheter plus tard pour la rendre. C’est ce qu’on appelle une *vente à découvert*.

J’ai fait jouer huit programmes à ce jeu. Pour apprendre, chacun a regardé des années d’exemples. Il cherchait ce qui se répétait. Quand les taux d’intérêt baissaient, par exemple, quelles actions prenaient de la valeur ?

Je leur ai aussi montré les prix passés des actions et des chiffres sur l’emploi. Quatre programmes estimaient combien chaque action allait gagner ou perdre. Les quatre autres devaient simplement dire si elle allait monter.

#figure(image("../results/v2/figures/recit/classement.png", width: 100%), numbering: none, caption: [Dans la simulation de 2026, le programme achète les dix premières actions du classement, en laisse trente de côté et vend les dix dernières à découvert.])

Dans ma simulation de 2026, chaque programme classe 50 actions par pays, tous les mois. C’est le jeu du « top 10 ». Les dix premières jouent le rôle de la Fusée. Les dix dernières jouent celui de la Planète.

En 2024, j’avais aussi essayé une autre règle. J’achetais toutes les actions pour lesquelles le programme prévoyait une hausse et je vendais les autres à découvert. Voici ce que j’avais obtenu.

#figure(image("../reports/figures/figure-4-2.png", width: 100%), numbering: none, caption: [Figure 4.2 du mémoire, page 47. Valeur des portefeuilles selon la hausse ou la baisse prévue, au Canada à gauche et aux États-Unis à droite.])

Chaque courbe suit la valeur d’un panier d’actions, qu’on appelle un *portefeuille*. Sur cette échelle logarithmique, une courbe au-dessus de zéro indique qu’on a plus d’argent qu’au départ. Ces courbes reprennent le calcul de 2024. Pour les comprendre, revenons aux billes.

#pagebreak()
== Comment une perte de trois billes est devenue un gain de sept

Reprenons les cartes. La Fusée a gagné deux billes et la Planète cinq. Mon programme additionnait les deux hausses. Il annonçait donc un gain de *2 + 5 = 7 billes*.

Or, la Planète, il faut la racheter. Les cinq billes de plus sortent de ta poche. Le vrai résultat du jeu est *2 − 5 = −3 billes*.

Quel écart cette erreur fait-elle avec de vraies actions ? J’ai repris les choix d’un des huit programmes, appelé Ridge, aux États-Unis. J’ai gardé les mêmes actions, dans les mêmes proportions et aux mêmes dates. J’ai changé un seul signe dans le calcul.

#figure(image("../results/v2/figures/recit/ridge.png", width: 100%), numbering: none, caption: [Avec 100 dollars américains au départ, la courbe qui additionne les deux rendements finit à 1 687,94 dollars. Celle qui soustrait le rendement des actions vendues finit à 90,87 dollars.])

Au bout de seize ans, le premier calcul affiche 1 687,94 \$ US. Une fois le signe corrigé, il reste *90,87 \$ US* sur les 100 \$ US de départ. Le rendement annuel composé passe de 19,33 % à −0,60 % avant frais. J’ai recalculé ces deux taux sur la même durée en années civiles.

=== Que se passe-t-il si la Bourse est fermée le premier du mois ?

Deux autres erreurs changent le résultat. Quand le prix d’une action montait, le calcul réduisait sa part dans le portefeuille avant de ramener le total à 100 %. Après le premier achat, le programme sautait aussi le rééquilibrage du mois si la Bourse était fermée le premier jour.

#table(
  columns: (1fr, 28mm, 37mm),
  stroke: (x, y) => if y == 0 { (bottom: 0.6pt) } else { none },
  align: (left, right, right),
  fill: (x, y) => if y == 0 { rgb("#e3eef4") } else if calc.even(y) { rgb("#f4f8fa") },
  inset: 5pt,
    [*Changements successifs pour Ridge aux États-Unis*],
    [*Mois de transaction*],
    [*Rendement annuel composé*],
    [Calcul de départ, avec l’addition],
    [126],
    [19,33 %],
    [Je soustrais le rendement des actions vendues],
    [126],
    [−0,60 %],
    [Je tiens aussi compte de la variation des poids],
    [126],
    [−0,65 %],
    [Je passe les ordres dès la première séance du mois],
    [192],
    [−0,92 %],
)

#link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/ridge_capital.csv")[Suivre les 100 \$ US mois par mois] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/ridge_returns.csv")[Comparer les quatre calculs] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/scripts/check_ridge_returns.py")[Lire le code]

#pagebreak()
== Est-ce qu’on connaissait déjà la réponse ?

Retourne au dessin des deux cartes. Cache la colonne de droite avec ta main. Laquelle choisis-tu ? Maintenant, enlève ta main. Le choix est tout de suite plus facile.

Le programme aussi doit choisir avant de voir les prix de fin de mois. Regarde ce qui se passe au Canada en janvier 2008.

#figure(image("../results/v2/figures/recit/calendrier.png", width: 100%), numbering: none, caption: [Le portefeuille achète le 2 janvier et commence à gagner ou perdre le 3. La cible concerne décembre, tandis qu’un des indices fournis au programme utilise déjà la clôture du 31 janvier.])

*Le programme répond à une question sur décembre.* Le 2 janvier, le mois de décembre est terminé. Ce qui nous intéresse, c’est ce qu’on gagnera après avoir acheté les actions.

*Un des indices vient du futur.* La ligne du 1er janvier contient déjà la variation de la Bourse de Toronto jusqu’au 31 janvier. J’ai retrouvé ce décalage #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/information_dates.csv")[pendant les 192 mois étudiés].

#figure(image("../reports/figures/figure-4-3-ab.png", width: 100%), numbering: none, caption: [Figure 4.3 du mémoire, page 50. Les deux premières barres du graphique de gauche correspondent au plus bas et à la clôture de la Bourse de Toronto.])

Plus une barre est longue, plus le programme s’appuie sur cet indice pour répondre. À gauche, le cours de clôture de Toronto arrive deuxième. Même un indice très utile arrive trop tard si on doit attendre la fin du mois pour le connaître.

#pagebreak()
== Et si on changeait juste l’ordre des cartes ?

Le programme dit « Ça monte » pour les deux cartes. Elles sont à égalité. Pour les départager, on décide d’acheter la première carte posée sur la table et d’emprunter la seconde pour la vendre.

#figure(image("../results/v2/figures/recit/egalite.png", width: 100%), numbering: none, caption: [Fusée en premier, on reçoit douze billes et on en dépense quinze. Planète en premier, on en reçoit quinze et on en dépense douze.])

On a seulement échangé la place des cartes. On vient de passer d’une perte de trois billes à un gain de trois billes.

Dans ma simulation de 2026, si quinze actions arrivent à égalité en tête, le programme retient les dix qui apparaissent en premier dans le fichier. J’ai inversé l’ordre des actions en gardant les mêmes prix et les mêmes prévisions pour chacune.

#figure(image("../results/v2/figures/ordre_des_titres.png", width: 100%), numbering: none, caption: [Rendements annuels composés des huit modèles par pays. Quand on inverse l’ordre du fichier, dix des seize rendements changent de signe.])

*Dix résultats sur seize passent d’un gain à une perte ou l’inverse.* Aux États-Unis, le classifieur Hist Gradient Boosting passe de 7,42 % à −3,89 % par an. Au Canada, la régression XGBoost reste à 5,63 %. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/rank_order.csv")[Voir les seize comparaisons].

#pagebreak()
== Et si on achetait un peu de tout ?

Imaginons que tu gardes les 50 actions et que tu mettes autant d’argent dans chacune. Comment t’en sors-tu face au meilleur des huit programmes ?

#figure(image("../results/v2/figures/recit/comparaison.png", width: 100%), numbering: none, caption: [De 2008 à 2023, les 50 actions rapportent 11,45 % par an au Canada et 10,79 % aux États-Unis. Le meilleur top 10 rapporte respectivement 5,63 % et 7,42 %.])

Entre le 2 janvier 2008 et le 29 décembre 2023, acheter les 50 actions rapporte davantage dans les deux pays. La comparaison porte sur la #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/metrics.csv")[règle du top 10 dans l’ordre initial du fichier], avant frais.

Les deux joueurs prennent des risques différents. Si toutes les actions montent ensemble, celui qui les détient toutes en profite. Celui qui doit en rendre dix devra aussi les racheter plus cher.

*Mes programmes savaient-ils choisir les bonnes actions à l’avance ?* Avec les résultats de 2024, je ne peux pas le dire. Il faut refaire la partie.

== Comment refaire la partie ?

Je cacherais les prix du mois prochain. Je noterais les règles et les choix du programme avant de retourner les cartes. Si trois cartes se disputaient la dernière place, je partagerais la mise en trois parts égales. Et je compterais les billes une fois la carte rendue.

Dans *ce dépôt 04*, je conserve le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/Vaudescal_2024_memoire_UQAM.pdf")[mémoire], le #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/src/ml_returns_pred/")[code de 2024] et les #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/results/archive_2024/")[résultats d’origine]. La #link("https://github.com/Guilou001/04-memoire-uqam-2024/tree/main/src/mlrp/")[version de 2026] sert à reproduire les calculs et à mesurer l’effet de chaque erreur.

Dans #link("https://github.com/Guilou001/05-memoire-2.0")[le projet 05, Mémoire 2.0], je reprends la question avec de nouvelles règles. Le programme vise le mois suivant, soustrait le rendement des actions vendues à découvert et choisit ses réglages avant le début du test. Il reste à traiter les égalités à la limite du classement.

#pagebreak()
== Retour au mémoire en trois graphiques, de 2008 à 2023

Suis la courbe bleue à gauche, celle du modèle XGBoost au Canada. Elle plonge pendant la crise financière, remonte, puis chute de nouveau au début de 2020. Chaque graphique repart de zéro. Les échelles changent et les trois figures gardent l’erreur de signe de 2024.

#figure(image("../reports/figures/figure-b-1.png", width: 74%), numbering: none, caption: [Figure B.1, page 60. De 2008 à 2011, la courbe bleue chute pendant la crise financière et repasse au-dessus de la mise de départ.])

#figure(image("../reports/figures/figure-b-2.png", width: 74%), numbering: none, caption: [Figure B.2, page 61. De 2012 à 2019, la courbe bleue canadienne progresse et rejoint la courbe orange en fin de période.])

#figure(image("../reports/figures/figure-b-3.png", width: 74%), numbering: none, caption: [Figure B.3, page 62. De 2020 à 2023, la courbe bleue chute au début de 2020 puis dépasse les autres courbes canadiennes.])

#link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/reports/figures/README.md")[Explorer les douze figures avec leurs numéros de page]

#pagebreak()
== Pour vérifier les résultats

L’#link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/AUDIT_2026-12-16.md")[audit méthodologique] explique aussi comment certains mois ont servi à la fois au réglage et à l’évaluation des modèles. Dans la simulation de 2026, inverser les étiquettes « hausse » et « baisse » à partir de 2020 change #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/warm_start.csv")[138 des 144 portefeuilles antérieurs] du classifieur américain Hist Gradient Boosting.

J’ai réestimé Ridge aux États-Unis et contrôlé les autres modèles à partir des séries enregistrées et d’expériences ciblées. Les tests recalculent sept mesures de performance sur 384 séries quotidiennes. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/results/v2/tables/archive_parity.csv")[Dix des 21 séries américaines comparables] concordent avec les archives de 2024 en mode historique.

Avec Python 3.12 et #link("https://docs.astral.sh/uv/")[uv], ces commandes vérifient les séries et redessinent les graphiques de 2026 sans télécharger de cours boursiers.

#raw("uv sync --locked --all-extras\nuv run pytest\nuv run python scripts/check_archive_parity.py\nuv run python scripts/plot_rank_order.py\nuv run python scripts/plot_story.py", block: true, lang: "bash")

#link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/data/raw_data/README.md")[Obtenir les données] · #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/docs/REPRODUCTION.md")[Reproduire les calculs]

== English summary

Imagine borrowing a card worth ten marbles and trading it for another card of equal value. A month later, your card is worth twelve. Replacing the borrowed card costs fifteen. You were right that your card would rise in value, yet you lost three marbles.

My 2024 MSc thesis at UQAM compared eight models for Canadian and US stock returns. The code added the returns of stocks sold short. Subtracting them reduced the US Ridge portfolio’s compound annual return from 19.33% to −0.60%. Timing errors and ties also make it impossible to conclude that the models could pick winners in advance.

== Crédits et citation

Guillaume Vaudescal, _Évaluation empirique d'actifs canadiens par l'apprentissage automatique_, UQAM, décembre 2024. Thomas Vaudescal a conçu l’infrastructure initiale du programme, notamment la lecture des configurations, la gestion des fichiers et la structure des modules.

Les cours proviennent de Yahoo Finance et les données macroéconomiques de #link("https://www.stevanovic.uqam.ca/DS_LCMD.html")[LCDMA] et de #link("https://www.stlouisfed.org/research/economists/mccracken/fred-databases")[FRED-MD]. Le #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/LICENSE")[code est sous licence MIT]. Le mémoire et ses figures sont sous #link("https://creativecommons.org/licenses/by/4.0/")[licence CC BY 4.0]. #link("https://github.com/Guilou001/04-memoire-uqam-2024/blob/main/CITATION.cff")[Citer ce travail].
