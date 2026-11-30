# -*- coding: utf-8 -*-
"""Assemble le lot de revue du 28 novembre 2026. Ne modifie ni la référence, ni le lot consolidé."""
import os, sys, json, shutil, csv
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
import donnees_r2 as d, outils as o, chemins
B = '/home/user/bascule_paquet/'; OUT = os.path.join(ICI, '..', 'paquet')
shutil.rmtree(OUT, ignore_errors=True)
for s in ('evenements', 'fiches', 'rectifications', 'pieces', 'reference-recue', 'methode'): os.makedirs(os.path.join(OUT, s))
def ecrire(rel, ent, lignes): o.ecrire(os.path.join(OUT, rel), ent, lignes)
REF = B + 'global-2026-11-28/relais/REFERENCE-216-EVENEMENTS.json'
shutil.copy(REF, os.path.join(OUT, 'reference-recue', 'REFERENCE-216-EVENEMENTS.json'))
EV = json.load(open(REF, encoding='utf-8'))['evenements']
def piece(p):
    if not p: return ''
    nom = p.replace('/sources/', '__').replace('/', '__'); shutil.copy(B + p, os.path.join(OUT, 'pieces', nom)); return 'pieces/' + nom
def ligne(p, frag):
    if not p: return ''
    for n, l in enumerate(open(B + p, encoding='utf-8', errors='replace'), 1):
        if o.serre(frag)[:40] in o.serre(l): return str(n)
    return 'passage sur plusieurs lignes'
def est(e):
    a = EV[e]['estimation_actuelle']; return '' if not a or a.get('centrale_pct') is None else str(a['centrale_pct'])
L = []
for e, typ, chrono, p, frag, ana, o1, o2, reco, reste in d.EVT:
    D = EV[e]['definition']
    L.append([e, EV[e].get('titre') or '', typ, D['evenement'], D['seuil'], D['echeance'], D['fenetre']['debut'], EV[e]['etat'], est(e), chrono, piece(p), ligne(p, frag), frag, ana, o1, o2, reco, reste, 'aucun : estimation, état et historique inchangés'])
ecrire('evenements/EVENEMENTS-A-TRAITER.csv', ['evenement', 'titre', 'type de difficulté', 'définition (recopiée)', 'seuil (recopié)', 'échéance (recopiée)', 'début de fenêtre', 'état de référence (recopié)', 'estimation centrale de référence en % (recopiée)', 'chronologie', 'pièce', 'ligne', 'passage exact', 'analyse', 'traitement possible 1', 'traitement possible 2', 'recommandation', 'reste à vérifier', 'effet sur l’estimation'], L)
# issues multiples
REM = {'EVT-ORG-A2': 'Bornes non jointives : rien n’est prévu entre 44 et 45 points, ni entre 35 et 36.',
       'EVT-VAL-A1': 'Le pourcentage de tête (20) est celui de deux issues opposées : il faut dire laquelle.',
       'EVT-EMP-A8': 'Le pourcentage de tête (15) est celui de la baisse ; l’issue la plus probable selon le référentiel est la stabilité (55).',
       'EVT-IND-A2': 'Le premier seuil égale le niveau de 2025.', 'EVT-VAL-C3': 'Deux événements distincts sous un même titre.', 'EVT-POU-B3': 'Deux événements emboîtés : le second est bien plus exigeant que le premier.'}
I = []
for e, x in EV.items():
    S = x.get('estimations_par_seuil') or []
    if not S: continue
    tete = x['estimation_actuelle']['centrale_pct']; m = [s['seuil'] for s in S if s['centrale_pct'] == tete]
    part = S[0]['partition'] == 'oui'
    for s in S:
        I.append([e, x.get('titre') or '', x['definition']['seuil'], 'issues exclusives' if part else 'seuils ou événements non exclusifs', s['seuil'], s['centrale_pct'], s['basse_pct'], s['haute_pct'],
                  str(sum(t['centrale_pct'] for t in S)) if part else 'sans objet : ne pas additionner', tete, ' / '.join(m) if m else 'aucune issue ne porte cette valeur', 'ambigu' if len(m) != 1 else 'unique', REM.get(e, '')])
ecrire('evenements/ISSUES-MULTIPLES.csv', ['evenement', 'titre', 'champ « seuil » affichable aujourd’hui', 'nature', 'issue définie au référentiel', 'estimation centrale % (recopiée)', 'basse % (recopiée)', 'haute % (recopiée)', 'somme des issues exclusives (contrôle)', 'pourcentage de tête de l’événement (recopié)', 'issue à laquelle il correspond', 'correspondance', 'remarque'], I)
# fiches
os.makedirs(os.path.join(OUT, 'fiches-du-lot-consolide')); shutil.copy(B + 'consolide-2026-11-28/paquet/fiches/FICHES-REVISEES.json', os.path.join(OUT, 'fiches-du-lot-consolide', 'FICHES-REVISEES.json'))
F = json.load(open(B + 'consolide-2026-11-28/paquet/fiches/FICHES-REVISEES.json', encoding='utf-8')); FD = {f['id']: f for f in F}
C = []
for i, (f, a, n, motif, p, frag) in enumerate(d.COR_F, 1):
    assert a in FD[f]['texte_pour_le_lecteur'], f
    C.append(['RD-%02d' % i, f, 'texte_pour_le_lecteur', a, n, motif, piece(p), frag])
for f, n in d.NAT_F.items(): C.append(['RD-%02d' % (len(C) + 1), f, 'nature_du_chiffre', FD[f]['nature_du_chiffre'], n, '43 286 projets de recrutement difficiles est un niveau, pas une variation.', '', ''])
ecrire('fiches/CORRECTIONS-DE-RELECTURE-DIRECTE.csv', ['correction', 'fiche', 'champ', 'texte actuel exact', 'texte proposé', 'motif', 'pièce', 'passage exact'], C)
RC = [[f, a, piece(p), ligne(p, frag), frag] for f, a, p, frag in d.RECOUP]
ecrire('fiches/RECOUPEMENTS-A-LA-PIECE.csv', ['fiche', 'affirmation recoupée', 'pièce', 'ligne', 'passage exact'], RC)
ARI = {'TH-FINANCE-C3': '516 / 269 recalculé', 'TH-SCIENCES-C1': '13,5 % comparé à un huitième', 'TH-STABILITE-C1': 'durée de quinze mois recomptée', 'TH-VALEUR-C1': '7,9 comparé à 15,56'}
cor = {c[1] for c in C}; rec = {r[0] for r in RC}; R = []
for f in F:
    i = f['id']
    R.append([i, f['thematique'], 'oui : conséquence, ampleur, personnes touchées, délai, durée, texte pour le lecteur', 'non : mécanisme détaillé, acteurs, passages', 'oui' if i in rec else 'non', ARI.get(i, ''), 'correction proposée' if i in cor else 'aucune anomalie relevée à la lecture', 'oui' if i in rec or i in cor else 'non : les nombres de la fiche n’ont pas été recoupés par moi avec leur pièce'])
ecrire('fiches/RELECTURE-DIRECTE-39-FICHES.csv', ['fiche', 'thématique', 'champs relus par moi', 'champs non relus par moi', 'affirmation recoupée à une pièce', 'calcul refait', 'résultat', 'vérification de sens par moi'], R)
for m in ('donnees_r2.py', 'outils.py', 'chemins.py', 'construire.py'): shutil.copy(os.path.join(ICI, m), os.path.join(OUT, 'methode', m))
shutil.copy(os.path.join(ICI, 'rejouer.py'), os.path.join(OUT, 'rejouer.py'))
for m in ('LIRE-EN-PREMIER.md', 'RECTIFICATIONS-DU-LOT-CONSOLIDE.md'):
    shutil.copy(os.path.join(ICI, '..', 'documents', m), os.path.join(OUT, m if m.startswith('LIRE') else 'rectifications/' + m))
json.dump({'evenements': len(L), 'types': {t: sum(1 for l in L if l[2] == t) for t in sorted({l[2] for l in L})}, 'issues': len(I), 'ev_issues': len({i[0] for i in I}), 'ambigus': sorted({i[0] for i in I if i[11] == 'ambigu'}), 'corrections': len(C), 'recoupements': len(RC), 'fiches': len(R), 'fiches_sens': sum(1 for r in R if r[7] == 'oui')}, open(os.path.join(ICI, 'decompte.json'), 'w'), ensure_ascii=False, indent=1)
print(open(os.path.join(ICI, 'decompte.json')).read())
