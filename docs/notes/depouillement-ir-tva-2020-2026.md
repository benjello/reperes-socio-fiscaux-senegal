# Dépouillement hors ligne : IR et TVA du Sénégal (2020-2026)

Date : 2026-12-03. Travail entièrement hors ligne : PDF locaux `~/projets/jo-senegal/<année>/`
et index FTS5 `corpus_cache.db` (`textes_fts(fascicule, texte)`, clés `senegal-<année>-<numéro>`).
Pages localisées avec `pdftotext … | grep -n`, lues avec `pdftotext -f N -l N`. Fascicules
scannés : rasterisation `pdftoppm` (200 dpi) et `tesseract -l fra` **dans /tmp, hors index et sans
toucher aux PDF** ; tout fait tiré d'un OCR a été **vérifié à l'œil sur l'image de la page**.
Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`.

## Couverture du corpus (contrainte majeure)

| Année | Fascicules indexés | Scans sans texte | Trous (numéros absents) |
|---|---|---|---|
| 2020 | 133 | 1 | 7331 |
| 2021 | 102 | 0 | — |
| 2022 | 95 | 0 | 7535 |
| 2023 | 99 | 4 (dont 7686 du 23-12-2023) | 7646, 7681 |
| 2024 | 55 | 45 (janvier-septembre surtout) | 7692, 7699, 7702, 7720, 7734, 7735, 7759, 7769 |
| 2025 | 4 | 55 (quasi toute l'année) | 7817, **7857-7871 (oct.-déc. 2025)** |
| 2026 | 41 (couche texte d'OCR médiocre) | 10 (juin-juillet) | 7874, 7899, **7922-7938 (juil.-oct. 2026)** |

La loi de finances pour 2020 (loi n° 2019-17 du 20 décembre 2019) est publiée en 2019 :
hors corpus local (le corpus saute de 2015 à 2020).

## Requêtes FTS utilisées

- `"portant loi de finances"` (≥ 2020) → 17 fascicules ; recensement des LFI/LFR 2020-2024.
- `NEAR(modifiant "code général des impôts", 5)`, `NEAR(modification "code général des impôts", 8)`
  → 7337, 7383, 7437, 7533, 7585 ; `"code général des impôts" OR "taxe sur la valeur ajoutée" OR
  "impôt sur le revenu"` (≥ 7688) → seulement 7849 et 7931 (2024-2026 très mal couverts).
- `"article 173"`, `"article 174"`, `"charges de famille"`, `"charge de famille"`, `"quotient
  familial"`, `"nombre de parts"`, `"réductions d impôt"` → seul 7533 touche le CGI (les autres
  occurrences : conventions fiscales 7315/7534, pensions 7501, code du travail 2026).
- `NEAR(tva 18, 6)`, `NEAR(taux tva, 4)`, `"taux réduit"`, `"article 369"`, `"article 380"` →
  taux de 18 % cité par 7497 et 7626 ; « taux réduit » de TVA : **aucune occurrence** 2020-2026.
- `ordonnance AND "code général des impôts" AND (covid OR pandémie)` → 7305 (ordonnance 002-2020).
- Scans : OCR des pages 1-2 (sommaire) des **112 fascicules scannés** 2023-2026, puis recherche
  `loi n°|ordonnance n°|finances pour|rectificative|code général des impôts` → LF 2025 (7800),
  LFR 2025 (7835), loi 2025-17 modifiant le CGI (7853) ; aucune autre loi fiscale.

## Fascicules lus (18 en lecture ciblée, + 112 sommaires de scans)

| Fascicule | Texte | Pages JO (pdf) | Constat IR / TVA |
|---|---|---|---|
| 7305 (25-04-2020) | Ordonnance n° 002-2020 du 23-04-2020, mesures fiscales COVID-19 | 891-892 (19-20) | CGI art. 185 bis : subvention = retenues sur salaires dues dès mars 2020 (entreprises touchées) ; 634 bis/ter, 706 bis. Barème intact |
| 7308 (30-04-2020) | Ordonnance n° 004-2020 (prévisions budgétaires) | sommaire | Pas de disposition fiscale |
| 7337 (08-07-2020) | Ordonnance n° 07-2020 du 17-06-2020 (LFR 2020) | 1410 (8) | Art. 28 : CGI art. 361-27) (exonération TVA, énergies renouvelables) et art. 442. Ni taux de TVA ni IR |
| 7383 (24-12-2020) | Loi n° 2020-33 du 22-12-2020 (LF 2021) | 2171-2176 (7-12) | Art. 24-25 : prestations de l'hébergement touristique agréé et de la presse « non recherchées en paiement » de la TVA du 1-10-2020 au 31-12-2021 (p. 2171) ; art. 37 : CGI art. 171 (étalement des revenus exceptionnels, p. 2173). Barème intact |
| 7437 (09-07-2021) | Loi n° 2021-29 du 05-07-2021 (LFR 1 2021) | 855-860 (5-10) | Art. 25 modifié : **abroge l'art. 25 de la LF 2021** (fin de la TVA non recherchée, p. 855) ; art. 45-58 : obligations déclaratives, taxe sur les bouillons, etc. Ni IR ni taux TVA |
| 7477 (29-11-2021) | Loi n° 2021-37 du 22-11-2021 (LFR 2 2021) | articles 2-20 | Aucune disposition fiscale |
| 7484 (24-12-2021) | Loi n° 2021-42 du 20-12-2021 (LF 2022) | 2028-2029 (6) | Art. 20 : point f) ajouté à l'art. 380 (livraisons de lait pasteurisé) ; art. 21-22 : textiles, corps gras. Ni IR ni taux TVA |
| 7497 (12-02-2022) | Décret n° 2022-86 du 17-01-2022 (biocarburants) | 115 (13) | Art. 42-43 : structure de prix « TVA de 18 % » |
| 7533 (27-05-2022) | Loi n° 2022-19 du 27-05-2022 (LFR 2022) | 591-604 (1-14) | Art. 42 : art. 174-1, impôt plafonné à **43 %** (p. 597) ; art. 52 : art. 173, barème 0/20/30/35/37/**40/43 %** (p. 598-599) ; art. 63 : art. 361-5) et 26) (exonérations TVA, p. 601). Confirme le repère |
| 7585 (31-12-2022) | Loi n° 2022-22 du 19-12-2022 (LF 2023) | 1478-1482 (6-10) | Art. 19 : art. 361-1 (chambres des cliniques privées exclues de l'exonération) ; art. 24, 31 : TVA des services numériques (art. 363-4, 355 bis). Ni art. 173-174 ni taux |
| 7626 (12-05-2023) | Décret n° 2022-720 du 24-03-2022 (prix du gaz importé) | 601 (3) | Art. 22 : « en application de la directive n° 02/98/CM/UEMOA … un taux de TVA de 18 % » |
| 7687 (26-12-2023) | Loi n° 2023-18 du 15-12-2023 (LF 2024) | 1504-1510 (6-12) | Art. 34-35 : art. 355 et 355 bis (TVA numérique, p. 1508) ; art. 39 : art. 258, rémunérations occultes au taux de 43 % (p. 1509). Ni art. 173-174 ni taux |
| 7800 (13-01-2025), scan | Loi n° 2025-02 du 06-01-2025 (LF 2025) | 31-38 (1-8) | Art. 18 : abrogation de l'art. 185 bis ; art. 21 : de l'art. 634 ter ; art. 30 : art. 212 ter, retenue libératoire de 10 % sur prestations médicales (p. 36-37) ; art. 33-34 : art. 372 (point 3-e) et 393 (restitution du crédit de TVA). Ni art. 173-174 ni taux |
| 7835 (10-07-2025), scan | Loi n° 2025-10 du 08-07-2025 (LFR 2025) | 791-796 (1-6) | Titre II = art. 41-43 (hydrocarbures, décret d'avance, dettes) : aucune disposition fiscale |
| 7836 (12-07-2025), scan | (OCR complet, hit de sommaire) | — | Décrets d'organisation, états financiers : hors sujet |
| 7849 (13-09-2025) | Arrêté n° 021868 du 12-06-2025 | 1188 (18) | Création du Comité de coordination de la **réforme du CGI** |
| 7853 (02-10-2025), scan | Lois n° 2025-17 et 2025-18 du 27-09-2025 | 1272-1274 (14-16) | 2025-17 : jeux de hasard (20 %), transferts d'argent (0,5 %), alcools (65 %/40 %), tabacs (100 %), timbre. Ni IR des personnes ni taux de TVA. 2025-18 : téléphones « recherchés en paiement … de la TVA » à l'importation |
| 7873 (08-01-2026) | Loi n° 2025-19 du 22-12-2025 (LF 2026) | 15-20 (1-6) | Titre II = art. 19-26 (droit de sortie cajou, dépenses, hydrocarbures, saisie-attribution, parapublic) : **aucune modification du CGI** |

## Constats

1. **Barème IR après 2022 : aucune modification** dans le corpus. Le barème de la LFR 2022
   (art. 52) et le plafond de 43 % (art. 42) restent en vigueur pour les revenus 2023-2026 :
   ni la LF 2023, ni la LF 2024, ni la LF 2025, ni la LFR 2025, ni la loi 2025-17, ni la LF 2026
   ne touchent les art. 173-174. Les seules retouches de l'IR des personnes sont latérales :
   art. 171 (LF 2021), art. 258 à 43 % (LF 2024), retenue libératoire art. 212 ter (LF 2025),
   subvention COVID art. 185 bis (2020, abrogée en 2025).
2. **Réductions pour charges de famille / plafond (art. 174)** : seul changement 2020-2026, le
   plafond porté à 43 % du revenu imposable (LFR 2022, art. 42, p. 597). Aucune modification
   des réductions elles-mêmes (le terme « quotient familial » n'apparaît dans aucun texte).
3. **TVA** : le taux normal de 18 % est cité expressément en 2022 (deux décrets) ; aucune loi de
   finances ou loi fiscale 2020-2026 ne modifie le taux normal ou le taux réduit. Le **taux réduit
   de 10 %** n'apparaît dans **aucun** fascicule 2020-2026 : sa confirmation dépend toujours du
   CGI 2012 (JO 6706, scan sans texte). Seule mesure touchant l'hébergement touristique : la
   TVA « non recherchée » d'octobre 2020, abrogée par la LFR du 5 juillet 2021.
4. **Pagination** : le repère citait la loi 2022-19 « p. 591 » (début de la loi) ; l'art. 173
   est p. 598-599 et l'art. 174 p. 597 — précisé dans `impot-revenu.yml` et `citations-jo.yml`.
5. Curiosités de texte : la LFR 2022 annonce modifier « les points 1 et 2 de l'article 173 »
   mais numérote le texte réécrit « 3. » (p. 598) ; elle date la LF 2022 tantôt du 20, tantôt
   du 30 décembre 2021 (art. 1er et 2) — le JO 7484 donne le 20 décembre ; le sommaire du JO
   7800 date la LF 2025 du « 05 janvier », le titre et la signature du 06 janvier 2025.

## Reports et lacunes (→ backlog)

- **Taux réduit de TVA (10 %) et art. 369** : non vérifiables dans le corpus 2020-2026 ; OCR du
  CGI 2012 (JO 6706, scan) nécessaire, avec vérification visuelle.
- **Date d'effet du barème 2022** : la loi 2022-19 n'en fixe pas pour les art. 173-174 ; le
  repère retient les revenus 2022 (`date_effet: 2022-01-01`) — à confirmer (circulaire DGID ?).
- **Fascicules manquants** non téléchargés : 7857-7871 (oct.-déc. 2025) et 7922-7938
  (juil.-oct. 2026) — une loi fiscale de fin 2025 ou une LFR 2026 pourrait s'y trouver ;
  téléchargement soumis à l'accord humain.
- **Scans 2024-2026** : seuls les sommaires (p. 1-2) ont été lus par OCR ; une loi publiée plus
  loin qu'en page 2 du sommaire échapperait au sondage. OCR complet du corpus
  (`socle-corpus ocr`) recommandé pour 2024-2026.
- **LF 2020** (loi 2019-17) et **LFR 2020** hors ordonnance 07-2020 : corpus 2019 absent.
- Non traités au-delà de ce qui est cité : les retenues sur revenus de capitaux mobiliers (taux
  réécrits dans le même art. 173 par la LFR 2022, p. 599) et le détail des exonérations de TVA
  (art. 361).

## Complément — fascicules absents (vérifié le 2026-12-03)
Le listing de vie-publique.sn ne publie pour 2025 que les n°7797-7856 et, pour 2026, 51 des
68 numéros de la plage 7872-7939. Les n°7857-7871 (oct.-déc. 2025) et les trous de 2026 sont
**absents de la source en ligne**, pas du moissonnage (sondage rafraîchi : 0 nouveau fascicule).

## Complément — relecture sur textes complets (OCR ciblé, 2026-12-03)
Repérage par sommaires des 115 scans 2020-2026 (`socle-corpus ocr --sommaires 2`), puis OCR
complet de 14 fascicules fiscaux. Confirmations : aucun changement du barème (art. 173) ni des
taux de TVA (art. 369) dans les fascicules 2023-2024 ; la LF 2025 (JO 7800) institue l'art.
212 ter (retenue libératoire de 10 % sur les honoraires médicaux, p. 37 — taux vérifié à l'œil).
Art. 369 du CGI 2012 (JO 6706, p. 1525) désormais lu sur le texte : 18 %, réduit 10 %.
