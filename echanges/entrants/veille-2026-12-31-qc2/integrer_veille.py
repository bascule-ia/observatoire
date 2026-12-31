"""Lot du 31/12/2026 : pièces neuves contre-relues, liées aux scénarios et aux événements. Aucune probabilité, verdict, rang,
état ni seuil ; evenements.csv et les tables d'estimations ne sont pas touchés. Modèle : veille-2026-12-31-zzzz, plus l'avance des dates de sources relues. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import csv, hashlib, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
DATE = '2026-12-31'
FAM = 'MONDE-2026-12-31-QC2'
PAR = "Observatoire, lot de veille du 31/12, passe B de 22 h 55 contre-relue"
VERBES = {'documente': ('documente', 'documents'), 'renforce': ('renforce', 'supports'), 'nuance': ('nuance', 'qualifies'), 'fragilise': ('fragilise', 'weakens'), 'neutre': ('documente', 'documents')}
DOCS = json.load(open(ICI + '/pieces.json', encoding='utf-8'))
LIENS = json.load(open(ICI + '/liens.json', encoding='utf-8'))
NATURE = {'primaire': ('Source primaire · Consultation : ', 'Primary source · Consulted: '),
          'secondaire': ('Source secondaire · Consultation : ', 'Secondary source · Consulted: ')}
EXP = R + 'dist/exports-v13/'


def lire(t):
    src = open(EXP + t + '.csv', encoding='utf-8', newline='').read()
    r = csv.DictReader(src.lstrip('\ufeff').splitlines(keepends=True), delimiter=';')
    return src, r.fieldnames, list(r)


def esc(s):
    return html.escape(s, quote=True)


def sources():
    """Pour chaque scénario lié : les sources à citer (pièces neuves et pièces déjà en base)."""
    A = {}
    for d in DOCS:
        s = {'url': d['url'], 'author': d['auteur_fr'], 'author_en': d['auteur_en'], 'title': d['titre'], 'title_en': d['titre_en'],
             'date': d['date_publication'], 'reading': d['lecture'], 'consulted': DATE, 'fr': d['conclusions'], 'en': d['conclusions_en'],
             'note': d['statut'] + ('. Limites : ' + d['limites'] if d['limites'] else '')}
        for sc, _, _ in d['scenarios']:
            A.setdefault(sc, []).append(s)
    base = {r['document']: r for r in lire('documents')[2]}
    for x in LIENS:
        r = base[x['document']]
        A.setdefault(x['scenario'], []).append({'url': r['url'], 'author': r['institutions'] or r['auteurs'], 'author_en': r['institutions'] or r['auteurs'],
            'title': r['titre'], 'title_en': r['titre'], 'date': r['date_publication'], 'reading': 'primaire', 'consulted': DATE,
            'fr': x['fr'], 'en': x['en'], 'note': r['statut_acces']})
    return A


def referentiel(A):
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    fige = lambda: {k: json.dumps([e.get('rank'), e.get('probability'), e.get('tracking'), e.get('observatory_estimate')]) for k, e in E.items()}
    avant, fait = fige(), []
    for sid, liste in sorted(A.items()):
        if sid not in E:
            continue
        e = E[sid]
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        neuves = [{k: s[k] for k in ('url', 'author', 'title', 'date', 'reading', 'consulted', 'note')} for s in liste if s['url'] not in urls]
        if neuves:
            e.setdefault('secondary_sources', []).extend(neuves)
            e.setdefault('changes', []).append({'date': DATE, 'by': PAR, 'what': 'secondary_sources (lot du 31/12, passe B de 22 h 55)'})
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
    did = {r['url']: r['document'] for r in lire('documents')[2]}
    M = R + 'traduction/memoire-en.json'
    mem = json.load(open(M, encoding='utf-8'))
    n, sans = 0, []
    for sid, liste in sorted(A.items()):
        for en, rel in enumerate(('dist/scenarios/', 'dist/en/scenarios/')):
            f = R + rel + sid.lower() + '.html'
            if not os.path.exists(f):
                sans.append(sid); continue
            h = h0 = open(f, encoding='utf-8', newline='').read()
            bloc = ''
            for s in liste:
                if 'href="%s"' % esc(s['url']) in h + bloc:
                    continue
                note = ('Check of 31 December 2026 (%s): documents the scenario. Record: exports-v13/documents.csv.' if en else
                        'Vérification du 31 décembre 2026 (%s) : documente le scénario. Fiche : exports-v13/documents.csv.') % did[s['url']]
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p>%s</p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (esc(s['url']), esc(s['author_en' if en else 'author']), esc(s['title_en' if en else 'title']), s['date'],
                            esc(s['en' if en else 'fr']), esc(NATURE[s['reading']][en] + DATE), esc(note)))
            i = h.find('<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution'))
            assert i >= 0, f
            fin = h.find('</section>', i)
            h = h[:fin] + bloc + h[fin:]
            if h != h0:
                open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
        for s in liste:
            mem['fr_en'].setdefault(s['fr'], s['en'])
    for d in DOCS:
        mem['fr_en'].setdefault(d['conclusions'], d['conclusions_en'])
    json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return n, sorted(set(sans))


def base():
    T = {t: lire(t) for t in ('documents', 'documents_scenarios', 'documents_evenements')}
    urls = {r['url'] for r in T['documents'][2]}
    n = max(int(r['document'].split('-')[-1]) for r in T['documents'][2])
    ajout = {t: [] for t in T}
    for d in DOCS:
        if d['url'] in urls:
            continue
        n += 1; did = 'DOC-VEI-%04d' % n
        ajout['documents'].append(dict(document=did, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'],
            date_publication=d['date_publication'], url=d['url'], type=d['type'], langue=d['langue'],
            perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'], conclusions_principales=d['conclusions'],
            limites_methodologiques=d['limites'], acteurs_associes='', scenarios_associes=' | '.join(sorted({s for s, _, _ in d['scenarios']})),
            statut_acces=d['statut'], date_derniere_verification=DATE, familles_de_veille=FAM))
        ajout['documents_scenarios'] += [dict(document=did, scenario=s, lien=l, explication=x) for s, l, x in d['scenarios']]
        ajout['documents_evenements'] += [dict(document=did, evenement=e, lien=l, grandeur='', valeur='', passage=d['passages'][0],
            explication=x, date=DATE) for e, l, x in d['evenements']]
    paires = {(r['document'], r['scenario']) for r in T['documents_scenarios'][2] + ajout['documents_scenarios']}
    for x in LIENS:
        if (x['document'], x['scenario']) not in paires:
            ajout['documents_scenarios'].append(dict(document=x['document'], scenario=x['scenario'], lien=x['lien'], explication=x['fr']))
    faits = {(r['document'], r['evenement']) for r in T['documents_evenements'][2] + ajout['documents_evenements']}
    for x in json.load(open(ICI + '/liens-evenements.json', encoding='utf-8')):
        if (x['document'], x['evenement']) not in faits:
            ajout['documents_evenements'].append(dict(x, date=DATE))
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
    if FAM not in k['meta']['familles']:
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': OBJET,
        'controle_des_passages': {'passage contre-relu (passe B de 22 h 55)': sum(len(d['passages']) for d in DOCS)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


OBJET = "Lot du 31/12/2026 : pièces neuves contre-relues."

def dates():
    V = set(json.load(open(ICI + '/sources-reverifiees.json', encoding='utf-8')))
    f = EXP + 'documents.csv'
    src = open(f, encoding='utf-8', newline='').read()
    champs = lire('documents')[1]
    i = [c.lstrip('\ufeff') for c in champs].index('date_derniere_verification')
    eol = '\r\n' if '\r\n' in src else '\n'
    rows = list(csv.reader(io.StringIO(src, newline=''), delimiter=';'))
    n = 0
    for r in rows[1:]:
        if r[0] in V and r[i] < DATE:
            r[i] = DATE; n += 1
    if n:
        out = io.StringIO(newline='')
        csv.writer(out, delimiter=';', lineterminator=eol).writerows(rows)
        open(f, 'w', encoding='utf-8', newline='').write(out.getvalue())
        K = R + 'dist/data/connaissances.json'
        k = json.load(open(K, encoding='utf-8'))
        for r in k['documents']:
            if r.get('document') in V and r.get('date_derniere_verification', DATE) < DATE:
                r['date_derniere_verification'] = DATE
        json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('dates avancées', n)


TEXTES = [("[déclaré par une entreprise] L'emploi total tient grâce au renouvellement : des profils « natifs de l'IA » remplacent une partie des salariés expérimentés.", "[hypothèse des auteurs] La stabilité de l'emploi total pourrait s'expliquer par une forte rotation : mouvements de salariés expérimentés entre éditeurs de logiciels, ou embauche de profils « natifs de l'IA » à la place de certains anciens."), ("il y a un risque d'ajustement si les revenus ne suivent pas.", "il y a un risque d'ajustement si les profits ne suivent pas."), ("[constat] L'ITCEQ, institut public, admet que les effets de l'IA sur la productivité ne sont pas encore visibles.", "[constat] L'ITCEQ, institut public, note que les effets de l'IA sur la productivité ne sont pas encore pleinement visibles (observation générale, non mesurée pour la Tunisie).")]


def corriger():
    C = json.load(open(ICI + '/corrections-fiches.json', encoding='utf-8'))
    f = EXP + 'documents.csv'
    src = open(f, encoding='utf-8', newline='').read()
    champs = [c.lstrip('\ufeff') for c in lire('documents')[1]]
    rows = list(csv.reader(io.StringIO(src, newline=''), delimiter=';'))
    K = R + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    n = 0
    for c in C:
        i = champs.index(c['champ'])
        for r in rows[1:]:
            if r[0] == c['document'] and r[i] == c['ancien']:
                r[i] = c['nouveau']; n += 1
        for r in k['documents']:
            if r.get('document') == c['document'] and r.get(c['champ']) == c['ancien']:
                r[c['champ']] = c['nouveau']
    if n:
        out = io.StringIO(newline='')
        csv.writer(out, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n').writerows(rows)
        open(f, 'w', encoding='utf-8', newline='').write(out.getvalue())
        json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in (f, K):
        t = open(p, encoding='utf-8', newline='').read()
        u = t
        for a, b in TEXTES:
            u = u.replace(a, b)
        if u != t:
            open(p, 'w', encoding='utf-8', newline='').write(u)
    print('champs corrigés', n)


if __name__ == '__main__':
    corriger()
    base()
    dates()
    A = sources()
    print('scénarios', len(referentiel(A)))
    print('pages, sans page', pages(A))
    P = R + 'dist/data/evaluations.json'
    h = hashlib.sha256(open(R + 'dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    t = open(P, encoding='utf-8', newline='').read()
    open(P, 'w', encoding='utf-8', newline='').write(re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, t))
