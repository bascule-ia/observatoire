# -*- coding: utf-8 -*-
"""Contrôles : cohérence des tables et présence du nom dans l'extrait joint. Les pages elles-mêmes ne sont pas jointes : leur empreinte est donnée.
Aucun contrôle ne revérifie une page en ligne ni ne valide qu'une personne occupe encore la fonction."""
import os, sys, re, unicodedata
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'methode')); import outils as o, chemins
n = lambda s: re.sub(r'\s+', ' ', ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower().replace('-', ' '))
R = []; m, s, x = chemins.controler(ICI); R.append(('PRÉSENCE', 'P1 fichiers conformes au manifeste', not (m or s or x)))
E, T = o.lire(os.path.join(ICI, 'TITULAIRES-VERIFIES.csv')); av = [t for t in T if t[16].startswith('nom et fonction')]
R.append(('PRÉSENCE', 'P2 le nom figure dans l’extrait joint pour chaque ligne « nom et fonction retrouvés » (%d)' % len(av), all(n(t[5]) in n(t[14]) for t in av)))
R.append(('COHÉRENCE', 'H1 aucune proposition « conserver le nom » sans nom et fonction retrouvés', all(t[16].startswith('nom et fonction') for t in T if t[17].startswith('conserver'))))
R.append(('COHÉRENCE', 'H2 la date saisie au registre n’est jamais utilisée comme date de source', all(t[13] == '' or 'adresse' in t[13] or 'texte' in t[13] for t in T)))
E, A = o.lire(os.path.join(ICI, 'PAR-ACTEUR-ET-PERSONNE.csv')); R.append(('COHÉRENCE', 'H3 une ligne par couple acteur-personne (%d)' % len(A), len({(a[0], a[2]) for a in A}) == len(A)))
for a, b, c in R: print(('OK    ' if c else 'ÉCHEC ') + '[' + a + '] ' + b)
print('SENS : aucun contrôle automatique.'); sys.exit(0 if all(r[2] for r in R) else 1)
