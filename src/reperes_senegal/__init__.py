"""Repères socio-fiscaux du Sénégal — construit sur le cœur `socle`.

Ne contient que le spécifique Sénégal (code pays EDEN, schéma du JO, registre, catalogue) ; toute
la mécanique générique (collecte, connecteurs, modèles) vient de `socle`.
"""

from . import pays

__version__ = "0.1.0"
__all__ = ["pays"]
