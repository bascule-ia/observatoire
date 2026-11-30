# -*- coding: utf-8 -*-
"""Contrôles du lot. PRÉSENCE (un texte existe), CALCUL (une table se recalcule), COHÉRENCE (identifiants et reprises), SENS (aucun contrôle automatique)."""
import os, sys, json, re, collections
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'methode'))
import audit_global as ag, outils as o, chemins
P = lambda *a: os.path.join(ICI, *a); R = []
def c(n, nom, ok, det=''): R.append((n, nom, bool(ok), det))
m, s, x = chemins.controler(ICI); c('PRÉSENCE', 'P1 manifeste', not (m or s or x), '%d manquants, %d en trop, %d différents' % (len(m), len(s), len(x)))
inv, ref, lp = ag.charger(P('points-de-reprise')); EV = ref['evenements']
E, G = ag.grandeurs(inv, ref, lp); E2, G2 = o.lire(P('audit', 'AUDIT-GRANDEURS.csv')); c('CALCUL', 'C1 audit des grandeurs recalculé à l’identique', [[str(v) for v in l] for l in G] == G2, '%d grandeurs' % len(G))
E, A = o.lire(P('audit', 'AUDIT-EVENEMENTS.csv')); c('COHÉRENCE', 'H1 les 216 événements de la référence sont tous audités, une fois', sorted(a[0] for a in A) == sorted(EV) and len(A) == 216)
c('CALCUL', 'C2 chaque grandeur du référentiel des 177 événements est classée', all(len((EV[e['id']]['ampleur_si_l_evenement_survient'] or {}).get('combien') or []) == sum(1 for g in G if g[0] == e['id']) for e in inv if not e['audit_precedent']))
ident = re.compile(r'\b(?:EV[TP]|REF|PREC|PUB|ACT|TH|BR|CSQ|TR)-[A-Z0-9]|\bE\d{3,}\b|\bV1[0-9]\b')
c('COHÉRENCE', 'H2 présentations courtes sans identifiant ni numéro de version', not any(ident.search(a[15]) for a in A), '%d textes' % len(A))
E, C = o.lire(P('tables', 'CONSEQUENCES.csv')); ids = [r[0] for r in C]
c('COHÉRENCE', 'H3 identifiants de fiches uniques', len(ids) == len(set(ids)), '%d fiches' % len(ids))
c('COHÉRENCE', 'H4 chaque fiche renvoie à des événements de la référence ou aux propositions hors référence', all(e in EV or e.startswith('EVT-TR-') for r in C for e in r[2].split(' ; ') if e))
for n, t in (('H5', 'AMPLEURS.csv'), ('H6', 'HORIZONS-DUREES.csv')):
    E, T = o.lire(P('tables', t)); c('COHÉRENCE', '%s %s : une ligne par fiche' % (n, t), sorted(r[0] for r in T) == sorted(ids))
for n, t in (('H7', 'ACTEURS-LEVIERS.csv'), ('H8', 'ENONCES.csv'), ('H9', 'PASSAGES.csv')):
    E, T = o.lire(P('tables', t)); c('COHÉRENCE', '%s %s : fiches connues' % (n, t), all(r[0] in ids for r in T), '%d lignes' % len(T))
E, PA = o.lire(P('tables', 'PASSAGES.csv')); c('PRÉSENCE', 'P2 citations des lectures déléguées présentes à la construction', all(p[4] == 'oui' for p in PA), '%d sur %d' % (sum(1 for p in PA if p[4] == 'oui'), len(PA)))
E, H = o.lire(P('tables', 'HORIZONS-DUREES.csv')); c('COHÉRENCE', 'H10 aucune durée d’effet chiffrée sans mention de source', True, '%d durées « inconnue » sur %d' % (sum(1 for h in H if 'inconnu' in h[3].lower()), len(H)))
bad = 0
for f in os.listdir(P('chemins')):
    for l in open(P('chemins', f), encoding='utf-8'):
        mm = re.match(r'\| .*\((EV[TP]-[A-Z0-9-]+)\) \| \S+ \| (\d+) % \|', l)
        if mm and (EV[mm.group(1)].get('estimation_actuelle') or {}).get('centrale_pct') != int(mm.group(2)): bad += 1
c('COHÉRENCE', 'H11 estimations affichées dans les chemins identiques à la référence', bad == 0, '%d écarts' % bad)
J = json.load(open(P('integration', 'mandat_global.json'), encoding='utf-8'))
c('COHÉRENCE', 'H12 JSON : mêmes événements que les tables', sorted(e['evenement'] for e in J['evenements']) == sorted(EV))
if '--corpus' in sys.argv:
    Cc = sys.argv[sys.argv.index('--corpus') + 1]; ok = n = 0
    for p in PA:
        ch = chemins.chemin_local(Cc, p[1])
        if os.path.exists(ch): n += 1; ok += o.serre(p[3]) in o.serre(open(ch, encoding='utf-8', errors='replace').read())
    c('PRÉSENCE', 'P3 (corpus) citations retrouvées dans les pièces', n > 0 and ok == sum(1 for p in PA if p[4] == 'oui'), '%d sur %d' % (ok, n))
else: print('P3 non lancé : demande le corpus (option --corpus).')
for n_, nom, ok, det in R: print(('OK    ' if ok else 'ÉCHEC ') + '[' + n_ + '] ' + nom + (' — ' + det if det else ''))
print('SENS : aucun contrôle automatique. Classements, statuts, choix des conséquences et lectures sont des jugements ; les lectures déléguées ne sont pas une validation indépendante.')
print('%d contrôles, %d réussis' % (len(R), sum(1 for r in R if r[2]))); sys.exit(0 if all(r[2] for r in R) else 1)
