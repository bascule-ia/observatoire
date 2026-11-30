"""Rejoue le lot A5 : manifeste, comptes, côtés traités, passages retrouvés dans les pièces jointes.
Usage : python3 -I rejouer.py"""
import csv, hashlib, json, os, re, unicodedata, collections, sys
D = os.path.dirname(os.path.abspath(__file__)); ok = True
def chk(c, m):
    global ok; print(('OK   ' if c else 'ÉCHEC ') + m); ok &= bool(c)
bad = [p for h, p in (l.rstrip('\n').split('  ', 1) for l in open(os.path.join(D, 'MANIFESTE-SHA256.txt'), encoding='utf-8'))
       if hashlib.sha256(open(os.path.join(D, p), 'rb').read()).hexdigest() != h]
chk(not bad, 'M manifeste : %s' % (bad or 'aucun écart'))
A = json.load(open(os.path.join(D, 'BENEFICES-RISQUES-129-EVENEMENTS.json'), encoding='utf-8'))
C = json.load(open(os.path.join(D, 'COMPTES-A5.json'), encoding='utf-8'))
R = list(csv.DictReader(open(os.path.join(D, 'BENEFICES-RISQUES-A-PLAT.csv'), encoding='utf-8'), delimiter=';'))
chk(len(A) == 129 == len({a['evenement'] for a in A}), 'N1 129 événements distincts')
chk(dict(sorted(collections.Counter(f'{r["côté"]} / {r["statut de preuve"]}' for r in R).items())) == C['par_cote_et_statut'], 'N2 répartition par côté et statut')
miss = [(a['evenement'], s) for a in A for s, k in (('benefices_possibles', 'bénéfices'), ('risques_possibles', 'risques'))
        if k in (a.get('cote_a_documenter') or '') and not a.get(s) and not a.get('cote_laisse_vide')]
chk(not miss, 'N3 chaque côté manquant est rempli ou laissé vide avec sa raison')
chk(sum(len(a.get('statuts_des_libelles_non_relus') or []) for a in A) == 110, 'N4 110 libellés non relus ont un statut')
chk(sum(1 for a in A for s in ('benefices_possibles', 'risques_possibles') for it in a.get(s) or [] if 'Clément' in it.get('libelle', '')) == 24, 'N5 hypothèse de Clément : 24 scénarios (6 événements × 4)')
def n(s): return re.sub(r'[\s\-­]+', '', unicodedata.normalize('NFKC', s or '').replace('’', "'").replace('«', '"').replace('»', '"')).lower()
cache = {}; tot = good = 0; ko = []
for a in A:
    for s in ('benefices_possibles', 'risques_possibles', 'statuts_des_libelles_non_relus'):
        for it in a.get(s) or []:
            for src in it.get('sources') or []:
                pas = src.get('passage') or ''; f = src.get('fichier_dans_le_paquet')
                if not pas.strip(): continue
                tot += 1
                if not f: ko.append((a['evenement'], 'sans fichier')); continue
                p = os.path.join(D, f)
                if p.endswith(('.pdf', '.html', '.htm')): p = re.sub(r'\.(pdf|html?)$', '.txt', p)
                if p not in cache: cache[p] = n(open(p, encoding='utf-8', errors='replace').read()) if os.path.exists(p) else None
                fr = [x for x in re.split(r'\s*\[…\]\s*|\s*\[\.\.\.\]\s*|\s*…\s*', pas) if len(x.strip()) > 6]
                if cache[p] and fr and all(n(x) in cache[p] for x in fr): good += 1
                else: ko.append((a['evenement'], f))
print('     passages : %d retrouvés sur %d' % (good, tot))
for k in ko[:20]: print('    ', k)
chk(good == tot, 'N6 tous les passages retrouvés dans les pièces jointes')
print('\nrésultat : %s' % ('tout concorde' if ok else 'ÉCARTS')); sys.exit(0 if ok else 1)
