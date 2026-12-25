"""25/12/2026 (j) : DOC-VEI-0600 et 0625 actualisées (l'ancienne valeur reste), 0644 et 0570 corrigées. Aucune probabilité, aucun scénario nouveau. Idempotent. Après integrer_veille.py.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-j/integrer_changements.py
"""
import csv, glob, hashlib, html, importlib.util, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


l = charger('l', ICI + '/integrer_veille.py')
R, esc = l.R, l.esc
C = json.load(open(ICI + '/changements.json', encoding='utf-8'))
VALEURS = json.load(open(ICI + '/valeurs.json', encoding='utf-8'))


def ajouts():
    A = {}
    for d in VALEURS:
        src = {'url': d['url'], 'author': d['auteur'], 'title': d['titre'], 'date': d['date'], 'reading': d['lecture'], 'consulted': l.DATE,
               'note': 'Valeur actualisée (%s). Passage vérifié à la source.' % d['document']}
        for c in d['cibles']:
            e = A.setdefault(c['sc'], {'signals': [], 'counterevidence': [], 'sources': []})
            e[c['champ']].append((d['fr'], d['en']))
            if all(s['url'] != d['url'] for s in e['sources']):
                e['sources'].append(dict(src, document=d['document']))
    return A


def referentiel(A):
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    fige = lambda: [json.dumps([e.get('rank'), e.get('probability'), e.get('tracking'), e.get('observatory_estimate')]) for e in E.values()]
    avant, fait = fige(), []
    for sid, aj in A.items():
        e, neuf = E[sid], False
        for champ in ('signals', 'counterevidence'):
            for fr, _ in aj[champ]:
                if fr not in e[champ]:
                    e[champ].append(fr); neuf = True
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(
            {k: v for k, v in s.items() if k != 'document'} for s in aj['sources'] if s['url'] not in urls)
        if neuf:
            e['changes'].append({'date': l.DATE, 'by': l.PAR, 'what': 'signals, counterevidence, secondary_sources (valeurs datées actualisées)'})
            fait.append(sid)
    assert avant == fige()
    if fait:
        data['changelog'].append({'date': l.DATE, 'version': data.get('schema_version'), 'by': l.PAR, 'summary':
            'Valeurs datées actualisées sur %d scénarios, anciennes valeurs conservées. Aucune probabilité changée.' % len(fait)})
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    return fait


def pages(A):
    M = R + 'traduction/memoire-en.json'
    mem = json.load(open(M, encoding='utf-8'))
    n = 0
    for sid, aj in A.items():
        for en, rel in enumerate(('dist/scenarios/', 'dist/en/scenarios/')):
            f = R + rel + sid.lower() + '.html'
            h = h0 = open(f, encoding='utf-8', newline='').read()
            for champ in ('signals', 'counterevidence'):
                h = l.poser(h, champ, [t[en] for t in aj[champ]], en)
            bloc = ''
            for s in aj['sources']:
                if 'href="%s"' % esc(s['url']) in h:
                    continue
                note = ('Updated value, checked on 25 December 2026 (%s). Record: exports-v13/documents.csv.' if en else
                        'Valeur actualisée, vérifiée le 25 décembre 2026 (%s). Fiche : exports-v13/documents.csv.') % s['document']
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (esc(s['url']), esc(s['author']), esc(s['title']), s['date'], esc(l.NATURE[s['reading']][en] + l.DATE), esc(note)))
            i = h.find('<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution'))
            assert i >= 0, f
            fin = h.find('</section>', i)
            h = h[:fin] + bloc + h[fin:]
            if h != h0:
                open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
        for champ in ('signals', 'counterevidence'):
            for fr, en_ in aj[champ]:
                mem['fr_en'][fr] = en_
    json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return n


def lire(f):
    return open(f, encoding='utf-8', newline='').read()


def ecrire(f, t):
    open(f, 'w', encoding='utf-8', newline='').write(t)


def remplacer():
    """Remplace chaque texte, brut ou échappé HTML, dans tout ce qui est publié."""
    fichiers = [f for d in ('dist', 'referentiel', 'traduction') for f in glob.glob(R + d + '/**/*', recursive=True)
                if f.endswith(('.html', '.json', '.js', '.csv')) and '/audit-consequences/' not in f]
    paires = []
    for ancien, neuf in C['remplacements']:
        assert ancien not in neuf and ';' not in neuf, ancien  # les CSV sont séparés par « ; »
        paires += [(ancien, neuf), (html.escape(ancien), html.escape(neuf))]
    n = 0
    for f in fichiers:
        t = t0 = lire(f)
        for a, b in paires:
            t = t.replace(a, b)
        if t != t0:
            ecrire(f, t); n += 1
    return n


def fiches():
    E = R + 'dist/exports-v13/'
    K = R + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    tables = {'documents': l.v.g.lire(E + 'documents.csv')}
    docs = tables['documents'][2]
    for did, champs in C['fiches'].items():
        for rows in (docs, k['documents']):
            r = next(x for x in rows if x['document'] == did)
            for champ, val in champs.items():
                if champ.endswith('+'):
                    if val not in r[champ[:-1]]:
                        r[champ[:-1]] = (r[champ[:-1]] + ' ' + val).strip()
                else:
                    r[champ] = val
    tables['donnees_quantitatives'] = l.v.g.lire(E + 'donnees_quantitatives.csv')
    for rows in (tables['donnees_quantitatives'][2], k['donnees_quantitatives']):
        for did, ancien, neuf in C['periodes']:
            for r in rows:
                if r['document'] == did and r['periode'] == ancien:
                    r['periode'] = neuf
        for q in C['quanti']:
            if not any(r['document'] == q['document'] and r['periode'] == q['periode'] for r in rows):
                rows.append(dict(q))
    total = str(len(tables['donnees_quantitatives'][2]))
    F = json.load(open(E + '_fichiers.json', encoding='utf-8'))
    if isinstance(F.get('donnees_quantitatives.csv'), dict) and 'lignes' in F['donnees_quantitatives.csv']:
        F['donnees_quantitatives.csv']['lignes'] = int(total)
    json.dump(F, open(E + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    dico = list(csv.reader(lire(E + 'DICTIONNAIRE-DES-CHAMPS.csv').splitlines(True), delimiter=';'))
    for li in dico[1:]:
        if li and li[0] == 'donnees_quantitatives.csv' and len(li) > 4:
            li[4] = total
    with open(E + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    for t, (src, champs, rows) in tables.items():
        with open(E + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            d = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n')
            d.writeheader(); d.writerows(rows)
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    print('fichiers corrigés', remplacer())
    fiches()
    A = ajouts()
    print('scénarios', referentiel(A))
    print('pages', pages(A))
    P = R + 'dist/data/evaluations.json'
    h = hashlib.sha256(open(R + 'dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    ecrire(P, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(P)))
