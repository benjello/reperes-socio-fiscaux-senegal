# Backlog — plan « comptes nationaux » (macro)

Reports issus de la mise en place de la 2ᵉ perspective (`socle.plan`, page
`site/comptes-nationaux-plan.qmd`, `plan-macro.yml`).

## À faire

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
- **Changement de base 2021 (nov. 2025)** : le PIB en cache est en base 2014 ; prévoir une série
  PIB base 2021 et distinguer les ratios par base (ne pas raccorder à travers un rebasing).

## Notes d'environnement

- `socle.plan` n'est pas dans la version du socle épinglée par `uv.lock` (git) : build fait avec
  `uv pip install -e ../socle-socio-fiscal` + `uv run --no-sync`. À régénérer une fois le socle
  publié/épinglé à une révision contenant `socle.plan`.
