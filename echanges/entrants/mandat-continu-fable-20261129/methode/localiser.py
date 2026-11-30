# -*- coding: utf-8 -*-
import json, re, os, glob, sys, hashlib
B = '/home/user/bascule_paquet/'
RG = {r['code']: r for r in json.load(open(B + 'etape3-2026-11-29/recu/REFERENCES-DES-GRANDEURS.json', encoding='utf-8'))}
D = json.load(open(B + 'etape3-2026-11-29/refs82.json'))
def variantes(v):
    v = str(v).strip(); V = set()
    m = re.match(r'^-?\d+(?:[.,]\d+)?$', v.replace(' ', ''))
    if not m: return [v] if v else []
    v = v.replace(' ', '').replace(',', '.'); neg = v.startswith('-'); v = v.lstrip('-')
    ent, _, dec = v.partition('.')
    if dec and set(dec) == {'0'}: dec = ''
    g = re.sub(r'(?<=\d)(?=(\d{3})+$)', ' ', ent)
    for e in {ent, g, g.replace(' ', ' '), g.replace(' ', '\xa0'), g.replace(' ', ','), g.replace(' ', '.')}:
        if dec:
            for s in (',', '.'):
                V.add(e + s + dec)
                if dec.endswith('0'): V.add(e + s + dec.rstrip('0'))
        else: V.add(e)
    return sorted(V, key=len, reverse=True)
def piece(f):
    c = sorted(glob.glob(B + 'preuves-v*/*/sources/' + os.path.basename(f))) if f else []
    return c[-1] if c else None
def localiser(code):
    r = RG[code]; p = piece(r.get('fichier'))
    out = dict(code=code, indicateur=r['indicateur'], valeur=r['valeur'], unite=r['unite'], periode=r['date_ou_periode'], champ=r['population_et_champ'], nature=r['nature'], fichier=os.path.basename(r.get('fichier') or ''), repere_registre=r['repere_dans_le_fichier'], limite=r.get('limite', ''))
    if not p: out.update(etat='pièce absente', ligne='', texte='', contexte='', sha=''); return out
    raw = open(p, 'rb').read(); out['sha'] = hashlib.sha256(raw).hexdigest(); out['chemin'] = p[len(B):]
    L = raw.decode('utf-8', errors='replace').split('\n'); V = variantes(r['valeur'])
    def cherche(strict):
        pat = [(r'(?<!\d)(?<!\d[.,])' + re.escape(v) + r'(?![.,]?\d)') if strict else (r'(?<!\d)' + re.escape(v) + r'(?:\.0)?(?!\d)') for v in V]
        return [i for i, l in enumerate(L) if any(re.search(p_, l) for p_ in pat)]
    hits = (cherche(True) or cherche(False)) if V else []
    toks = set(re.findall(r'\b(E_[A-Z0-9_]+|PC_[A-Z_0-9]+|\d{4}[A-Z]|OC\d+|GE\d+|10-49|D\d+[A-Z_0-9]*|S1[13]\w*|SI2|BAL|DEB|WRL_REST)\b', ' '.join([r['repere_dans_le_fichier'] or '', r['definition_et_denominateur'] or '', r['indicateur'] or '']))) | set(re.findall(r'\b(20\d\d)\b', r['date_ou_periode'] or ''))
    if hits and toks:
        sc = {i: sum(1 for t in toks if re.search(r'(?<![A-Z0-9_])' + re.escape(t) + r'(?![A-Z0-9_])', L[i])) for i in hits}; mx = max(sc.values())
        if mx: hits = [i for i in hits if sc[i] == mx]
    out['jetons'] = ' '.join(sorted(toks))
    m = re.search(r'(\d{1,6})', r['repere_dans_le_fichier'] or ''); cible = int(m.group(1)) - 1 if m and 'ligne' in (r['repere_dans_le_fichier'] or '').lower() or m and re.match(r'^\s*l\.', r['repere_dans_le_fichier'] or '') else None
    q = re.search(r'«\s*([^»]{8,})', r['repere_dans_le_fichier'] or '')
    if q:
        frag = re.sub(r'\s+', '', q.group(1))[:25]; fh = [i for i, l in enumerate(L) if frag in re.sub(r'\s+', '', l)]
        if fh: hits = sorted(set(hits) & set(range(fh[0] - 3, fh[0] + 4))) or fh[:1]; cible = fh[0]
    if not hits: out.update(etat='valeur non retrouvée dans la pièce', ligne=(cible + 1) if cible is not None else '', texte=(L[cible].strip() if cible is not None and cible < len(L) else ''), contexte='', occurrences=0); return out
    i = min(hits, key=lambda h: abs(h - cible)) if cible is not None else hits[0]
    ctx = ' / '.join(x.strip() for x in L[max(0, i - 2):i + 3] if x.strip())
    out.update(etat='valeur retrouvée' + ('' if cible is None or abs(i - cible) <= 2 else ' à une autre ligne que le repère'), ligne=i + 1, texte=L[i].strip(), contexte=ctx, occurrences=len(hits)); return out
if __name__ == '__main__':
    R = {}
    for e in D['S']:
        for c in D['per'][e]:
            if c not in R: R[c] = localiser(c)
    json.dump(R, open(B + 'etape3-2026-11-29/localisation.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    import collections; print(collections.Counter(v['etat'] for v in R.values()), len(R))
