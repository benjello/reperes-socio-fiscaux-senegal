# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl"]
# ///
"""Rafraîchit les instantanés du PIB nominal depuis les classeurs Excel de l'ANSD, base par base.

Écrit deux séries distinctes (jamais raccordées) dans `data/seriescache/` :

- `sn-pib-nominal` : **base 2014**, 1999-2023 (2023 semi-définitif) — classeur
  `CN_Edition_1999_2023_vf.xlsx` (ANSD, déc. 2024), feuille « Edition », ligne
  « =PRODUIT INTERIEUR BRUT » du bloc à prix courants (milliards de FCFA).
- `sn-pib-nominal-base2021` : **base 2021**, 2014-2025 (2014-2020 rétropolés, 2025 provisoire) —
  classeur `Tableaux-publication_CN2025_provisoire_MAJ_1_22-09-2026.xlsx` (ANSD, sept. 2026),
  feuille « Ressources et emplois de B&S », ligne B.1 (millions de FCFA, convertis en milliards).

Les classeurs sont lus dans un dossier local (par défaut
`../sources-afrique-ouest/corpus/senegal/ansd/`, où ils ont été téléchargés le 2026-12-03 avec leurs
empreintes SHA-256) ; source : https://www.ansd.sn/Indicateur/comptes-nationaux-du-senegal-base-2021

    uv run scripts/ansd_pib.py [--dossier CHEMIN]
"""

import argparse
import csv
import re
from pathlib import Path

import openpyxl

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
DEFAUT = RACINE.parent / "sources-afrique-ouest" / "corpus" / "senegal" / "ansd"


def _annees(ligne) -> dict[int, int]:
    res = {}
    for i, c in enumerate(ligne):
        m = re.fullmatch(r"(\d{4})\*?", str(c).strip()) if c is not None else None
        if m:
            res[int(m.group(1))] = i
    return res


def base_2014(dossier: Path) -> list[tuple[int, float]]:
    ws = openpyxl.load_workbook(dossier / "CN_Edition_1999_2023_vf.xlsx",
                                read_only=True, data_only=True)["Edition"]
    entete = None
    for l in ws.iter_rows(values_only=True):
        lib = next((str(x) for x in l if isinstance(x, str)), "")
        if lib.startswith("En milliards de francs CFA courants"):
            entete = _annees(l)
        if lib.startswith("=PRODUIT INTERIEUR BRUT") and entete:
            return [(a, round(float(l[i]), 1)) for a, i in sorted(entete.items())]
    raise SystemExit("PIB base 2014 introuvable")


def base_2021(dossier: Path) -> list[tuple[int, float]]:
    f = next(dossier.glob("Tableaux-publication_CN2025_provisoire*.xlsx"))
    ws = openpyxl.load_workbook(f, read_only=True, data_only=True)["Ressources et emplois de B&S"]
    entete = None
    for l in ws.iter_rows(values_only=True):
        if entete is None and len(_annees(l)) > 5:
            entete = _annees(l)
        if entete and any(str(c).strip() == "B.1" for c in l if c is not None):
            return [(a, round(float(l[i]) / 1000, 1)) for a, i in sorted(entete.items())
                    if isinstance(l[i], (int, float))]
    raise SystemExit("PIB base 2021 introuvable")


def ecrire(serie: str, points, base: str, source: str) -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    with (CACHE / f"{serie}.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["periode", "valeur", "base", "source"])
        for a, v in points:
            w.writerow([a, f"{v:.1f}", base, source])
    print(f"{serie}: {points[0][0]}-{points[-1][0]} ({len(points)} ans)")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--dossier", type=Path, default=DEFAUT)
    a = p.parse_args()
    ecrire("sn-pib-nominal", base_2014(a.dossier), "2014",
           "ANSD, comptes nationaux 1999-2023 (édition déc. 2024)")
    ecrire("sn-pib-nominal-base2021", base_2021(a.dossier), "2021",
           "ANSD, comptes nationaux base 2021, 2014-2025 (sept. 2026)")


if __name__ == "__main__":
    main()
