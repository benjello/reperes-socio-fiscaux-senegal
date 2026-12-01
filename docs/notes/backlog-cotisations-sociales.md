# Backlog — cotisations sociales & quotient familial

Ajouts (non committés, git laissé prêt pour relecture humaine) :

- Volume `fiscalite` : nouveau chapitre `_quotient_familial.qmd` (parts, art. 174-178 CGI ;
  barème de réduction pour charge de famille ; plafond 43 % loi 2022-19). Source **vérifiée**.
- Nouvelle partie « III. La protection sociale » / volume `cotisations-sociales`
  (`index.qmd`, `_ipres.qmd`, `_css.qmd`, `_glossaire.qmd`). Cadre : Code sécu loi 73-37.
- Glossaire : ajout `charge-de-famille`, `ipres`, `regime-cadres`, `css`, `smig`.
- `references.json` : `cgi2012` (fiscalite) ; `codesecu1973`, `cleiss2026` (cotisations-sociales).

## Trous / reports à traiter

- **Décrets sécu non consultés (`à reconstituer`).** Les taux/plafonds IPRES et CSS viennent du
  CLEISS (état 2026). Les **décrets/décisions** qui les fixent n'ont pas été ouverts : à reconstituer
  (dont le relèvement du plafond IPRES à 432 000 FCFA, décision CA du 25/02/2022 — *annoncée*,
  texte non vu).
- **Effectifs IPRES (`annonce`).** ≈567 000 cotisants, ≈111 000 pensionnés (2023) : chiffres de
  presse citant DST/ANSD, non vérifiés sur source primaire (l'ANSD refuse la lecture automatique).
  Cités une seule fois avec caveat explicite dans `_ipres.qmd`.
- **Cotisations sociales en % du PIB (`à reconstituer`).** Non trouvé : aucune série publiée.
- **Barème de réduction pour charge de famille.** Repris tel quel de la source vérifiée ; non
  branché au modèle OpenFisca (chapitre en tableaux markdown, sans import du modèle).
- **Glossaire partagé.** Les nouvelles entrées sont dupliquées dans les trois volumes (même
  mécanisme que l'existant) ; report socle déjà noté dans backlog-migration-multibook.md.

## État build

`socle-structurer` + render (fiscalite avec modèle, cotisations-sociales sans) + `socle-assembler`
OK. Aucune mention « openfisca » dans `site/_site`. `socle-deployer verifier --rendu` → **OK**.
