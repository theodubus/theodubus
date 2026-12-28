# Redessiner les bannières

Chaque bannière est un SVG écrit par un script Python qui porte son nom. Le SVG se suffit à lui-même : textes convertis en tracés, animations en CSS ou SMIL, aucun script.

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
./dessiner.sh          # toutes, avec les versions anglaises
./dessiner.sh 06 11    # seulement celles-ci
```

Il faut aussi Node : `dessiner.sh` installe les polices libres listées dans `package.json`.

## La rotation

Une bannière par semaine s'affiche sur le profil, à tour de rôle ; le changement se fait le lundi matin.

- **Afficher une bannière précise** jusqu'au lundi suivant : onglet *Actions*, workflow [Bannière](https://github.com/theodubus/theodubus/actions/workflows/banniere.yml), *Run workflow*, puis son numéro.
- **En ajouter une** : déposer `13-nom.svg` (1280 × 320) dans le dossier parent. Deux variantes facultatives : `13-nom.en.svg` pour la page anglaise, `13-nom.sombre.svg` pour le thème sombre.

## Les données

Les scripts lisent `donnees/`, sans dépendre d'un autre dépôt. Pour les refaire :

| Données | Bannière | Script |
|---|---|---|
| `cartes.npz` | 5, les poids | `05_choisir_cartes.py`, sur un réseau du dépôt [chess](https://github.com/theodubus/chess) |
| `kmeans.json` | 10, le nuage | `10_chercher_depart.py` |
| `courbes-h1.json`, `courbes-h0.json` | 11, le verdict | `11_courbes.py`, sur les journaux des matchs du 7 octobre 2026 |
| `parties-h1.json`, `parties-h0.json` | 11, le verdict | `11_parties.py`, avec les moteurs compilés |

L'en-tête de chaque script donne sa commande. Les deux scripts qui jouent ou cherchent pendant un temps donné (`11_parties.py`, `10_chercher_depart.py`) ne redonnent pas exactement les mêmes données d'une fois à l'autre.
