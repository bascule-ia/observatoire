"""25/12/2026 (g) : résultats favorables mesurés (7 sources) et fiches exploratoires SC-160, 164, 175, 177 (5 sources ;
le nez électronique SC-155 écarté, lien avec l'IA faible). Les signaux des fiches SC-152 à 180 vont dans leur registre
(dist/data/scenarios-*-2026-12-12.json) et sur leur carte des pages /sujets/. Aucune probabilité, aucun scénario nouveau. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-g/integrer_veille.py --dossier <textes> [--ecrire]
  <textes> : les favorables-*.txt et sc152-*.txt de la passe.
"""
import argparse, csv, html, importlib.util, json, os, re, tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-25'
FAM = 'MONDE-2026-12-25-H'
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
        rr = {'url': d['url'], 'author': d['institutions'], 'title': d['titre'], 'date': d['date_publication'], 'reading': d['lecture'],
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
        e, neuf = E[sid], False
        for champ in ('signals', 'counterevidence'):
            for fr, _ in aj[champ]:
                if fr not in e[champ]:
                    e[champ].append(fr); neuf = True
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(s for s in aj['sources'] if s['url'] not in urls)
        if neuf:
            e['changes'].append({'date': DATE, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (passe du 25/12, résultats favorables)'})
            fait.append(sid)
    assert avant == fige()
    if fait:
        data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary':
            '%d sources : signaux et éléments contradictoires ajoutés à %d scénarios. Aucune probabilité changée.' % (len(DOCS), len(fait))})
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
                         % (esc(s['url']), esc(s['author']), esc(s['title']), s['date'],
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


# Fiches exploratoires : registre JSON + carte sur la page de sujet (elles n'ont pas de page /scenarios/).
REGISTRES = {'frontieres-technologiques': 'frontieres', 'opacite-humaine': 'opacite-humaine'}
ETIQUETTES = {'signals': ('Signaux à surveiller :', 'Signals to watch:'), 'counterevidence': ('Éléments contradictoires :', 'Contradictory evidence:')}
IDS = set()
for nom in REGISTRES.values():
    IDS |= {e['id'] for e in json.load(open(R + 'dist/data/scenarios-%s-2026-12-12.json' % nom, encoding='utf-8'))['entries']}


class JsonElargi:
    """verser() n'admet que le top 100 : on lui ajoute les identifiants exploratoires, sans toucher au script d'origine."""
    def __getattr__(self, n):
        return getattr(json, n)

    def load(self, f):
        d = json.load(f)
        if f.name.endswith('scenarios-top100.json'):
            d['entries'] += [{'id': i} for i in IDS]
        return d


def exploratoires(A):
    n = 0
    mem_f = R + 'traduction/memoire-en.json'
    mem = json.load(open(mem_f, encoding='utf-8'))
    for page, nom in REGISTRES.items():
        P = R + 'dist/data/scenarios-%s-2026-12-12.json' % nom
        brut = open(P, encoding='utf-8', newline='').read()
        data = json.loads(brut)
        for e in data['entries']:
            aj = A.get(e['id'])
            if not aj:
                continue
            for champ in ('signals', 'counterevidence'):
                l = e.setdefault(champ, [])
                l.extend(fr for fr, _ in aj[champ] if fr not in l)
                mem['fr_en'].update(dict(aj[champ]))
            urls = {s['url'] for s in e.get('secondary_sources', [])}
            e.setdefault('secondary_sources', []).extend(s for s in aj['sources'] if s['url'] not in urls)
            for en, rel in enumerate(('dist/sujets/', 'dist/en/sujets/')):
                f = R + rel + page + '.html'
                h = h0 = open(f, encoding='utf-8', newline='').read()
                bloc = ''
                for champ in ('signals', 'counterevidence'):
                    for i, t in enumerate(aj[champ]):
                        if esc(t[en]) in h:
                            continue
                        url = next(s['url'] for d, s in SOURCES if any(a['fr'] == t[0] for a in d))
                        bloc += '<p><b>%s</b> %s <a href="%s" target="_blank" rel="noopener">Source</a></p>' % (ETIQUETTES[champ][en], esc(t[en]), esc(url))
                if bloc:
                    fin = h.index('<!-- BASCULE ESTIMATION %s START' % e['id'])
                    h = h[:fin] + bloc + h[fin:]
                if h != h0:
                    open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
        neuf = json.dumps(data, ensure_ascii=False, indent=2)
        fin = brut[len(brut.rstrip()):]
        open(P, 'w', encoding='utf-8', newline='').write((neuf.replace('\n', '\r\n') if '\r\n' in brut else neuf) + fin)
    json.dump(mem, open(mem_f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return n


SOURCES = [(d['ajouts'], d) for d in DOCS]
v.json = JsonElargi()


v.ICI = ICI
v.DATE = g.DATE = DATE
v.DOCS = [dict(d, fichier=d['texte'], acteurs=d.get('acteurs', '')) for d in DOCS]
g.FAM = FAM
g.OBJET = "Passe du 25/12/2026, suite : résultats favorables mesurés et fiches exploratoires."

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    norm = lambda t: ' '.join(t.split())
    for d in v.DOCS:
        d['passages'] = [norm(p) for p in d['passages']]
        d['quanti'] = [dict(q, passage=norm(q['passage'])) for q in d['quanti']]
    with tempfile.TemporaryDirectory() as tmp:
        for d in v.DOCS:
            t = open(os.path.join(a.dossier, d['fichier']), encoding='utf-8').read()
            open(os.path.join(tmp, d['fichier']), 'w', encoding='utf-8').write(norm(t))
        v.verser(tmp, R, a.ecrire)
    if a.ecrire:
        A = ajouts()
        top = {k: x for k, x in A.items() if k not in IDS}
        print('scénarios', referentiel(top))
        print('pages', pages(top))
        print('pages de sujets', exploratoires({k: x for k, x in A.items() if k in IDS}))
