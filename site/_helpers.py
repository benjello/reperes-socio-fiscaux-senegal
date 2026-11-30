"""Aides communes aux pages du site : localiser la racine du dépôt."""

from pathlib import Path


def racine() -> Path:
    """Racine du dépôt (répertoire contenant catalog.yml), quel que soit le cwd de rendu."""
    p = Path.cwd()
    for c in [p, *p.parents]:
        if (c / "catalog.yml").exists():
            return c
    raise RuntimeError("racine du dépôt introuvable (catalog.yml absent)")
