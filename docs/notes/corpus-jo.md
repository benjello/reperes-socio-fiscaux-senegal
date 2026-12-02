# Corpus des JO cités — état au 2026-11-28

## Méthode

Balayage de `site/fr/*/*.qmd`, `site/fr/*/references.json` et `dispositifs/*.yml` (motifs
`J.O.`, `JO`, « Journal officiel », numéros à 2-5 chiffres, dates). Inventaire dédoublonné dans
`sources/citations-jo.yml`. **Aucun téléchargement effectué** (consigne : corpus supposé local) ;
recherche des fascicules en local uniquement (`~/projets`, `~`, motifs `*jo*.pdf`, `JO-*`,
`corpus/`, `PDFs-*`, `vie-publique*`).

## Inventaire (3 citations)

| JO n° | Date | Texte cité | Fichier local | Statut |
|---|---|---|---|---|
| 5476 | 11-07-1992 | Loi 92-40 (CGI 1992) | aucun | `a_telecharger` |
| 6706 | 31-12-2012 | Loi 2012-31 (CGI 2012, art. 173-178, 369) | aucun | `a_telecharger` |
| 7533 | 27-05-2022 | Loi 2022-19 (LFR 2022, art. 173) | aucun | `a_telecharger` |

## Résultats et trous

- **Aucun des trois fascicules cités n'est présent en local.** Seul JO sénégalais sur la
  machine : n° 7932 du 18-09-2026 (`corpus/senegal/jo/`), non cité, couche texte native
  (pdftotext : ~212 ko de texte). Aucune vérification outillée des citations n'a donc pu être
  faite : les trois citations restent **non vérifiées contre fascicule**.
- Faux amis écartés : `PDFs-legislation-tunisie/.../Jo05476.pdf`, `Ja06706.pdf`, `Ja07533.pdf`
  sont des JORT tunisiens homonymes.
- Hors champ : JO n° 4691 (exemple de scan dans `sources/registre.yml`), n° 7932 (exemple du
  connecteur).

## Reports (backlog)

1. Télécharger les 3 fascicules via `uv run reperes-sn-jo --page <url>` (pages à trouver sur
   vie-publique.sn, années 1992, 2012, 2022) vers `corpus/senegal/jo/`.
2. Vérifier ensuite la couche texte et la présence des lois citées (issues : `verifie`,
   `scan_sans_texte` — probable pour 1992 —, `non_trouve` = alerte de citation douteuse).
3. Mettre à jour `sources/citations-jo.yml` en conséquence.
