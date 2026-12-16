# Les douze figures du mémoire

Guillaume Vaudescal, [*Évaluation empirique d'actifs canadiens par l'apprentissage automatique*](../Vaudescal_2024_memoire_UQAM.pdf), maîtrise en économique, UQAM, décembre 2024. Les pages indiquées ci-dessous suivent la numérotation imprimée.

Le Canada apparaît à gauche et les États-Unis à droite. Un clic sur une figure ouvre le fichier en grand. Les trois premières couvrent toute la période. Les annexes reprennent la comparaison sur trois sous-périodes.

| Période indiquée dans le mémoire | Régression | Classification | Importance des variables |
|---|---|---|---|
| 2008 à 2024 | [4.1, p. 43](figure-4-1.png) | [4.2, p. 47](figure-4-2.png) | [4.3, p. 50](figure-4-3.png) |
| 2008 à 2012 | [A.1, p. 55](figure-a-1.png) | [B.1, p. 60](figure-b-1.png) | [C.1, p. 64](figure-c-1.png) |
| 2012 à 2020 | [A.2, p. 57](figure-a-2.png) | [B.2, p. 61](figure-b-2.png) | [C.2, p. 65](figure-c-2.png) |
| 2020 à 2024 | [A.3, p. 59](figure-a-3.png) | [B.3, p. 62](figure-b-3.png) | [C.3, p. 66](figure-c-3.png) |

## Comment lire les courbes de 2024

L’ordonnée des courbes représente le logarithme naturel de la valeur du portefeuille, qui vaut un au départ. Une ordonnée nulle correspond donc au capital initial. À 1, la valeur du portefeuille vaut environ 2,72 fois la mise de départ.

Le code de 2024 additionnait les rendements des deux groupes de titres. Une hausse des titres vendus à découvert augmentait donc la valeur affichée. Les courbes illustrent ce calcul historique. [L’audit](../../docs/AUDIT_2026-12-16.md) en mesure l’effet et précise les réserves sur les indices, les dates et les prévisions.

## Les résultats sur toute la période

### Le rendement prévu des actions

Les trois rangées de la figure 4.1 correspondent aux dix premiers et derniers titres, aux vingt premiers et derniers, puis au signe du rendement prévu.

![Figure 4.1 du mémoire, page 43. Portefeuilles des modèles de régression au Canada et aux États-Unis.](figure-4-1.png)

### La direction prévue du rendement

La figure 4.2 regroupe les titres selon la hausse ou la baisse prévue. Le nombre de titres dans chaque groupe varie d’un mois à l’autre.

![Figure 4.2 du mémoire, page 47. Portefeuilles des modèles de classification.](figure-4-2.png)

### Les variables qui influencent la prévision

La méthode SHAP attribue à chaque variable une contribution à la prévision du modèle. En haut, les barres indiquent l’importance moyenne des variables. En bas, les points présentent le sens et l’ampleur de leurs contributions.

Le plus bas et la clôture du marché de Toronto occupent les deux premiers rangs au Canada. [Le contrôle des dates](../../results/v2/tables/information_dates.csv) montre quand la variation mensuelle de la clôture devient observable.

![Figure 4.3 du mémoire, page 50. Importance globale et contributions locales des variables du classifieur Hist Gradient Boosting.](figure-4-3.png)

## Les résultats par sous-période

Les annexes reprennent les figures dans le même ordre. La date de fin correspond à la borne du premier janvier. Par exemple, la dernière période de détention de la série complète se termine en décembre 2023.

<details>
<summary>De janvier 2008 à janvier 2012</summary>

![Figure A.1, page 55. Régression pendant la période qui comprend la crise financière.](figure-a-1.png)

![Figure B.1, page 60. Classement selon le signe du rendement prévu.](figure-b-1.png)

![Figure C.1, page 64. Contributions des variables aux prévisions.](figure-c-1.png)

</details>

<details>
<summary>De janvier 2012 à janvier 2020</summary>

![Figure A.2, page 57. Régression et comparaison des trois règles de sélection.](figure-a-2.png)

![Figure B.2, page 61. Classement selon le signe du rendement prévu.](figure-b-2.png)

![Figure C.2, page 65. Contributions des variables aux prévisions.](figure-c-2.png)

</details>

<details>
<summary>De janvier 2020 à janvier 2024</summary>

![Figure A.3, page 59. Régression pendant la période qui comprend le choc de 2020.](figure-a-3.png)

![Figure B.3, page 62. Classement selon le signe du rendement prévu.](figure-b-3.png)

![Figure C.3, page 66. Contributions des variables aux prévisions.](figure-c-3.png)

</details>

[Retour au projet](../../README.md) · [Résultats de la simulation de 2026](../../results/v2/metrics.csv)
