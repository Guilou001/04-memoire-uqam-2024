# Préparer les données de la simulation

Les [contrôles sur les CSV](../../README.md) fonctionnent sans ces fichiers. Pour réestimer les modèles, lancer `uv run python scripts/fetch_data.py` depuis la racine du dépôt. Le script conserve les fichiers déjà présents. Pour protéger un millésime existant, travailler dans une copie séparée.

## Cours et indices

Le script demande à Yahoo Finance les clôtures ajustées à partir de janvier 2000. La borne de fin est le 1er juin 2024, exclu. Les données brutes ne sont pas redistribuées. Un nouveau téléchargement peut modifier les cours ajustés ou omettre des symboles qui ont changé depuis le mémoire.

| Fichier | Contenu attendu |
|---|---|
| `canadian_stocks_2000-01-01_to_2024-06-01.csv` | 50 actions canadiennes dans la version actuelle |
| `us_stocks_2000-01-01_to_2024-06-01.csv` | 50 actions américaines |
| `TSX60_2000-01-01_to_2024-06-01.csv` | Indice composé S&P/TSX, symbole `^GSPTSE` |
| `SP500_2000-01-01_to_2024-06-01.csv` | S&P 500, symbole `^GSPC` |
| `NASDAQ_2000-01-01_to_2024-06-01.csv` | Nasdaq Composite, symbole `^IXIC`, utilisé par le code historique |

La première colonne contient la date au format `AAAA-MM-JJ`. Vérifier la présence, l’ordre et l’historique des [symboles](../../src/ml_returns_pred/cli.py). La liste canadienne de 2024 comportait 49 titres distincts. La seconde occurrence d’Enbridge et le fonds XIU ont laissé place à Canadian Natural Resources et à CGI. Les prix canadiens de 2024 manquent.

## Données macroéconomiques à déposer manuellement

- [LCDMA, UQAM](https://www.stevanovic.uqam.ca/DS_LCMD.html). Le fichier local correspond au panel mensuel équilibré `balanced_can_md.csv`, renommé `macro_data.csv`. La première colonne s’appelle `Date`. Les 410 séries sont séparées par des virgules. Le fichier contient 520 dates de janvier 1981 à avril 2024.
- [FRED-MD, Réserve fédérale de Saint-Louis](https://www.stlouisfed.org/research/economists/mccracken/fred-databases). Le fichier local `Fred-MD.csv` correspond au millésime de juin 2024. Conserver l’en-tête `sasdate` et les 126 séries. Retirer la ligne des codes de transformation avant de sauvegarder les 785 dates de janvier 1959 à mai 2024. Utiliser le point-virgule comme séparateur et le point décimal.

Les formats correspondent aux fichiers locaux de la réplication. Les séries américaines entrent dans le modèle telles que fournies, sans application des codes de transformation. Une nouvelle étude devrait distinguer le mois observé, la date de diffusion et les révisions.

Pour vérifier les dates, lancer `uv run python scripts/check_information_dates.py`. Les fichiers locaux donnent [ces résultats](../../results/v2/tables/information_dates.csv). Le filtre sur les valeurs manquantes conserve 405 séries canadiennes et 103 américaines.
