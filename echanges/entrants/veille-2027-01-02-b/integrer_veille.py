"""Lot du 2/01/2027 (b) : relier des pièces déjà en base à des scénarios et événements.
Aucune pièce neuve ; aucune probabilité, verdict, rang, état ni seuil. Modèle : veille-2027-01-01-lotb26h.
Idempotent. Usage : python3 -I -B <ce fichier>
"""
import csv, hashlib, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
DATE = '2027-01-02'
PAR = "Observatoire, lot de veille du 2/01, pièces reliées"
VERBES = {'documente': ('documente', 'documents'), 'nuance': ('nuance', 'qualifies')}
LIENS = json.load(open(ICI + '/liens.json', encoding='utf-8'))
EVTS = json.load(open(ICI + '/liens-evenements.json', encoding='utf-8'))
NATURE = {'primaire': ('Source primaire · Consultation : ', 'Primary source · Consulted: '),
          'secondaire': ('Source secondaire · Consultation : ', 'Secondary source · Consulted: ')}
EXP = R + 'dist/exports-v13/'


def lire(t):
    src = open(EXP + t + '.csv', encoding='utf-8', newline='').read()
    r = csv.DictReader(src.lstrip('\ufeff').splitlines(keepends=True), delimiter=';')
    return src, r.fieldnames, list(r)


def esc(s):
    return html.escape(s, quote=True)


def jour_en(d):
    y, m, j = map(int, d.split('-'))
    return '%d %s %d' % (j, ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][m - 1], y)


def sources():
    base = {r['document']: r for r in lire('documents')[2]}
    A = {}
    for x in LIENS:
        assert x['lien'] in VERBES
        r = base[x['document']]
        A.setdefault(x['scenario'], []).append({'doc': x['document'], 'lien': x['lien'], 'url': r['url'], 'author': x['auteur'],
            'author_en': x['auteur_en'], 'title': r['titre'], 'title_en': x['titre_en'], 'date': r['date_publication'],
            'reading': x['lecture'], 'consulted': r['date_derniere_verification'], 'fr': x['fr'], 'en': x['en'], 'note': r['statut_acces']})
    return A


def referentiel(A):
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    fige = lambda: {k: json.dumps([e.get('rank'), e.get('probability'), e.get('tracking'), e.get('observatory_estimate')]) for k, e in E.items()}
    avant, fait = fige(), []
    for sid, liste in sorted(A.items()):
        e = E[sid]
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        neuves = [{k: s[k] for k in ('url', 'author', 'title', 'date', 'reading', 'consulted', 'note')} for s in liste if s['url'] not in urls]
        if neuves:
            e.setdefault('secondary_sources', []).extend(neuves)
            e.setdefault('changes', []).append({'date': DATE, 'by': PAR, 'what': 'secondary_sources (pièces déjà en base reliées)'})
            fait.append(sid)
    assert avant == fige()
    if fait:
        data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary':
            'Sources ajoutées à %d scénarios. Aucune probabilité changée.' % len(fait)})
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    return fait


def pages(A):
    M = R + 'traduction/memoire-en.json'
    mem = json.load(open(M, encoding='utf-8'))
    n, neufs = 0, False
    for sid, liste in sorted(A.items()):
        for en, rel in enumerate(('dist/scenarios/', 'dist/en/scenarios/')):
            f = R + rel + sid.lower() + '.html'
            h = h0 = open(f, encoding='utf-8', newline='').read()
            bloc = ''
            for s in liste:
                if 'href="%s"' % esc(s['url']) in h + bloc:
                    continue
                verbe = VERBES[s['lien']][en]
                note = ('Linked on %s (%s): %s the scenario. Record: exports-v13/documents.csv.' if en else
                        'Rapprochement du %s (%s) : %s le scénario. Fiche : exports-v13/documents.csv.') % (
                        jour_en(DATE) if en else '2 janvier 2027', s['doc'], verbe)
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p>%s</p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (esc(s['url']), esc(s['author_en' if en else 'author']), esc(s['title_en' if en else 'title']), s['date'],
                            esc(s['en' if en else 'fr']), esc(NATURE[s['reading']][en] + s['consulted']), esc(note)))
            i = h.find('<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution'))
            assert i >= 0, f
            fin = h.find('</section>', i)
            h = h[:fin] + bloc + h[fin:]
            if h != h0:
                open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
        for s in liste:
            if s['fr'] not in mem['fr_en']:
                mem['fr_en'][s['fr']] = s['en']; neufs = True
    if neufs:
        json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return n


def base():
    T = {t: lire(t) for t in ('documents_scenarios', 'documents_evenements')}
    docs = {r['document'] for r in lire('documents')[2]}
    assert all(x['document'] in docs for x in LIENS + EVTS)
    paires = {(r['document'], r['scenario']) for r in T['documents_scenarios'][2]}
    faits = {(r['document'], r['evenement']) for r in T['documents_evenements'][2]}
    ajout = {'documents_scenarios': [dict(document=x['document'], scenario=x['scenario'], lien=x['lien'], explication=x['fr'])
                                     for x in LIENS if (x['document'], x['scenario']) not in paires],
             'documents_evenements': [dict(x, date=DATE) for x in EVTS if (x['document'], x['evenement']) not in faits]}
    print({k: len(v) for k, v in ajout.items()})
    if not any(ajout.values()):
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    K = R + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items():
        src, champs, anciens = T[t]
        champs = [c.lstrip('\ufeff') for c in champs]
        rows = [{c: r.get(c, '') for c in champs} for r in rows]
        eol = '\r\n' if '\r\n' in src else '\n'
        out = io.StringIO(newline='')
        csv.DictWriter(out, fieldnames=champs, delimiter=';', lineterminator=eol).writerows(rows)
        open(EXP + t + '.csv', 'w', encoding='utf-8', newline='').write(src + ('' if src.endswith('\n') else eol) + out.getvalue())
        total = len(anciens) + len(rows)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = total
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(total)
        if t in k:
            k[t] += rows
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    base()
    A = sources()
    print('scénarios', len(referentiel(A)))
    print('pages', pages(A))
    P = R + 'dist/data/evaluations.json'
    h = hashlib.sha256(open(R + 'dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    t = open(P, encoding='utf-8', newline='').read()
    u = re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, t)
    if u != t:
        open(P, 'w', encoding='utf-8', newline='').write(u)
