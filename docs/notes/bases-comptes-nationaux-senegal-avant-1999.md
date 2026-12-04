# Bases des comptes nationaux du Sénégal avant 1999

Note documentaire. Objectif : compléter, vers le passé, la chronologie des années de base du PIB
sénégalais (déjà établies : base 1999 → base 2014 → base 2021). Cette note ne couvre que **ce qui
précède 1999**. Vérifié le 2026-11-30.

## 1. Faits sourcés

**Base 1987, SCN 1968 — [ÉTABLI].** En juin 2000, un expert d'AFRISTAT se rend à Dakar « pour
finaliser les comptes de l'année 1997 **dans la base 1987 selon le SCN68** », à la demande de la
**Direction de la prévision et de la statistique du Sénégal (DPS)**. C'est donc la base 1987,
établie selon le Système de comptabilité nationale de 1968, qui était encore en vigueur pour les
comptes courants sénégalais jusqu'au passage à la base 1999.
Source : AFRISTAT, *Rapport d'activités 2000*, §95 (DPS = Direction de la prévision et de la
statistique, Dakar).

**Producteur : la DPS, avant l'ANSD — [ÉTABLI].** Les comptes étaient produits par la DPS
(héritière de la Direction de la statistique). La BnF enregistre l'organisme « Sénégal. Direction
de la prévision et de la statistique » (notice datée 1988). L'ANSD lui a succédé (création par la
loi n° 2004-21, opérationnelle en 2005) — *date exacte à confirmer sur texte officiel*.
Sources : BnF data ; AFRISTAT 2000.

**Passage à la base 1999 (SCN 1993) — [ÉTABLI].** Le remplacement de la base 1987 par la base 1999
s'inscrit dans le projet régional AFRISTAT d'implantation du SCN 1993 et du module ERETES (installé
physiquement début 2000 dans plusieurs États, dont les travaux sénégalais sur l'année 1997). La
série « base 1999 / SCN93 » publiée ensuite couvre **1980-2014** (rétropolée). Contexte : appui
international (AFRISTAT, FMI, coopération française) après les années d'ajustement structurel.
Sources : AFRISTAT 2000 ; Senegal Data Portal (ANSD).

**Comptes nationaux depuis 1959 — [ÉTABLI].** Des comptes nationaux sénégalais existent depuis
l'indépendance : la Banque mondiale publie en 1973 une série « Gross Domestic Product at current
prices, 1959-1971 » et « at 1971 prices, 1959-1971 ». Cela atteste d'un PIB calculé dès 1959, avec
une valorisation **aux prix de 1971** (base de volume 1971), produite par le service statistique
sénégalais. *La qualification formelle « année de base 1971 » au sens SCN reste à confirmer.*
Source : World Bank, *The Economy of Senegal*, Vol. V (Statistical Appendix), Report n° 212-SE,
15 août 1973, tableaux 2.1 et 2.2.

**Contexte méthodologique régional — [CONTEXTE, non spécifique au Sénégal].** Pour l'Afrique
francophone, la trajectoire type est SCN 1948 → SCN 1968 → SCN 1993. L'INSEE l'illustre pour le
Cameroun (comptes 1959, puis SCN 1968 pour la série 1971/72 à 1988/89). **Ne pas transposer ces
dates au Sénégal** sans source sénégalaise : elles ne valent ici que comme repère de périodisation.
Source : INSEE Méthodes n° 125, session 3.

## 2. Étapes prêtes pour `socle.dispositif` (à insérer avant la base 1999 dans `dispositifs/pib.yml`)

```yaml
# À placer AVANT l'étape « base 1999 (SCN 1993) ». Ordre chronologique croissant.
- periode: 1959/1971
  nature: base_comptes_nationaux
  intitule: Premiers comptes nationaux, PIB aux prix de 1971 (série 1959-1971)
  producteur: Service / Direction de la statistique du Sénégal
  statut: etabli
  reserve: qualification formelle « année de base 1971 » à confirmer
  textes:
    - World Bank, The Economy of Senegal, Vol. V, Report 212-SE, 1973, tableaux 2.1-2.2

- periode: 1972/1989
  nature: base_comptes_nationaux
  intitule: Bases intermédiaires sous SCN 1968 (entre la série aux prix 1971 et la base 1987)
  producteur: Direction de la statistique / DPS
  statut: a_reconstituer
  reserve: aucune source en ligne ; existence et années de base précises à retrouver

- periode: 1990/2001
  nature: base_comptes_nationaux
  intitule: Base 1987, selon le SCN 1968
  producteur: Direction de la prévision et de la statistique (DPS)
  statut: etabli
  note: encore utilisée en 2000 pour boucler les comptes de l'année 1997
  textes:
    - AFRISTAT, Rapport d'activités 2000, §95
```

## 3. Références (CSL-JSON)

```json
[
  {"id":"afristat2000","type":"report","title":"Rapport d'activités 2000","author":[{"literal":"AFRISTAT"}],"issued":{"date-parts":[[2001]]},"publisher":"Observatoire économique et statistique d'Afrique subsaharienne","URL":"https://afristat.org/wp-content/uploads/2022/02/rapact2000.pdf","accessed":{"date-parts":[[2026,11,30]]}},
  {"id":"wb1973senegal","type":"report","title":"The Economy of Senegal, Volume V: Statistical Appendix","author":[{"literal":"World Bank"}],"number":"212-SE","issued":{"date-parts":[[1973,8,15]]},"publisher":"IBRD/IDA, Western Africa Regional Office","URL":"https://documents1.worldbank.org/curated/en/702271468107085725/txt/multi0page.txt","accessed":{"date-parts":[[2026,11,30]]}},
  {"id":"ansdprcn","type":"report","title":"Projet de rénovation des comptes nationaux (PRCN) — Synthèse des résultats (base 2014)","author":[{"literal":"ANSD"}],"publisher":"Agence nationale de la statistique et de la démographie","URL":"https://www.ansd.sn/sites/default/files/2022-11/Synthese_Resultats_PRCN_0.pdf","accessed":{"date-parts":[[2026,11,30]]}},
  {"id":"insee125","type":"report","title":"Insee Méthodes n° 125 — Problématique de la mise en place du SCN dans les pays africains (session 3)","author":[{"literal":"INSEE"}],"URL":"https://www.insee.fr/fr/statistiques/fichier/2572185/imet125-d-session-3-problematique-de-la-mise-en-place-du-scn-dans-les-pays-africains.pdf","accessed":{"date-parts":[[2026,11,30]]}},
  {"id":"bnfdps","type":"webpage","title":"Sénégal. Direction de la prévision et de la statistique (1988)","author":[{"literal":"Bibliothèque nationale de France"}],"URL":"https://data.bnf.fr/en/ark:/12148/cb12268790p","accessed":{"date-parts":[[2026,11,30]]}},
  {"id":"sdp1999","type":"dataset","title":"Indicateurs macro-économiques (1980-2014) — comptes nationaux base 1999 (SCN93)","author":[{"literal":"ANSD / Senegal Data Portal"}],"URL":"https://senegal.opendataforafrica.org/oabkope/indicateurs-macro-%C3%A9conomiques-1980-2014","accessed":{"date-parts":[[2026,11,30]]}}
]
```

## 4. Lacunes et où chercher

- **Bases entre 1971 et 1987 (SCN 1968)** : non documentées en ligne. Chercher dans les *Comptes
  économiques du Sénégal* annuels de la DPS (années 1970-1980), les *Situation économique du Sénégal*
  et les annuaires statistiques — Archives nationales du Sénégal, bibliothèque de l'ANSD, fonds INSEE
  et coopération française (Ministère de la Coopération).
- **Date formelle d'adoption de la base 1999** (année de bascule officielle, sans doute 2000-2002) :
  à retrouver dans un document méthodologique ANSD/DPS de l'époque, non localisé en ligne.
- **Statut « année de base 1971 »** : vérifier si 1971 était une vraie base ou seulement l'année de
  valorisation retenue par la Banque mondiale. Source primaire DPS à rechercher.
- **Succession DPS → ANSD** : confirmer la loi n° 2004-21 et la date d'effet sur le *Journal officiel*
  (vie-publique.sn).
- **BCEAO / AFRISTAT** : notes de comptabilité nationale régionales des années 1990 pouvant dater le
  passage SCN68 → SCN93 au Sénégal.
```

## 5. Confrontation EDEN (BCEAO) / Banque mondiale — 2026-12-04

PIB nominal (Md FCFA) : EDEN via DBnomics (`BCEAO`, tableau 3, code `KKKSR1015A0BP`), millésimes
2021-11-04 (« ancien ») et 2025-03-19 (« nouveau »), contre WDI `NY.GDP.MKTP.CN` (API Banque mondiale).
Détail et scripts : `sources-afrique-ouest/docs/notes/backlog-stats.md`.

| Année | EDEN ancien | EDEN nouveau | WDI |
|---|---|---|---|
| 1985 | 1 158 | 1 158 | 1 716 |
| 1989 | 1 476 | 1 476 | 2 031 |
| 1990 | 1 987 | 2 139 | 2 012 |
| 1995 | 3 122 | 3 010 | 3 158 |
| 1998 | 3 791 | 3 810 | 3 838 |
| 1999 | 4 065 | 4 058 | 4 058 |

- **1960-1989 dans EDEN** : un niveau inférieur d'environ un tiers à celui de la Banque mondiale
  (rapport WDI/EDEN de 1,48 en 1985, de 1,63 en 1960), puis un saut de +45 % entre 1989 et 1990. On lit donc une
  **ancienne base non raccordée** (base 1987 ou antérieure, SCN 1968 ?), alors que la Banque mondiale
  rétropole sans rupture. **[À QUALIFIER]** : ne pas enchaîner ce segment à la suite.
- **1990-1998** : la Banque mondiale est proche de l'**ancien** segment EDEN (1990 : 2 012 contre 1 987),
  sans doute la série base 1999 / SCN 93 de 1980-2014 (Senegal Data Portal, encore derrière Cloudflare
  le 2026-12-04, non ouvert). Le segment révisé en 2022 (base 2014) s'en écarte de façon irrégulière
  (−6 % en 1990, +7 % en 1994) : rétropolation BCEAO ou ANSD de méthode inconnue.
- **1999** : les trois sources concordent (base 2014 de l'ANSD).
