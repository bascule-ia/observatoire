# -*- coding: utf-8 -*-
"""PRÉSENCE : texte relu dans un fichier joint. COHÉRENCE : tables contre fichiers reçus. Aucun contrôle ne valide une interprétation."""
import os, sys, json, re
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'methode')); import outils as o, chemins
P = lambda *a: os.path.join(ICI, *a); R = []
def c(n, nom, ok, det=''): R.append((n, nom, bool(ok), det))
m, s, x = chemins.controler(ICI); c('PRÉSENCE', 'P1 fichiers conformes au manifeste', not (m or s or x))
F0 = {f['id']: f for f in json.load(open(P('recu', 'FICHES-CONSOLIDEES-lot-du-29-novembre.json'), encoding='utf-8'))}; F = {f['id']: f for f in json.load(open(P('fiches', 'FICHES-CONSOLIDEES-2.json'), encoding='utf-8'))}
def champ(f, ch):
    g = re.match(r'(\w+)\[(\d+)\]\.(\w+)$', ch); return f[g.group(1)][int(g.group(2))][g.group(3)] if g else f[ch]
E, C = o.lire(P('corrections', 'CORRECTIONS.csv'))
c('PRÉSENCE', 'P2 « avant » de chaque correction présent dans la fiche reçue', all(k[4] in champ(F0[k[1]], k[3]) for k in C), '%d corrections' % len(C))
c('PRÉSENCE', 'P3 « après » présent dans la fiche consolidée', all(k[5] in champ(F[k[1]], k[3]) for k in C))
av = [k for k in C if k[8]]
c('PRÉSENCE', 'P4 passage des corrections relu dans le fichier joint', all(all(o.serre(k[8]) in o.serre(open(chemins.chemin_local(ICI, f), encoding='utf-8', errors='replace').read()) for f in k[7].split(' ; ')) for k in av), '%d avec passage, %d sans' % (len(av), len(C) - len(av)))
E, A = o.lire(P('corrections', 'AJOUTS-DE-PASSAGES.csv')); c('PRÉSENCE', 'P5 passages ajoutés relus dans le fichier joint', all(o.serre(a[4]) in o.serre(open(chemins.chemin_local(ICI, a[3].split(' ; ')[0]), encoding='utf-8', errors='replace').read()) for a in A), '%d' % len(A))
c('COHÉRENCE', 'H1 39 fiches ; événements et chemin inchangés', sorted(F) == sorted(F0) and all(F[i]['evenements'] == F0[i]['evenements'] and F[i]['chemin'] == F0[i]['chemin'] for i in F))
E, L = o.lire(P('passages', 'RELECTURE-EN-CONTEXTE-LONG.csv')); c('COHÉRENCE', 'H2 25 passages relus, tous distincts', len(L) == 25 and len({(l[0], l[1]) for l in L}) == 25)
REF = json.load(open(P('recu', 'ESTIMATIONS-DE-REFERENCE-extrait.json'), encoding='utf-8'))
E, T = o.lire(P('estimations-216', 'CONTROLE-216.csv')); c('COHÉRENCE', 'H3 216 estimations recopiées sans changement ; aucune révision proposée', len(T) == 216 and all(str('' if REF[t[0]]['centrale'] is None else REF[t[0]]['centrale']) == t[2] and REF[t[0]]['etat'] == t[1] and t[14].startswith('aucune') for t in T))
E, K = o.lire(P('consequences-157', 'CONSEQUENCES-157.csv')); c('COHÉRENCE', 'H4 157 événements sans fiche, tous dans la référence', len(K) == 157 and all(k[0] in REF for k in K))
E, S = o.lire(P('scenarios-133', 'SCENARIOS-133.csv')); c('COHÉRENCE', 'H5 133 scénarios ; aucune probabilité attribuée à Bascule', len(S) == 133 and all(s[9].startswith(('probabilité d’auteur', 'aucune')) for s in S))
E, I = o.lire(P('consequences-157', 'INSTRUCTION-157.csv')); c('COHÉRENCE', 'H6 157 événements instruits, mêmes identifiants que la table de rapprochement ; durée et réversibilité laissées inconnues', sorted(i[0] for i in I) == sorted(k[0] for k in K) and all(i[11].startswith('inconnue') and i[12].startswith('inconnue') for i in I))
E, CA = o.lire(P('consequences-157', 'CALCULS-REFAITS.csv')); c('CALCUL', 'C1 formules recalculées par programme : aucune en écart', all(x[7] != 'ÉCART' for x in CA), '%d formules, %d concordantes' % (len(CA), sum(1 for x in CA if x[7] == 'recalcul concordant')))
E, PM = o.lire(P('PROPOSITIONS-DE-MISE-A-JOUR-DE-LA-MATRICE.csv')); c('COHÉRENCE', 'H7 propositions de matrice : une par événement, rendu jamais déclaré contrôlé', len(PM) == 157 and all(p[9] == 'non_evalue' for p in PM))
for a, b, ok, det in R: print(('OK    ' if ok else 'ÉCHEC ') + '[' + a + '] ' + b + (' — ' + det if det else ''))
print('SENS : aucun contrôle automatique. Les verdicts sont ceux du lecteur nommé dans chaque ligne.'); print('%d contrôles, %d réussis' % (len(R), sum(r[2] for r in R))); sys.exit(0 if all(r[2] for r in R) else 1)
