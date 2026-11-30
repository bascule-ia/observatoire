# -*- coding: utf-8 -*-
import re, unicodedata, csv
def serre(s):
    """Compare sans espaces, césures ni variantes typographiques : contrôle de présence, pas de sens."""
    s = unicodedata.normalize('NFKC', s).replace('\xad', '')
    for a, b in (('’', "'"), ('“', '"'), ('”', '"'), ('–', '-'), ('—', '-'), ('‐', '-')): s = s.replace(a, b)
    return re.sub(r'[\s\-]+', '', s)
def ligne(texte, fragment):
    L = texte.split('\n'); f = serre(fragment)[:22]
    for i, l in enumerate(L):
        if f and f in serre(l): return i + 1
    for i in range(len(L)):
        if f and f in serre(' '.join(L[i:i + 3])): return i + 1
    return ''
def ecrire(chemin, entetes, lignes):
    with open(chemin, 'w', encoding='utf-8', newline='') as h:
        w = csv.writer(h, delimiter=';', lineterminator='\n'); w.writerow(entetes); w.writerows(lignes)
def lire(chemin):
    with open(chemin, encoding='utf-8', newline='') as h: L = list(csv.reader(h, delimiter=';'))
    return L[0], L[1:]
