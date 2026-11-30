"""Contrôle des résultats A3 : passage présent dans le .txt local, SHA-256 du brut, verdicts admis."""
import csv, glob, hashlib, json, os, re, unicodedata, collections, sys
H = '/home/user/bascule_paquet/opus-2026-11-29/A3/'
VERD = ['en fonction : source officielle datée récente', 'en fonction : source officielle datée ancienne',
        'affiché sans date', 'en fonction : site de l’organisation daté', 'plus en fonction', 'accès refusé', 'non trouvé']
def norm(s):
    s = unicodedata.normalize('NFKC', s or '').replace('’', "'").replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip().lower()
def canon_verdict(v):
    n = norm(v)
    for x in VERD:
        if norm(x) in n: return x
    for x in VERD:
        if n.startswith(norm(x)[:28]): return x
    return None
rows = []
for f in sorted(glob.glob(H + 'travail/resultat_lot*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8'), delimiter=';'):
        r['_lot'] = os.path.basename(f); rows.append(r)
out = []
for r in rows:
    fl = (r.get('fichier local') or '').strip()
    paths = [p.strip() for p in re.split(r'[,|]| ; ', fl) if p.strip()]
    txt = ''; found = []
    for p in paths:
        q = p if p.startswith('/') else os.path.join(H + 'paquet/sources/pages', p)
        if not os.path.exists(q):
            g = glob.glob(H + 'paquet/sources/pages/**/' + os.path.basename(p), recursive=True); q = g[0] if g else q
        if os.path.exists(q):
            found.append(q)
            base = re.sub(r'\.(html?|pdf|txt|json|xml)$', '', q)
            for t in (base + '.txt', q):
                if os.path.exists(t) and t.endswith('.txt'): txt += open(t, encoding='utf-8', errors='replace').read()
    pas = r.get('passage exact') or ''
    present = bool(pas.strip()) and norm(pas)[:120] in norm(txt)
    shaok = None
    if r.get('sha256', '').strip() and found:
        raws = [q for q in found if not q.endswith('.txt')] or found
        hs = {x.strip() for x in re.split(r'[|;,\s]+', r['sha256']) if len(x.strip()) == 64}; shaok = any(hashlib.sha256(open(q, 'rb').read()).hexdigest() in hs for q in raws)
    out.append({**r, '_verdict': canon_verdict(r.get('verdict', '')), '_fichiers': found, '_passage_present': present, '_sha_ok': shaok})
json.dump(out, open(H + 'travail/_controle.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lignes', len(out), 'lots', collections.Counter(o['_lot'] for o in out))
print('verdicts', collections.Counter(o['_verdict'] for o in out))
print('passage présent', collections.Counter(o['_passage_present'] for o in out), 'sha', collections.Counter(o['_sha_ok'] for o in out))
