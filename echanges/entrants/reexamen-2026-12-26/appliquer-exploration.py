"""Exploration détaillée (atlas) : reprend les textes du réexamen du 26/12 dans la couche d'affichage.
atlas-v13-data.js (référence) reste inchangé. Les textes viennent de appliquer.py ; les références, des tables déjà corrigées.
Usage, depuis la racine : python3 -I -B echanges/entrants/reexamen-2026-12-26/appliquer-exploration.py   (rejouable)"""
import ast, csv, io, json, pathlib, re, subprocess

R = pathlib.Path(__file__).resolve().parents[3]
D = R / 'dist'
CLE, V, AVANT = 'exploration_2026_12_26', '20261226u', 'bbbe8e73'


def eid(k):
    return ('EVP-' if re.match(r'P(AS|PO|A|I|L|J|RR)\d', k) else 'EVT-') + k


# Textes repris de appliquer.py, sans le rejouer.
src = (R / 'echanges/entrants/reexamen-2026-12-26/appliquer.py').read_text(encoding='utf-8')
TEXTES, ns = [], {'eid': eid, 're': re}
ns['txt'] = lambda k, a, b, c, d: TEXTES.append((k if k.startswith('EV') else eid(k), a, b))
NOMS = {'NR_FR', 'ETAT', 'DEPART', 'AJOUT_DEPART', 'SANS_CHIFFRE', 'NC', 'NC_DECISION', 'CRIT'}
for n in ast.parse(src).body:
    cibles = [x.id for t in getattr(n, 'targets', []) for x in ast.walk(t) if isinstance(x, ast.Name)]
    appel = isinstance(n, ast.Expr) and getattr(getattr(n.value, 'func', None), 'id', '') == 'txt'
    boucle = isinstance(n, ast.For) and 'txt(' in ast.get_source_segment(src, n) and 'STA-A1' in ast.get_source_segment(src, n)
    if NOMS & set(cibles) or appel or boucle:
        exec(compile(ast.Module([n], []), 'appliquer.py', 'exec'), ns)
TEXTES.append(('EVT-VAL-A3', 'estimation non réexaminée au regard de ce signal.', 'estimation réexaminée le 25/12/2026.'))

refs = {}
lire_csv = lambda s: {r['code']: r for r in csv.DictReader(io.StringIO(s), delimiter=';')}
f = 'dist/exports-v13/sources_references.csv'
avant = lire_csv(subprocess.check_output(['git', '-C', str(R), 'show', f'{AVANT}:{f}']).decode('utf-8-sig'))
for code, r in lire_csv((R / f).read_text(encoding='utf-8-sig')).items():
    d = {k: v for k, v in r.items() if code in avant and avant[code][k] != v and k not in ('fichier', 'repere_dans_le_fichier')}
    if d:
        refs[code] = d

p = D / 'corrections-finales-data.js'
t = p.read_bytes().decode('utf-8'); i = t.index('{'); C, n = json.JSONDecoder().raw_decode(t[i:])
C[CLE] = {
    'textes': [[k, a, b] for k, a, b in TEXTES if a],
    'etat': {eid(k): v[0] for k, v in ns['ETAT'].items()},
    'depart': {eid(k): v[0] for k, v in ns['DEPART'].items()},
    'ajout_depart': {eid(k): v[0] for k, v in ns['AJOUT_DEPART'].items()},
    'critere': {eid(k): v[0] for k, v in ns['CRIT'].items()},
    'refs': refs,
}
# Deux cas « si / sinon » (20 et 35 %) tous deux au-dessus des 15 % en cours depuis le 04/12 : retirés.
C['rechiffrage']['EVT-RES-A3']['sans_choix'] = True
p.write_bytes((t[:i] + json.dumps(C, ensure_ascii=False) + t[i + n:]).encode('utf-8'))


def patch(p, paires):
    s = p.read_bytes().decode('utf-8')
    for a, b in paires:
        if b not in s:
            assert a in s, (p.name, a)
            s = s.replace(a, b, 1)
    p.write_bytes(s.encode('utf-8'))


patch(D / 'corrections-finales-lecture.js', [
    ("function title(e){", "const X=f.%s||{textes:[],refs:{}};\n"
     "// Textes à jour du 26 décembre : remplacés à l'affichage, jamais dans l'objet brut ni dans l'historique.\n"
     "function maj(o,a,b){if(typeof o==='string')return b&&o.includes(b)?o:o.split(a).join(b);if(Array.isArray(o))return o.map(x=>maj(x,a,b));if(o&&typeof o==='object')return Object.fromEntries(Object.entries(o).map(([k,v])=>[k,k==='raw'||k==='historique'?v:maj(v,a,b)]));return o;}\n"
     "function textes(id,o){return X.textes.reduce((r,[k,a,b])=>k===id?maj(r,a,b):r,o);}\n"
     "function actualiser(e){let r=textes(e.id,e);const p=r.estimation_bascule,d=X.depart?.[e.id],a=X.ajout_depart?.[e.id],c=X.critere?.[e.id];if(p&&(d||a))r={...r,estimation_bascule:{...p,frequence_de_base:[d||p.frequence_de_base,a].filter(Boolean).join(' ')}};if(c)r={...r,definition:{...r.definition,critere_de_constat:r.definition.critere_de_constat+c}};return r;}\n"
     "function etat(id){return X.etat?.[id]||'';}\n"
     "function parCode(r){const m=X.refs[r.code];if(!m)return r;return {...r,...Object.fromEntries(Object.entries(m).filter(([k])=>k in r))};}\n"
     "function title(e){" % CLE),
    ("}).map(limite);}", "}).map(limite).map(r=>textes(e.id,parCode(r)));}"),
    ("function reference(id,r){if(!r)return r;", "function reference(id,r){if(!r)return r;r=textes(id,parCode(r));"),
    ("function historique(e){const h=historique7(e),n=f.rechiffrage_2026_12_26?.[e.id];if(!n)return h;if(n.constat)return [{date:n.date,version:'constat',statut_de_la_ligne:n.etat+' : prévision close ('+n.ancienne_centrale+' %, '+n.ancienne_fourchette.join(' à ')+' %)',motif:n.raison},...h];",
     "function historique(e){const h=historique7(e),n=f.rechiffrage_2026_12_26?.[e.id];if(!n)return h;if(n.constat)return [{date:n.date,version:'constat',statut_de_la_ligne:n.etat+' : prévision close ('+n.ancienne_centrale+' %, '+n.ancienne_fourchette.join(' à ')+' %)',motif:n.raison},...h.map(x=>/^en vigueur/.test(x.statut_de_la_ligne||'')?{...x,statut_de_la_ligne:'dernière estimation avant le constat'}:x)];"),
    ("window.BasculeCorrections={constat,", "window.BasculeCorrections={actualiser,etat,constat,"),
])
patch(D / 'atlas.js', [
    ("const final=window.BasculeCorrections;\n", "const final=window.BasculeCorrections;\nif(final?.actualiser)for(const id in data.events)data.events[id]=final.actualiser(data.events[id]);\n"),
    ("esc(window.BasculeCorrections?.constat?.(e.id)?.etat||e.etat)+'</strong>'", "esc(window.BasculeCorrections?.constat?.(e.id)?.etat||[e.etat,final?.etat?.(e.id)].filter(Boolean).join(' · '))+'</strong>'"),
])
for p in D.rglob('*.html'):
    s = p.read_bytes().decode('utf-8')
    s2 = re.sub(r'((?:corrections-finales-data|corrections-finales-lecture|atlas)\.js\?v=)2026\d{4}[a-z]', r'\g<1>' + V, s)
    if s2 != s:
        p.write_bytes(s2.encode('utf-8'))
print('ok', len(C[CLE]['textes']), 'textes,', len(refs), 'références')
