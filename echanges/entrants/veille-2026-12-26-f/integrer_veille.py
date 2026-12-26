"""25/12/2026 (f) : Afrique (6 sources) et scénarios sans signal (3 sources ; les Açores restent sans rattachement).
Répare aussi deux lignes de documents_scenarios.csv cassées par le lot (e).
Passages comparés aux textes à espaces normalisées. Aucune probabilité, aucun scénario nouveau. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-f/integrer_veille.py --dossier <textes> [--ecrire]
  <textes> : les afrique-*.txt et sans-signal-*.txt de la passe.
"""
import argparse, csv, html, importlib.util, json, os, re, tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-25'
FAM = 'MONDE-2026-12-25-G'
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
            e['changes'].append({'date': DATE, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (passe mondiale du 25/12, suite)'})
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


def reparer_csv():
    """Lot (e) : deux explications contenant « ; » écrites sans guillemets dans documents_scenarios.csv. Les remet en une cellule."""
    P = R + 'dist/exports-v13/documents_scenarios.csv'
    src, champs, rows = g.lire(P)
    casses = [r for r in rows if None in r]
    for r in casses:
        r[champs[-1]] = ';'.join([r[champs[-1]]] + r.pop(None))
    if casses:
        with open(P, 'w', encoding='utf-8', newline='') as f:
            d = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n')
            d.writeheader(); d.writerows(rows)
    print('lignes CSV réparées', len(casses))


v.ICI = ICI
v.DATE = g.DATE = DATE
v.DOCS = [dict(d, fichier=d['texte'], acteurs=d.get('acteurs', '')) for d in DOCS]
g.FAM = FAM
g.OBJET = "Passe du 25/12/2026, suite : Afrique et scénarios sans signal."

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
        if a.ecrire:
            reparer_csv()
        v.verser(tmp, R, a.ecrire)
    if a.ecrire:
        A = ajouts()
        print('scénarios', referentiel(A))
        print('pages', pages(A))
