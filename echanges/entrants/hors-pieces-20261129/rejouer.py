# -*- coding: utf-8 -*-
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'methode')); import outils as o, chemins
m, s, x = chemins.controler(ICI); R = [('PRÉSENCE', 'P1 fichiers conformes au manifeste', not (m or s or x))]
E, L = o.lire(os.path.join(ICI, 'RECHERCHES-HORS-PIECES.csv'))
R.append(('PRÉSENCE', 'P2 chaque passage est relu dans la source jointe (%d)' % len(L), all(o.serre(l[5]) in o.serre(open(chemins.chemin_local(ICI, l[4]), encoding='utf-8', errors='replace').read()) for l in L)))
R.append(('CALCUL', 'C1 15 %% de 196,4 = %.1f' % (0.15 * 196.4), abs(0.15 * 196.4 - 29.46) < 0.01))
for a, b, c in R: print(('OK    ' if c else 'ÉCHEC ') + '[' + a + '] ' + b)
print('SENS : aucun contrôle automatique.'); sys.exit(0 if all(r[2] for r in R) else 1)
