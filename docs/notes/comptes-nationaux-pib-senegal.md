# Note documentaire — Comptabilité nationale du Sénégal : PIB et bases successives

Statut : documentaire. Sources primaires (ANSD, BCEAO, AFRISTAT) privilégiées. Vérification : 2025 (accès web).
Remarque technique : plusieurs PDF ansd.sn ont refusé la lecture automatique (timeout) ; les faits
ci-dessous reposent sur les extraits indexés + la dépêche APS du communiqué ANSD. Marqués `[à ouvrir]`
les documents non ouverts intégralement.

## 1. Faits sourcés — chronologie des bases du PIB

**Chaque changement d'année de base est une rupture de série : les niveaux ne sont pas chaînables muettement.**

### Base 1999 (SCN 1993) — jusqu'en 2018
- Jusqu'en 2014/2018, le Sénégal publiait des comptes nationaux en **base 1999**, suivant le
  **Système de Comptabilité Nationale de 1993 (SCN 93)**. Séries disponibles 1980–2013.
  Source : *Senegal Data Portal / ANSD, « Indicateurs macro-économiques (1980-2014) »* :
  « Jusqu'en 2014, le Sénégal publiait des comptes nationaux de base 1999, suivant le SCN93. »
  (senegal.opendataforafrica.org) `[à ouvrir]`
- Niveau : PIB 2014 évalué à **7 555 milliards FCFA** en base 1999.
  Source : *Africa Check, « Sénégal : une augmentation de 30 % du PIB ? », 2018*
  (fr.africacheck.org/reports/augmentation-de-30-du-pib). `[à ouvrir — 403]`

### Base 2014 (SCN 2008) — publiée en 2018 (1er rebasing)
- **Projet de Rénovation des Comptes Nationaux (PRCN)** : nouvelle **année de base 2014**
  « en remplacement de celle de 1999 », conforme au **SCN 2008**, aux nomenclatures CITI rév. 4 /
  CPC rév. 2, au MBP6 et au MSFP 2001. Première publication septembre 2018.
  Source : *ANSD, « Synthèse des résultats du PRCN », 2018* (ansd.sn/.../Synthese_Resultats_PRCN_0.pdf). `[à ouvrir]`
- Effet : PIB 2014 **réévalué de +29,4 %**, ressorti à **9 775 milliards FCFA** (vs 7 555 Md en base 1999).
  Source : *ANSD, « Comptes nationaux rétropolés sur la période 1999-2013 », note d'analyse*
  (ansd.sn/.../Note_Analyse_Comptes_Retropoles_1999_2013_Vf.pdf) `[à ouvrir]` ; confirmé par
  *La Vie Sénégalaise / communiqué ANSD* (laviesenegalaise.com).
- **Rétropolation** des comptes sur **1999–2013** pour raccorder l'ancienne série SCN 93.
- Volumes chaînés avec **année de référence 2014**, branches NAEMA (AFRISTAT).
  Source : *ANSD, « Comptes nationaux trimestriels, PIB T4 2018 »* (ansd.sn/.../PIB_T4_2018_MAJ_26_4_19.pdf). `[à ouvrir]`

### Base 2021 (SCN 2008) — publiée le 25 novembre 2025 (2e rebasing)
- Passage en **base 2021 en remplacement de la base 2014**. Lancement des travaux annoncé par l'ANSD ;
  objectif : base 2021, comptes courants 2022, **rétropolation 2014–2020 (à finaliser en 2026)**.
  Sources : *ANSD, « Comprendre le Rebasing »* et *« l'ANSD lance les travaux... »* (ansd.sn).
- Effet : **PIB 2021 = 17 316 milliards FCFA** (base 2021) contre **15 261 milliards** (base 2014),
  soit **+13,5 % (+2 054,7 Md)**. Tertiaire 50,5 %→53,4 % ; secondaire 23,9 %→22,6 % ; taxes nettes
  10,0 %→8,7 %. Intègre transport informel, orpaillage, anacarde, hydraulique rurale, activités illégales.
  Source : *APS, dépêche du 25 nov. 2025 citant le communiqué ANSD (DG Abdou Diouf)*
  (aps.sn/le-rebasing-des-comptes-nationaux-du-senegal-...) ✓ **ouvert** ; confirmé *Ecofin, 27 nov. 2025*.

### Contexte (rebasing, appuis)
- Migration au **SCN 2008** « depuis 2018 », refonte du système via le module informatique **ERETES**.
  Source : *ANSD, Newsletter « Le changement d'année de base », Bulletin PHAREN n°18, mai 2024*
  (ansd.sn/.../pharen018.pdf) `[à ouvrir]`.
- **AFRISTAT** a appuyé l'implantation d'ERETES au Sénégal (comptabilité nationale UEMOA).
  Source : *AFRISTAT, ps1001_eretes.pdf* et *Projet comptes nationaux SCN93 UEMOA* (afristat.org).
- Norme : « l'année de base devrait être changée au plus une fois tous les dix ans » (ANSD, via APS).

## 2. Où récupérer les séries
- **ANSD** : portail « Comptes nationaux du Sénégal (base 2021) » ; Situation Économique et Sociale (SES) ;
  comptes trimestriels (PIB). ansd.sn/Indicateur/comptes-nationaux-du-senegal-base-2021.
- **Senegal Data Portal** (ANSD/Knoema) : séries base 1999 1980-2014. senegal.opendataforafrica.org.
- **BCEAO — base EDEN** : rubrique « Comptes nationaux », PIB des pays UEMOA. edenpub.bceao.int
  (dictionnaire : EDEN_DICTIONNAIRE_VARIABLES.pdf). Profondeur : à vérifier par série.

## 3. Références CSL-JSON (à coller)
```json
[
  {"id":"ansd2018prcn","type":"report","author":[{"literal":"ANSD"}],"title":"Synthèse des résultats du Projet de Rénovation des Comptes Nationaux (PRCN) — base 2014","issued":{"date-parts":[[2018]]},"publisher":"Agence nationale de la statistique et de la démographie","URL":"https://www.ansd.sn/sites/default/files/2022-11/Synthese_Resultats_PRCN_0.pdf"},
  {"id":"ansd2018retro","type":"report","author":[{"literal":"ANSD"}],"title":"Comptes nationaux rétropolés sur la période 1999-2013 — note d'analyse","issued":{"date-parts":[[2018]]},"publisher":"ANSD","URL":"https://www.ansd.sn/sites/default/files/2022-11/Note_Analyse_Comptes_Retropoles_1999_2013_Vf.pdf"},
  {"id":"ansd2024pharen","type":"article-magazine","author":[{"literal":"ANSD"}],"title":"Le changement d'année de base des comptes nationaux","container-title":"Bulletin trimestriel PHAREN n°18","issued":{"date-parts":[[2024,5]]},"URL":"https://www.ansd.sn/sites/default/files/2024-05/pharen018.pdf"},
  {"id":"aps2025rebasing","type":"article-newspaper","author":[{"literal":"Agence de Presse Sénégalaise"}],"title":"Le rebasing des comptes nationaux du Sénégal a entraîné une modification des agrégats macroéconomiques, selon l'ANSD","issued":{"date-parts":[[2025,11,25]]},"URL":"https://aps.sn/le-rebasing-des-comptes-nationaux-du-senegal-a-entraine-une-modification-des-agregats-macroeconomiques-selon-lansd/"},
  {"id":"africacheck2018pib","type":"webpage","author":[{"literal":"Africa Check"}],"title":"Sénégal : une augmentation de 30 % du PIB ?","issued":{"date-parts":[[2018]]},"URL":"https://fr.africacheck.org/reports/augmentation-de-30-du-pib/"},
  {"id":"bceaoeden","type":"dataset","author":[{"literal":"BCEAO"}],"title":"Base de données économiques et financières (EDEN) — Comptes nationaux","URL":"https://edenpub.bceao.int/"}
]
```

## 4. Notions à glossaire (FR)
- **Année de base (année de référence)** : année dont les prix et la structure servent à construire les
  volumes et à pondérer les agrégats des comptes nationaux.
- **Changement de base / rebasing** : révision périodique (idéalement ≤ 10 ans) des méthodes, nomenclatures
  et sources ; crée une rupture de niveau (ici +29,4 % en 2014, +13,5 % en 2021).
- **SCN 1993 / SCN 2008** : systèmes onusiens de comptabilité nationale ; le Sénégal est passé du SCN 93
  (base 1999) au SCN 2008 (bases 2014 puis 2021).
- **PIB nominal (valeur, prix courants) vs volume (prix chaînés)** : le volume neutralise l'inflation ;
  la croissance se lit en volume, le niveau en valeur.

## 5. Lacunes (à sourcer)
- **Bases antérieures à 1999** (existence d'une base 1987 ?) : non sourcé. Chercher dans SES ANSD/DPS anciennes.
- **Dates exactes de publication** base 2014 (jj/mm/2018) et base 2021 (communiqué PDF) : ouvrir les PDF ANSD
  non lus (`Synthese_Resultats_PRCN`, `pharen018`, communiqué base 2021 sur ansd.sn).
- **Profondeur réelle des séries EDEN/BCEAO** par base : à vérifier dans edenpub.bceao.int.
- **Période exacte couverte par la base 2021** et état de la rétropolation 2014-2020 (finalisation 2026).
- Confirmer le chiffre PIB 2014 base 1999 (7 555 Md) sur source primaire ANSD (Africa Check = secondaire).
