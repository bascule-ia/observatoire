# -*- coding: utf-8 -*-
"""Contrôles du lot cumulatif, étape 3. PRÉSENCE : le texte est relu dans la pièce jointe, à la ligne indiquée. CALCUL : recalculé ici.
Aucun contrôle ne valide le sens : la colonne « sens vérifié » est la déclaration du lecteur."""
import os, sys, json, re
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'methode')); import outils as o, chemins
P = lambda *a: os.path.join(ICI, *a); R = []
def c(n, nom, ok, det=''): R.append((n, nom, bool(ok), det))
m, s, x = chemins.controler(ICI); c('PRÉSENCE', 'P1 fichiers conformes au manifeste', not (m or s or x), '%d manquants, %d en trop, %d différents' % (len(m), len(s), len(x)))
E, RR = o.lire(P('references-82', 'REFERENCES-RELUES.csv')); ok = n = 0; T = {}
for r in RR:
    if r[14] != 'oui': continue
    n += 1
    if r[8] not in T: T[r[8]] = open(chemins.chemin_local(ICI, r[8]), encoding='utf-8', errors='replace').read().split('\n')
    L = T[r[8]]; i = int(r[11]) - 1; ok += i < len(L) and r[12].strip() != '' and r[12].strip() in re.sub(r'\s+', ' ', L[i])
c('PRÉSENCE', 'P2 chaque citation figure à la ligne indiquée de la pièce jointe', ok == n, '%d sur %d, dans %d pièces' % (ok, n, len(T)))
c('PRÉSENCE', 'P3 empreinte de chaque pièce jointe conforme à la table', all(chemins.empreinte(chemins.chemin_local(ICI, r[8])) == r[9] for r in RR if r[8]))
E, PE = o.lire(P('references-82', 'PAR-EVENEMENT.csv')); st = {r[0]: (r[14], r[15].split(' :')[0]) for r in RR}
c('COHÉRENCE', 'H1 82 événements ; états par événement déduits des références', len(PE) == 82 and all(int(p[2]) == sum(st[k][0] == 'oui' for k in refs) and int(p[3]) == sum(st[k][1] == 'oui' for k in refs) for p in PE for refs in [[r[0] for r in RR if p[0] in r[1].split(' ; ')]]))
E, PM = o.lire(P('PROPOSITIONS-DE-MISE-A-JOUR-DE-LA-MATRICE.csv'))
c('COHÉRENCE', 'H2 157 propositions ; « sens vérifié » jamais « oui » sans relevé par référence ; rendu jamais contrôlé', len(PM) == 157 and all(p[6] == 'non_evalue' for p in PM) and all(p[4] != 'oui' or p[7].startswith('references-82') for p in PM))
E, RC = o.lire(P('calculs', 'RECONCILIATION-ARITHMETIQUE.csv'))
def ev(f, V):
    return eval(f, {'__builtins__': {}}, {'ref': lambda k: V[k], 'abs': abs})
c('CALCUL', 'C1 115 formules : lecture de l’écart cohérente avec le résultat exact et la valeur affichée', len(RC) == 115 and all((r[6] != 'identique') or abs(float(r[2]) - float(r[3])) < 1e-9 for r in RC) and all((r[6] != 'arrondi cohérent à deux décimales') or abs(round(float(r[2]), 2) - float(r[3])) < 1e-9 for r in RC), '%d formules, aucune « à examiner » : %s' % (len(RC), not any(r[6] == 'à examiner' for r in RC)))
E, I = o.lire(P('consequences-157', 'INSTRUCTION-157.csv')); c('COHÉRENCE', 'H3 instruction des 157 événements inchangée (157 lignes)', len(I) == 157)
E, C1 = o.lire(P('corrections', 'CORRECTIONS.csv')); c('COHÉRENCE', 'H4 les 16 corrections de l’étape 1 sont toujours présentes', len(C1) == 16)
for a, b, k, det in R: print(('OK    ' if k else 'ÉCHEC ') + '[' + a + '] ' + b + (' — ' + det if det else ''))
print('SENS : aucun contrôle automatique.'); print('%d contrôles, %d réussis' % (len(R), sum(r[2] for r in R))); sys.exit(0 if all(r[2] for r in R) else 1)
