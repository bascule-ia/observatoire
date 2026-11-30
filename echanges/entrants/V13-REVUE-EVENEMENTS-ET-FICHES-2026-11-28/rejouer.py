# -*- coding: utf-8 -*-
"""Contrôles du lot de revue. Chaque contrôle dit ce qu'il fait : PRÉSENCE (le passage est relu dans la pièce jointe),
CALCUL, COHÉRENCE. Aucun contrôle ne valide le sens d'un passage."""
import os, sys, json
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'methode'))
import outils as o, chemins
P = lambda *a: os.path.join(ICI, *a); R = []
def c(n, nom, ok, det=''): R.append((n, nom, bool(ok), det))
def texte(rel): return o.serre(open(chemins.chemin_local(ICI, rel), encoding='utf-8', errors='replace').read())
m, s, x = chemins.controler(ICI); c('PRÉSENCE', 'P1 fichiers conformes au manifeste', not (m or s or x), '%d manquants, %d en trop, %d différents' % (len(m), len(s), len(x)))
EV = json.load(open(P('reference-recue', 'REFERENCE-216-EVENEMENTS.json'), encoding='utf-8'))['evenements']
E, T = o.lire(P('evenements', 'EVENEMENTS-A-TRAITER.csv'))
av = [t for t in T if t[10]]; ok = sum(o.serre(t[12]) in texte(t[10]) for t in av)
c('PRÉSENCE', 'P2 événements : passage relu dans la pièce jointe', ok == len(av), '%d sur %d (%d lignes sans pièce)' % (ok, len(av), len(T) - len(av)))
def est(e): a = EV[e]['estimation_actuelle']; return '' if not a or a.get('centrale_pct') is None else str(a['centrale_pct'])
c('COHÉRENCE', 'H1 événements : définition, seuil, échéance, état et estimation identiques à la référence', all(t[0] in EV and [EV[t[0]]['definition']['evenement'], EV[t[0]]['definition']['seuil'], EV[t[0]]['definition']['echeance'], EV[t[0]]['etat'], est(t[0])] == [t[3], t[4], t[5], t[7], t[8]] for t in T), '%d événements' % len(T))
c('COHÉRENCE', 'H2 aucune ligne ne propose d’estimation nouvelle', all(t[18].startswith('aucun') for t in T) and not any('%' in t[14] + t[15] + t[16] for t in T))
E, I = o.lire(P('evenements', 'ISSUES-MULTIPLES.csv')); A = {}
for e, v in EV.items():
    for z in v.get('estimations_par_seuil') or []: A[(e, z['seuil'])] = [str(z['centrale_pct']), str(z['basse_pct']), str(z['haute_pct'])]
c('COHÉRENCE', 'H3 issues : bornes et estimations identiques à la référence, aucune omise', len(I) == len(A) and all(A.get((i[0], i[4])) == i[5:8] for i in I), '%d issues' % len(I))
S = {}
for i in I:
    if i[3] == 'issues exclusives': S[i[0]] = S.get(i[0], 0) + int(i[5])
c('CALCUL', 'C1 issues exclusives : la somme recopiée vaut 100', all(v == 100 for v in S.values()), '%d événements' % len(S))
F = {f['id']: f for f in json.load(open(P('fiches-du-lot-consolide', 'FICHES-REVISEES.json'), encoding='utf-8'))}
E, C = o.lire(P('fiches', 'CORRECTIONS-DE-RELECTURE-DIRECTE.csv'))
c('PRÉSENCE', 'P3 fiches : le texte actuel de chaque correction figure dans la fiche du lot consolidé', all(k[3] in F[k[1]][k[2]] for k in C), '%d corrections' % len(C))
av = [k for k in C if k[6]]; c('PRÉSENCE', 'P4 fiches : passage d’appui relu dans la pièce jointe', all(o.serre(k[7]) in texte(k[6]) for k in av), '%d sur %d corrections ont une pièce' % (len(av), len(C)))
E, Q = o.lire(P('fiches', 'RECOUPEMENTS-A-LA-PIECE.csv')); c('PRÉSENCE', 'P5 recoupements : passage relu dans la pièce jointe', all(o.serre(q[4]) in texte(q[2]) for q in Q), '%d recoupements' % len(Q))
E, L = o.lire(P('fiches', 'RELECTURE-DIRECTE-39-FICHES.csv')); c('COHÉRENCE', 'H4 une ligne par fiche du lot consolidé', sorted(l[0] for l in L) == sorted(F), '%d fiches' % len(L))
c('CALCUL', 'C2 rapports cités : 516 / 269 et 7,9 contre 15,56', round(516 / 269, 2) == 1.92 and 7.9 < 15.56, '516 / 269 = %.2f' % (516 / 269))
for n_, nom, ok, det in R: print(('OK    ' if ok else 'ÉCHEC ') + '[' + n_ + '] ' + nom + (' — ' + det if det else ''))
print('SENS : aucun contrôle automatique. Un passage retrouvé ne valide pas son interprétation.')
print('%d contrôles, %d réussis' % (len(R), sum(r[2] for r in R))); sys.exit(0 if all(r[2] for r in R) else 1)
