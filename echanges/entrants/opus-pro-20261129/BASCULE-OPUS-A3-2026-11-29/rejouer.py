"""Rejoue le lot A3 : manifeste, comptes, passages retrouvés dans les .txt, SHA-256 des pièces brutes.
Usage : python3 -I rejouer.py"""
import csv, hashlib, json, os, re, unicodedata, collections, glob, sys
D = os.path.dirname(os.path.abspath(__file__)); ok = True
def chk(c, m):
    global ok; print(('OK   ' if c else 'ÉCHEC ') + m); ok &= bool(c)
bad = [p for h, p in (l.rstrip('\n').split('  ', 1) for l in open(os.path.join(D, 'MANIFESTE-SHA256.txt'), encoding='utf-8'))
       if hashlib.sha256(open(os.path.join(D, p), 'rb').read()).hexdigest() != h]
chk(not bad, 'M manifeste : %s' % (bad or 'aucun écart'))
R = list(csv.DictReader(open(os.path.join(D, 'VERIFICATION-DES-TITULAIRES-172-PERSONNES.csv'), encoding='utf-8'), delimiter=';'))
L = list(csv.DictReader(open(os.path.join(D, 'PROPOSITION-PAR-LIGNE-427.csv'), encoding='utf-8'), delimiter=';'))
C = json.load(open(os.path.join(D, 'COMPTES-A3.json'), encoding='utf-8'))
chk(len(R) == 172 == C['personnes'] and len({r['id'] for r in R}) == 126, 'N1 172 personnes, 126 entrées')
chk(len(L) == 427, 'N2 427 lignes du registre des acteurs couvertes')
chk(dict(collections.Counter(r['proposition finale (Opus)'] for r in R)) == C['propositions_finales'], 'N3 répartition des propositions finales')
NJ = {r['fichier brut'].split('/')[-1]: r['sha256'] for r in csv.DictReader(open(os.path.join(D, 'BRUTS-NON-JOINTS.csv'), encoding='utf-8'), delimiter=';')}
idx = {os.path.basename(p): p for p in glob.glob(os.path.join(D, 'sources', '**', '*'), recursive=True) if os.path.isfile(p)}
def norm(s):
    s = unicodedata.normalize('NFKC', s or '').replace('’', "'").replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip().lower()
pas_ok = sha_ok = 0; ko = []
for r in R:
    names = [os.path.basename(p.strip()) for p in re.split(r'[,|]| ; ', r['fichier local']) if p.strip()]
    txt = ''; raws = []
    for nm in names:
        base = re.sub(r'\.(html?|pdf|txt|json|xml)$', '', nm)
        t = idx.get(base + '.txt') or (idx.get(nm) if nm.endswith('.txt') else None)
        if t: txt += open(t, encoding='utf-8', errors='replace').read()
        if not nm.endswith('.txt'): raws.append(nm)
    if norm(r['passage exact'])[:120] in norm(txt): pas_ok += 1
    else: ko.append(('passage', r['id'], r['personne']))
    hs = {x for x in re.split(r'[|;,\s]+', r['sha256']) if len(x) == 64}
    got = set()
    for nm in raws or names:
        if nm in idx: got.add(hashlib.sha256(open(idx[nm], 'rb').read()).hexdigest())
        elif nm in NJ: got.add(NJ[nm])
    if hs & got: sha_ok += 1
    else: ko.append(('sha', r['id'], r['personne']))
print('     passages retrouvés : %d/172 ; SHA concordants : %d/172' % (pas_ok, sha_ok))
for k in ko[:10]: print('    ', k)
chk(pas_ok == 172 and sha_ok == 172, 'N4 passages et empreintes')
print('\nrésultat : %s' % ('tout concorde' if ok else 'ÉCARTS')); sys.exit(0 if ok else 1)
