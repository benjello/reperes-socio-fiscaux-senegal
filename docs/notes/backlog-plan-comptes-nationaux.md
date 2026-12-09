# Backlog — plan « comptes nationaux » (macro)

Reports issus de la mise en place de la 2ᵉ perspective (`socle.plan`, page
`site/comptes-nationaux-plan.qmd`, `plan-macro.yml`).

## À faire

- **Grandeurs pivots** (2026-12-09) : `pivots.lock.yml` épingle `pib-courant-ansd` au millésime
  2026-09-22 (classeur lu par `scripts/ansd_pib.py`), `echelle: 0.001` ; dépôt de données
  `../sources-afrique-ouest` (`docs/chaines/pivots.md`, backlog `docs/notes/backlog-veille-pivots.md`).
  Contrôle : `uv run --project ../socle-socio-fiscal socle-pivots --etat`. Verrou du socle relevé (suite 17) ; `ihpc-bceao` épinglé
  au 2025-03-19 (série `sn-ipc`, suite 14) ; `depenses-tofe-bceao` (ligne D1) épinglé au 2025-03-19
  (série `sn-tofe-depenses`, version post-audit, suite 17) ; `pib-volume-ansd` épinglé au 2026-09-22
  (série `sn-pib-volume-base2021`, `echelle: 0.001`, suite 20) ; `--etat` : 4 à jour. Recettes du TOFE
  (`sn-tofe-recettes`, `sn-recettes-fiscales`) sans pivot, reporté (règle de datation EDEN direct à fixer). À faire : population à capturer ; `catalog.yml` n'a pas
  de `raw`/`output`, donc `--etat` ne voit que les séries déclarées dans `series`.
- **Séries de rendement par impôt** (`serie_rendement` des rattachements, aujourd'hui vides) :
  rendement de l'impôt sur le revenu, de la TVA et des droits de douane, versés au cache
  (`data/seriescache/`). Débloquent les vues `plan.ratios_prelevements_md` (prélèvements
  obligatoires stricto sensu en % du PIB) et `plan.structure_recettes_md` (structure des recettes
  par catégorie). Source candidate : lignes fines du TOFE (EDEN idTab 2) ou annexes budgétaires.
- **Ligne du TOFE par dispositif** à confirmer source à l'appui ; extraire les lignes fines du
  TOFE aujourd'hui vides dans l'instantané (« Impôts directs » KKKFP1014A0AP, « Impôts sur le
  commerce extérieur » KKKFP1009A0AP renvoient « - » sur 2015-2023).
- **Taux de pression fiscale stricto sensu** : actuellement la page affiche « Recettes totales et
  dons / PIB » (majorant), faute de la série « Recettes fiscales » isolée en cache. Mettre en cache
  la ligne « Recettes fiscales » (KKKFP1004A0AP) pour un ratio fiscal pur.
- **Cotisations et prestations** : aucun dispositif de catégorie `cotisation`/`prestation` n'est
  encore rattaché ; à ajouter quand les dispositifs correspondants entreront au catalogue.
- ~~**Changement de base 2021 (nov. 2025)**~~ FAIT 2026-12-03 : séries `sn-pib-nominal` (base 2014,
  1999-2023) et `sn-pib-nominal-base2021` (2014-2025) depuis l'ANSD ; ratio recettes/PIB affiché
  par base. `socle.plan` (`serie_pib`) ne connaît encore qu'une série de PIB : le rendre multi-base.

## Notes d'environnement

- `socle.plan` n'est pas dans la version du socle épinglée par `uv.lock` (git) : build fait avec
  `uv pip install -e ../socle-socio-fiscal` + `uv run --no-sync`. À régénérer une fois le socle
  publié/épinglé à une révision contenant `socle.plan`.

## Retiré de la page publiée (2026-12-04, garde-fou anti-jargon du socle)
La section « Ce qui manque » de `site/fr/fiscalite/_annexe_comptes_nation.qmd` est devenue
« Limites des séries » (constat factuel seul). Reports qu'elle portait :
- reconstituer le rendement des impôts directs (IR) et du commerce extérieur (droits de douane),
  lignes vides dans le TOFE EDEN 2018-2022 → annexes budgétaires, DGID/DGD ;
- une fois ces catégories isolées, afficher `structure_recettes_md` (structure des recettes par
  catégorie) et `ratios_prelevements_md` (prélèvements obligatoires stricto sensu).

## 2026-12-07 : rendement par le bloc du socle (non commité)

- `_impots_indirects.qmd` (`sec-tva-rendement`) : la cellule écrite à la main est remplacée par le
  bloc `{type: rendement, ref: tva}` du plan `fiscalite-impots-indirects-plan.yml`
  (`_gen/indirects-tva-rendement.md`) et une figure `figure_rendement` (% du PIB). `plan-macro.yml` :
  `base_pib: 2014`, `unite`, `serie_prix: sn-ipc` (montants aux prix de 2024),
  `denominateurs.recettes_publiques` (sn-tofe-recettes). Table identique à l'ancienne, plus la
  colonne aux prix constants ; golden re-capturé (3 lignes).
- ~~Bloquant avant rendu en CI : push du socle~~ : fait (socle a7d9ac0, verrou relevé) ;
  `socle-verifier-tout --tout` OK sans `--with-editable`.
- 2026-12-07 : en-tête « Recettes fiscales » au lieu de « Rendement » (`libelles` du rattachement
  `tva`, socle `Rattachement.libelles`) ; golden re-capturé.
- Reste : les citations [@bceaoeden] et [@ansd2024cn] sont passées dans la prose (les sources du
  bloc viennent de la colonne `source` du cache, sans clé bibliographique).
