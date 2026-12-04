"""Tests du dépôt Sénégal — valident que le spécifique pays tient sur le cœur, sans réseau."""

from pathlib import Path

from socle.registre import charger, filtrer
from socle.serie import charger_catalogue

from reperes_senegal import pays
from reperes_senegal.eden_sn import extraire_serie  # import vérifie le câblage avec le cœur

RACINE = Path(__file__).resolve().parent.parent


def test_registre_senegal_valide():
    data = charger(RACINE / "sources" / "registre.yml")
    assert "senegal" in data
    verifiees = filtrer(data, statut="verifie")
    noms = {e["nom"] for e in verifiees}
    assert "BCEAO EDEN" in noms and "ANSD" in noms


def test_catalogue_valide():
    series = charger_catalogue(RACINE / "catalog.yml")
    ids = {s.id for s in series}
    assert {"sn.pib_nominal", "sn.tofe", "sn.ipc"} <= ids
    # toute série dont une source est EDEN a un tableau EDEN associé
    for s in series:
        if any("EDEN" in src.nom for src in s.sources):
            assert s.id in pays.TABLEAUX_EDEN, s.id


def test_pays_constantes():
    assert pays.ISO == "SN" and pays.CODE_EDEN == "K"


def test_cablage_eden():
    # la fonction existe et référence un idTab connu (pas d'appel réseau ici)
    assert callable(extraire_serie)
    assert pays.TABLEAUX_EDEN["sn.tofe"] == "2"
