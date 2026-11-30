# reperes-socio-fiscaux-senegal

Repères socio-fiscaux du **Sénégal** : registre des sources, séries macro (comptes nationaux, TOFE,
prix), Journal officiel. Bâti sur le cœur réutilisable
[`socle-socio-fiscal`](https://github.com/benjello/socle-socio-fiscal) — ce dépôt ne contient que le
spécifique Sénégal.

## Contenu

| Élément | Rôle |
|---|---|
| `sources/registre.yml` | sources sénégalaises, validées par `socle.registre` |
| `catalog.yml` | séries macro (PIB, TOFE, IPC), validées par `socle.serie` |
| `src/reperes_senegal/pays.py` | constantes SN (code EDEN `K`, tableaux, JO) |
| `src/reperes_senegal/eden_sn.py` | extraction EDEN via `socle.connecteurs.eden` |
| `src/reperes_senegal/jo_sn.py` | téléchargement d'un JO via `socle.connecteurs.jo` / `collecte` |

## Installation

```bash
uv sync            # tire le cœur socle-socio-fiscal (dépôt privé, via git SSH)
```

## Usage

```bash
# Comptes nationaux / TOFE depuis EDEN
uv run reperes-sn-eden --serie sn.tofe --debut 2018 --fin 2022 -o corpus/tofe.csv
uv run reperes-sn-eden --tableau 3 --debut 2010 --fin 2023

# Un numéro du Journal officiel
uv run reperes-sn-jo --page https://www.vie-publique.sn/documents/14340/JO-7932-du-18-septembre-2026
```

> EDEN est une source volatile : réessayer si une extraction revient vide (cf. le cœur, qui retente
> tant qu'aucune donnée n'apparaît).

## Tests

```bash
uv run --extra dev pytest -q
```
