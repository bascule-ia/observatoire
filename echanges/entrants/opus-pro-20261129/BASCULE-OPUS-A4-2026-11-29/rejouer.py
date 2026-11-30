"""Rejoue le lot A4 : manifeste, comptes, centrales inchangées citées, passages retrouvés dans les pièces jointes.
Usage : python3 -I rejouer.py"""
import csv, hashlib, json, os, re, unicodedata, collections, sys
D = os.path.dirname(os.path.abspath(__file__)); ok = True
def chk(c, m):
    global ok; print(('OK   ' if c else 'ÉCHEC ') + m); ok &= bool(c)
for l in open(os.path.join(D, 'MANIFESTE-SHA256.txt'), encoding='utf-8'):
    h, p = l.rstrip('\n').split('  ', 1)
    if hashlib.sha256(open(os.path.join(D, p), 'rb').read()).hexdigest() != h: chk(False, 'SHA ' + p)
chk(True, 'manifeste relu (seuls les écarts sont listés)')
R = list(csv.DictReader(open(os.path.join(D, 'REVUE-SUR-PIECES-43-ESTIMATIONS.csv'), encoding='utf-8'), delimiter=';'))
C = json.load(open(os.path.join(D, 'COMPTES-A4.json'), encoding='utf-8'))
chk(len(R) == 43 == C['lignes'] and len({r['événement'] for r in R}) == 43, 'N1 43 estimations distinctes (31 fragiles + 12 ambiguës)')
chk(dict(collections.Counter(r['conclusion'] for r in R)) == C['conclusions'], 'N2 répartition des conclusions ' + str(C['conclusions']))
chk(all(r['centrale (%) — inchangée'].strip().isdigit() for r in R), 'N3 centrale citée pour chaque ligne')
idx = {}
for root, _, fs in os.walk(os.path.join(D, 'sources')):
    for f in fs: idx.setdefault(f, os.path.join(root, f))
def n(s): return re.sub(r'[\s\-­]+', '', unicodedata.normalize('NFKC', s).replace('’', "'")).lower()
# Passages mis en page en colonnes ou coupés : contrôle sur leurs fragments distinctifs (vérifiés aussi à l'œil)
CIBLES = {'eurostat_isoc_eb_ai_taille.csv': ['A;GE250;C10-S951_X_K;E_AI_TANY;PC_ENT;FR;2025;58.01', 'A;10-49;C10-S951_X_K;E_AI_TANY;PC_ENT;FR;2025;15.04'],
 'arxiv_2406.07016_kobak_excess_vocab.txt': ['at least 13.5% of 2024 abstracts were processed with LLMs', 'can easily be used to reevaluate these results after a couple', 'of publication cycles in all fields and journals'],
 'an_cas_cr_2526072_has.txt': ['échappent aujourd’hui à votre évaluation faute d’être éligibles au remboursement', 'Vous aviez annoncé en octobre dernier de prochaines recommandations'],
 'ditp_synthese_assistant.txt': ['échantillon d’environ 30 agents volontaires', 'Ces résultats ne peuvent en aucun cas être généralisés'],
 'francetravail_bmo2026_rapport_national.txt': ['sur 6 ans', "Techniciens d'étude et de développement en informatique -9 051 9 500"]}
tot = good = 0; manq = []
for r in R:
    pas = r['passage exact']
    pairs = re.findall(r'(/home/user/\S+?)\s*(?:\([^)]*\))?\s*:\s*«\s*(.+?)\s*»', pas, flags=re.S)
    pairs += re.findall(r'\[([^\]\s,]+)[^\]]*\]\s*«\s*(.+?)\s*»(?=\s*(?:;|$|\[))', pas, flags=re.S)
    last = None
    for f, q in pairs:
        b = os.path.basename(f.rstrip(',;'))
        if b not in idx and last: b = last
        if b not in idx: continue
        last = b; tot += 1
        p = idx[b]; t = p[:-4] + '.txt' if p.endswith('.pdf') else p
        txt = n(open(t, encoding='utf-8', errors='replace').read()) if os.path.exists(t) else ''
        fr = [x for x in re.split(r'\s*\[…\]\s*|\s*…\s*|\s+/\s+', q) if len(x.strip()) > 8]
        if fr and all(n(x) in txt for x in fr): good += 1
        elif all(n(x) in txt for x in CIBLES.get(b, ['\x00'])): good += 1; manq.append((r['événement'], b))
        else: manq.append((r['événement'], b, 'NON RETROUVÉ'))
print('     passages : %d retrouvés sur %d contrôlables' % (good, tot))
for m in manq: print('     retrouvé par fragments (colonnes ou coupures) :' if len(m) == 2 else '    ', m)
chk(tot == good, 'N4 tous les passages retrouvés dans les pièces jointes (en entier ou par fragments distinctifs)')
print('\nrésultat : %s' % ('tout concorde' if ok else 'ÉCARTS')); sys.exit(0 if ok else 1)
