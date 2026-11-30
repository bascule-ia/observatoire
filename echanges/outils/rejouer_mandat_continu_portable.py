"""Adaptation de chemins Windows/POSIX pour le seul rejeu documentaire Fable.

Le lot original reste inchangé. Son contrôle M2 compare des chemins POSIX du
manifeste à os.path.relpath (antislashs sur Windows). Ce lanceur normalise ces
séparateurs, sans modifier les contenus ni les contrôles de sécurité du dépôt.
Usage : python -B ce_script.py <dossier-du-lot> <reference-observatoire.json>
"""
import os
import pathlib
import runpy
import sys

if __name__ == '__main__':
    lot = pathlib.Path(sys.argv[1]).resolve()
    reference = pathlib.Path(sys.argv[2]).resolve()
    script = lot / 'rejouer.py'
    original = os.path.relpath
    try:
        os.path.relpath = lambda *a, **k: original(*a, **k).replace('\\', '/')
        sys.argv = [str(script), str(reference)]
        runpy.run_path(str(script), run_name='__main__')
    finally:
        os.path.relpath = original
