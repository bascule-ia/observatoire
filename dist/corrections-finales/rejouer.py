# -*- coding: utf-8 -*-
"""Contrôles du paquet final. PRÉSENCE : un texte existe à un endroit. CALCUL : comptes et règles. SENS : aucun contrôle automatique."""
import os, sys, json, re
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'methode'))
import donnees_final as d, outils as o, chemins
P = lambda *a: os.path.join(ICI, *a); R = []
def c(n, nom, ok, det=''): R.append((n, nom, bool(ok), det))
m, s, x = chemins.controler(ICI); c('PRÉSENCE', 'P1 manifeste', not (m or s or x), '%d manquants, %d en trop, %d différents' % (len(m), len(s), len(x)))
E, C = o.lire(P('corrections', 'CORRECTIONS-PRESENTATION.csv')); J = json.load(open(P('corrections', 'CORRECTIONS-PRESENTATION.json'), encoding='utf-8'))['corrections']
c('CALCUL', 'C1 CSV et JSON des corrections identiques', [[str(j[k]) for k in E] for j in J] == C, '%d corrections' % len(C))
c('CALCUL', 'C2 les dix-neuf arbitrages A du lot précédent sont couverts, plus le point reclassé', {r[1] for r in C} >= {'AR-01', 'AR-02', 'AR-04', 'AR-05', 'AR-06', 'AR-07', 'AR-08', 'AR-09', 'AR-10', 'AR-11', 'AR-12', 'AR-13', 'AR-17', 'AR-20', 'AR-21', 'AR-22', 'AR-23', 'AR-24', 'AR-25', 'AR-16'}, '%d arbitrages' % len({r[1] for r in C}))
c('CALCUL', 'C3 chaque correction déclare population, indicateur, seuil, horizon et critère conservés', all(r[12:17] == ['conservé'] * 5 for r in C))
c('CALCUL', 'C4 types dans la liste fermée', all(r[5] in ('titre', 'mesure', 'libellé', 'source', 'réserve') for r in C))
c('PRÉSENCE', 'C5 chaque ancien texte a été retrouvé à son emplacement lors de la construction', not any('NON RETROUVÉ' in r[18] for r in C))
c('CALCUL', 'C6 aucune correction n’est déclarée « déjà intégrée » sans preuve', not any('déjà intégr' in r[18] for r in C))
ident = re.compile(r'\b(EVT|EVP|REF|PREC|PUB|TR|AR|COR|AF)-[A-Z0-9]|\bE\d{2,}\b|V1[0-9]\b')
c('CALCUL', 'C7 textes destinés au lecteur sans identifiant ni numéro de version', not any(ident.search(r[8] + ' ' + r[9]) for r in C), '%d textes' % (2 * len(C)))
c('CALCUL', 'C8 trois fiches d’arbitrage, chacune de 450 mots au plus, deux options', all(len(open(P('fiches', f), encoding='utf-8').read().split()) <= 450 and open(P('fiches', f), encoding='utf-8').read().count('Option ') >= 2 and 'Option 3' not in open(P('fiches', f), encoding='utf-8').read() for f in os.listdir(P('fiches'))) and len(os.listdir(P('fiches'))) == 3)
c('CALCUL', 'C9 fiches : sans estimation, aucun transfert', all('sans estimation' in open(P('fiches', f), encoding='utf-8').read() and 'Aucun transfert' in open(P('fiches', f), encoding='utf-8').read() for f in os.listdir(P('fiches'))))
E, T = o.lire(P('tables', 'TRANSPARENCE-IDENTIFIANTS.csv')); c('CALCUL', 'C10 six preuves de l’extension, chacune avec niveau de certitude et réserve', len(T) == 6 and all(t[7] and t[8] for t in T))
E, PA = o.lire(P('sources', 'PASSAGES.csv')); c('PRÉSENCE', 'P2 fragments présents à la construction', all(p[4] == 'oui' for p in PA), '%d fragments' % len(PA))
ok = n = 0
for p in PA:
    if p[5]: n += 1; ok += o.serre(p[3]) in o.serre(open(chemins.chemin_local(ICI, p[5]), encoding='utf-8', errors='replace').read())
c('PRÉSENCE', 'P3 fragments du texte officiel joint : retrouvés', ok == n and n > 0, '%d sur %d' % (ok, n))
if '--corpus' in sys.argv:
    Cc = sys.argv[sys.argv.index('--corpus') + 1]; ok = n = 0
    for p in PA:
        ch = chemins.chemin_local(Cc, p[1])
        if os.path.exists(ch): n += 1; ok += o.serre(p[3]) in o.serre(open(ch, encoding='utf-8', errors='replace').read())
    c('PRÉSENCE', 'P4 (corpus) fragments retrouvés', ok == n and n > 0, '%d sur %d' % (ok, n))
else: print('P4 non lancé : demande le corpus (option --corpus).')
for n_, nom, ok, det in R: print(('OK    ' if ok else 'ÉCHEC ') + '[' + n_ + '] ' + nom + (' — ' + det if det else ''))
print('SENS : aucun contrôle automatique. Catégories, statuts et recommandations sont des jugements de lecture du même système.')
print('%d contrôles, %d réussis' % (len(R), sum(1 for r in R if r[2]))); sys.exit(0 if all(r[2] for r in R) else 1)
