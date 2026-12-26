"""25/12/2026 (w) : 6 sources et 8 mesures officielles relues à leur adresse, 5 liens document→événement, part du travail américaine
portée à 93,3 (FRED) et rapport DREES 2024 à 4,28 (tableau). Mesures déjà présentes dans evenement_sources non reprises. Anciennes
valeurs conservées (corrections.json). Aucune probabilité, aucun scénario nouveau, aucun état d'événement ; evenements.csv et les tables
d'estimations ne sont pas touchés. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import csv, glob, hashlib, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
DATE = '2026-12-25'
FAM = 'MONDE-2026-12-25-W'
PAR = "Claude (Anthropic), passe mondiale, demande de Clément du 25/12/2026, source ouverte et relue, lot de veille du jour"
VERBES = {'renforce': ('renforce', 'supports'), 'nuance': ('nuance', 'qualifies'), 'fragilise': ('fragilise', 'weakens'), 'documente': ('documente', 'documents')}
DOCS = json.load(open(ICI + '/donnees.json', encoding='utf-8'))
TITRES = {'signals': ('Signaux à surveiller', 'Signals to watch'), 'counterevidence': ('Éléments contradictoires', 'Contradictory evidence')}
NATURE = {'primaire': ('Source primaire · Consultation : ', 'Primary source · Consulted: '),
          'secondaire': ('Source secondaire · Consultation : ', 'Secondary source · Consulted: ')}
VIDES = ('<p class="fnote">Non renseignés. Cette absence ne confirme pas le scénario.</p>',)


def ajouts():
    A = {}
    for d in DOCS:
        rr = {'url': d['url'], 'author': d['auteur_fr'], 'author_en': d['auteur_en'], 'title': d['titre'], 'date': d['date_publication'], 'reading': d['lecture'],
              'consulted': DATE, 'note': d['statut'] + '. Limites : ' + d['limites']}
        for a in d['ajouts']:
            e = A.setdefault(a['sc'], {'signals': [], 'counterevidence': [], 'sources': []})
            e[a['champ']].append((a['fr'], a['en']))
            if all(s['url'] != d['url'] for s in e['sources']):
                e['sources'].append(rr)
    return A


def referentiel(A):
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    fige = lambda: {k: json.dumps([e.get('rank'), e.get('probability'), e.get('tracking'), e.get('observatory_estimate')]) for k, e in E.items()}
    avant, fait = fige(), []
    for sid, aj in A.items():
        if sid not in E:
            continue
        e, neuf = E[sid], False
        for champ in ('signals', 'counterevidence'):
            for fr, _ in aj[champ]:
                if fr not in e[champ]:
                    e[champ].append(fr); neuf = True
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend({k: x for k, x in s.items() if k != 'author_en'} for s in aj['sources'] if s['url'] not in urls)
        if neuf:
            e['changes'].append({'date': DATE, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (passe du 25/12, lot w)'})
            fait.append(sid)
    assert avant == fige()
    if fait:
        data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary':
            '%d documents : signaux et éléments contradictoires ajoutés à %d scénarios. Aucune probabilité changée.' % (len(DOCS), len(fait))})
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    return fait


def esc(s):
    return html.escape(s, quote=True)


def poser(h, champ, textes, en):
    """Ajoute les paragraphes sous le bon sous-titre ; le crée dans la section de suivi s'il manque."""
    bloc = ''.join('<p>' + esc(t) + '</p>' for t in textes if esc(t) not in h)
    if not bloc:
        return h
    tag = '<h3>%s</h3>' % TITRES[champ][en]
    suivi = '<h2>%s</h2>' % ('Tracking, signals and contradictions' if en else 'Suivi, signaux et contradictions')
    if tag in h:
        i = h.find(tag) + len(tag)
        for vide in VIDES:
            if h.startswith(vide, i):
                h = h[:i] + h[i + len(vide):]
        fin = min(x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0)
        return h[:fin] + bloc + h[fin:]
    assert suivi in h, suivi
    fin = h.find('</section>', h.find(suivi))
    return h[:fin] + tag + bloc + h[fin:]


def pages(A):
    rows = list(csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
    did = {r['url']: r['document'] for r in rows}
    lien = {(l['document'], l['scenario']): l['lien'] for l in
            csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
    M = R + 'traduction/memoire-en.json'
    mem = json.load(open(M, encoding='utf-8'))
    n = 0
    for sid, aj in A.items():
        for en, rel in enumerate(('dist/scenarios/', 'dist/en/scenarios/')):
            f = R + rel + sid.lower() + '.html'
            h = h0 = open(f, encoding='utf-8', newline='').read()
            for champ in ('signals', 'counterevidence'):
                h = poser(h, champ, [t[en] for t in aj[champ]], en)
            bloc = ''
            for s in aj['sources']:
                if 'href="%s"' % esc(s['url']) in h:
                    continue
                d = did[s['url']]; l = VERBES[lien.get((d, sid), 'documente')][en]
                note = ('Check of 25 December 2026 (%s): %s the scenario. Record: exports-v13/documents.csv.' if en else
                        'Vérification du 25 décembre 2026 (%s) : %s le scénario. Fiche : exports-v13/documents.csv.') % (d, l)
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (esc(s['url']), esc(s['author_en' if en else 'author']), esc(s['title']), s['date'],
                            esc(NATURE[s['reading']][en] + DATE), esc(note)))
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


def base():
    EXP = R + 'dist/exports-v13/'
    def lire(t):
        src = open(EXP + t + '.csv', encoding='utf-8', newline='').read()
        r = csv.DictReader(src.lstrip('\ufeff').splitlines(keepends=True), delimiter=';')
        return src, r.fieldnames, list(r)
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
        if d.get('mesure'):
            for r in ajout['documents_evenements'][-len(d['evenements']):]:
                r['grandeur'], r['valeur'] = d['mesure']
    did = {r['url']: r['document'] for t in ('documents',) for r in T[t][2] + ajout[t]}
    concl = {r['document']: r['conclusions_principales'] for r in T['documents'][2]}
    paires = {(r['document'], r['evenement']) for r in T['documents_evenements'][2] + ajout['documents_evenements']}
    for x in json.load(open(ICI + '/liens.json', encoding='utf-8')):
        if (x['document'], x['evenement']) not in paires:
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
    ctl = json.load(open(ICI + '/CONTROLE.json', encoding='utf-8'))
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': OBJET,
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in ctl)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


OBJET = ("Passe du 25/12/2026, lot w : nodules pulmonaires, emploi des jeunes (Corée, Israël), productivité et dépenses américaines, "
         "mesures officielles d'événements ; corrections FRED et DREES.")

def corriger():
    os.chdir(R)
    C = json.load(open(ICI + '/corrections.json', encoding='utf-8'))
    lire = lambda f: open(f, encoding='utf-8', newline='').read()
    ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
    ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False), lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
    PAIRES = [(c['ancien'], c['fr'], c) for c in C] + [(c['ancien_en'], c['en'], c) for c in C if c['ancien_en']]


    def remplacer(t, faits=None):
        for a, b, c in PAIRES:
            for e in ENC:
                x, y = e(a), e(b)
                # Déjà corrigé si le nouveau texte contient l'ancien : on protège les occurrences corrigées.
                if x in t:
                    n = t.replace(y, '\0').replace(x, y).replace('\0', y)
                    if n != t and faits is not None:
                        faits.add(c['sujet'])
                    t = n
        return t


    faits = set()
    fichiers = [f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js', '.csv'))]
    fichiers += ['traduction/memoire-en.json']
    colonnes = lambda t: [len(r) for r in csv.reader(io.StringIO(t, newline=''), delimiter=';')]
    for f in sorted(fichiers):
        if re.search(r'exports-v13/(evenements\.csv|estimations)|exports-v11/', f):
            continue
        t = lire(f); n = remplacer(t, faits)
        if n != t:
            if f.endswith('.csv'):
                assert colonnes(n) == colonnes(t), f
            elif f.endswith('.json'):
                json.loads(n.lstrip('\ufeff'))
            ecrire(f, n)

    # Référentiel : textes seulement, l'historique n'est pas réécrit.
    P = 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    fige = lambda: json.dumps([[e.get(k) for k in ('id', 'rank', 'probability', 'tracking')] + [{k: v for k, v in (e.get('observatory_estimate') or {}).items() if not k.startswith(('why', 'event'))}] for e in data['entries']])
    avant = fige()


    def parcourir(o):
        if isinstance(o, dict):
            return {k: v if k in ('changes', 'changelog') else parcourir(v) for k, v in o.items()}
        if isinstance(o, list):
            return [parcourir(v) for v in o]
        return remplacer(o) if isinstance(o, str) else o


    modifies = []
    for i, e in enumerate(data['entries']):
        n = parcourir(e)
        if n != e:
            n.setdefault('changes', []).append({'date': '2026-12-25', 'by': 'Claude (Anthropic), lot de veille w',
                                                'what': 'part du travail et rapport DREES corrigés à la source (corrections.json)'})
            data['entries'][i] = n; modifies.append(e['id'])
    assert avant == fige()
    if modifies:
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
    ecrire('dist/data/scenarios.json', lire(P).replace('\r\n', '\n').replace('\n', '\r\n'))
    print('corrections', sorted(faits), modifies)


if __name__ == '__main__':
    base()
    A = ajouts()
    print('scénarios', referentiel(A))
    print('pages', pages(A))
    corriger()
    P = R + 'dist/data/evaluations.json'
    h = hashlib.sha256(open(R + 'dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    t = open(P, encoding='utf-8', newline='').read()
    open(P, 'w', encoding='utf-8', newline='').write(re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, t))
