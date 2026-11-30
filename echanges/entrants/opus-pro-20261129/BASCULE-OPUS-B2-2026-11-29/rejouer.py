"""Rejoue un lot B : manifeste, et passages cités retrouvés dans les pièces jointes (résultats JSON ; CSV : colonnes « passage » avec fichier).
Usage : python3 -I rejouer.py"""
import csv, hashlib, json, os, re, unicodedata, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); ok = True
def chk(c, m):
    global ok; print(('OK   ' if c else 'ÉCHEC ') + m); ok &= bool(c)
bad = [p for h, p in (l.rstrip('\n').split('  ', 1) for l in open(os.path.join(D, 'MANIFESTE-SHA256.txt'), encoding='utf-8'))
       if hashlib.sha256(open(os.path.join(D, p), 'rb').read()).hexdigest() != h]
chk(not bad, 'M manifeste : %s' % (bad or 'aucun écart'))
idx = {}
for p in glob.glob(os.path.join(D, 'sources', '**', '*'), recursive=True):
    if os.path.isfile(p): idx.setdefault(os.path.basename(p), p)
def n(s): return re.sub(r'[\s\-­]+', '', unicodedata.normalize('NFKC', (s or '').replace('⏎', ' ')).replace('’', "'").replace('«', '"').replace('»', '"').replace('“', '"').replace('”', '"')).lower()
def texte(ref):
    t = ''
    for nm in set(re.findall(r'([\w.\-]+\.(?:txt|html?|pdf|json|csv|xml))', ref or '')):
        for c in (nm, re.sub(r'\.(pdf|html?|json|xml)$', '.txt', nm)):
            if c in idx: t += n(open(idx[c], encoding='utf-8', errors='replace').read())
    return t
def frag(p): return [x for x in re.split(r'\s*\[…\]\s*|\s*\[\.\.\.\]\s*|\s*…\s*|\s*\.\.\.\s*', p) if len(x.strip()) > 6]
def objs(x):
    if isinstance(x, dict):
        if 'passage' in x: yield x
        for v in x.values(): yield from objs(v)
    elif isinstance(x, list):
        for v in x: yield from objs(v)
tot = good = 0; ko = []
for f in sorted(glob.glob(os.path.join(D, '*.json'))):
    for o in objs(json.load(open(f, encoding='utf-8'))):
        p = o.get('passage')
        if not isinstance(p, str) or len(p.strip()) < 6: continue
        tot += 1; t = texte(' '.join(str(o.get(k) or '') for k in ('fichier_ou_url', 'fichier', 'fichier_local', 'source', 'sources')))
        if t and frag(p) and all(n(x) in t for x in frag(p)): good += 1
        else: ko.append((os.path.basename(f), p[:60]))
for f in sorted(glob.glob(os.path.join(D, '*.csv'))):
    R = list(csv.DictReader(open(f, encoding='utf-8'), delimiter=';'))
    if not R: continue
    pc = [c for c in R[0] if 'passage' in c.lower()]
    fc = [c for c in R[0] if re.search(r'fichier|pièce|source|adresse', c, re.I)]
    for r in R:
        for c in pc:
            p = r[c]
            if not p or len(p.strip()) < 6: continue
            quotes = [q for x in (re.findall(r'«\s*(.+?)\s*»', p, flags=re.S) or [p]) for q in re.split(r'\s*\|\|\s*', x)]
            t = texte(' '.join(r[x] for x in fc) + ' ' + p)
            for q in quotes:
                if len(q.strip()) < 6: continue
                tot += 1
                if t and frag(q) and all(n(x) in t for x in frag(q)): good += 1
                else: ko.append((os.path.basename(f), q[:60]))
print('     passages retrouvés : %d sur %d' % (good, tot))
for k in ko[:25]: print('     non retrouvé automatiquement :', k)
chk(tot > 0 and good / tot >= 0.9, 'P au moins 90 %% des passages retrouvés automatiquement (%d/%d) ; les autres sont listés ci-dessus' % (good, tot))
print('\nrésultat : %s' % ('tout concorde' if ok else 'ÉCARTS')); sys.exit(0 if ok else 1)
