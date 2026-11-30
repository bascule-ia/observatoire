# -*- coding: utf-8 -*-
"""Chemins relatifs du manifeste : une seule forme, avec des barres obliques, quel que soit le système.
La comparaison des fichiers et de leurs empreintes reste exacte ; seule l'écriture du chemin est normalisée."""
import os, hashlib
def normaliser(chemin):
    """'a\\b\\c.txt', './a/b/c.txt' et 'a/b/c.txt' désignent le même fichier : renvoie 'a/b/c.txt'."""
    p = chemin.strip().replace('\\', '/')
    while p.startswith('./'): p = p[2:]
    return '/'.join(x for x in p.split('/') if x not in ('', '.'))
def chemin_local(racine, relatif): return os.path.join(racine, *normaliser(relatif).split('/'))
def lire_manifeste(fichier):
    M = {}
    for l in open(fichier, encoding='utf-8'):
        l = l.rstrip('\r\n')
        if not l.strip(): continue
        h, f = l.split(None, 1); f = f.lstrip('*')
        M[normaliser(f)] = h.lower()
    return M
def fichiers_presents(racine, exclus=('MANIFESTE-SHA256.txt',)):
    P = set()
    for d, sous, fs in os.walk(racine):
        sous[:] = [s for s in sous if s != '__pycache__']
        for f in fs:
            rel = normaliser(os.path.relpath(os.path.join(d, f), racine))
            if rel not in exclus and not rel.endswith('.pyc'): P.add(rel)
    return P
def empreinte(chemin): return hashlib.sha256(open(chemin, 'rb').read()).hexdigest()
def controler(racine, fichier_manifeste='MANIFESTE-SHA256.txt'):
    """Renvoie (manquants, en_trop, empreintes_differentes) : trois listes vides si tout est conforme."""
    M = lire_manifeste(os.path.join(racine, fichier_manifeste)); P = fichiers_presents(racine, exclus=(fichier_manifeste,))
    manquants = sorted(set(M) - P); en_trop = sorted(P - set(M)); differents = sorted(f for f in set(M) & P if empreinte(chemin_local(racine, f)) != M[f])
    return manquants, en_trop, differents
