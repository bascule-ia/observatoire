#!/usr/bin/env python3
"""Flux Atom FR et EN des entrées récentes (mêmes entrées que « Entré dans l'observatoire » de l'accueil).

Appelé à la fin de accueil_vivant.py ; peut aussi se lancer seul : python3 -B echanges/outils/construire_flux.py
"""
import json, pathlib
from html import escape

DIST = pathlib.Path(__file__).resolve().parents[2] / 'dist'
SITE = 'https://bascule-ia.org'


def entrees(nom):
    texte = (DIST / nom).read_text(encoding='utf-8')
    donnees, _ = json.JSONDecoder().raw_decode(texte.split('BASCULE_ACCUEIL=', 1)[1].split(',"L":', 1)[0] + '}')
    return donnees['nv']


def flux(nv, langue, accueil, chemin, titre, sous_titre):
    lignes = ['<?xml version="1.0" encoding="utf-8"?>',
              f'<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{langue}">',
              f'<title>{titre}</title>', f'<subtitle>{sous_titre}</subtitle>', f'<id>{SITE}{accueil}</id>',
              f'<link href="{SITE}{accueil}"/>', f'<link rel="self" type="application/atom+xml" href="{SITE}{chemin}"/>',
              f'<updated>{max(n["j"] for n in nv)}T12:00:00Z</updated>', '<author><name>Clément Richin</name></author>']
    for n in nv:
        url = SITE + n['u']
        deux_points = ' : ' if langue == 'fr' else ': '
        lignes.append(f'<entry><title>{escape(n["t"])}</title><id>{url}#{n["j"]}</id><link href="{url}"/>'
                      f'<updated>{n["j"]}T12:00:00Z</updated><category term="{escape(n["k"])}"/>'
                      f'<summary>{escape(n["k"] + deux_points + n["t"])}</summary></entry>')
    (DIST / chemin.lstrip('/')).write_text('\n'.join(lignes) + '\n</feed>\n', encoding='utf-8')


def construire():
    flux(entrees('accueil-vivant-data.js'), 'fr', '/', '/flux.xml', 'Bascule IA : mises à jour',
         'Observatoire gratuit des effets de l’IA')
    flux(entrees('accueil-vivant-data-en.js'), 'en', '/en', '/en/flux.xml', 'Bascule IA: updates',
         'Free observatory of the effects of AI')


if __name__ == '__main__':
    construire()
