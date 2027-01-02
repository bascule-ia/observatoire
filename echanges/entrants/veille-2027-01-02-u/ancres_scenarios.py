#!/usr/bin/env python3
"""Renvois fonction -> scénarios : si la fiche n'est pas affichée (liste limitée aux 30 premiers),
le lien va vers la page du scénario au lieu d'une ancre sans cible. Idempotent."""
from pathlib import Path

RACINE = Path(__file__).resolve().parents[3] / "dist" / "analyses"
AVANT = """return '<a href="#'+e.id.toLowerCase()+'"><code>'"""
APRES = """var id=e.id.toLowerCase();return '<a href="'+(document.getElementById(id)?'#':'%s')+id+(document.getElementById(id)?'':'.html')+'"><code>'"""

for nom, dossier in (("A-fonctions", "/scenarios/"), ("analyse-complete-fr", "/scenarios/"),
                     ("A-functions-en", "/en/scenarios/"), ("analyse-complete-en", "/en/scenarios/")):
    f = RACINE / f"{nom}.html"
    t = f.read_text(encoding="utf-8")
    nouveau = APRES % dossier
    if nouveau in t:
        print(nom, ": déjà fait")
        continue
    assert t.count(AVANT) == 1, f"{nom} : motif introuvable"
    f.write_bytes(t.replace(AVANT, nouveau).encode("utf-8"))
    print(nom, ": corrigé")
