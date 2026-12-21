"""Lot 4 du rattrapage du chemin complet (ordre choisi par Clément le 21/12/2026) : scénarios du référentiel, famille par famille
(fichiers famille_*.py). Copie de rattrapage-2026-12-21-hypotheses/estimer.py. Même méthode que estimer_sc005.py : champ
`observatory_estimate` (jugement de Claude, révisable), rang, verdicts et probabilité héritée inchangés (assertion) ; bloc FR et EN
dans chaque fiche ; liens cliquables dans les deux sens (rubrique « Les autres futurs sur ce sujet ») ; empreinte des évaluations recalculée.
Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/rattrapage-2026-12-21-referentiel/estimer.py [--ecrire]"""
import argparse, hashlib, html, json, os, re, sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
import glob, importlib  # noqa: E402
S = {}
for _f in sorted(glob.glob(os.path.join(ICI, 'famille_*.py'))):
    S.update(importlib.import_module(os.path.basename(_f)[:-3]).S)
R = os.path.abspath(os.path.join(ICI, '../../..')) + '/'
DATE = '2026-12-21'
PAR = "Claude (Anthropic), rattrapage du chemin complet choisi par Clément le 21/12/2026, par PR"
e = lambda s: html.escape(s, quote=True)
FR_M = {'03': 'mars', '06': 'mi', '12': 'Fin'}


ACT = json.load(open(R + 'dist/data/scenarios-actifs.json', encoding='utf-8'))['active']
DOSSIER = {a['id']: a['page'] for a in ACT if '#' in a['page']}
TR_EN = json.load(open(R + 'echanges/entrants/rattrapage-2026-12-21-dossiers-en/traductions-en.json', encoding='utf-8'))


def lib(d, en):
    y, m = d[:4], d[5:7]
    if m == '06':
        return ('Mid-' if en else 'Mi-') + y
    return ('End ' if en else 'Fin ') + y


def titres(en):
    out = {}
    for a in ACT:
        if a['id'] in DOSSIER:
            out[a['id']] = TR_EN.get(a['title'], a['title']) if en else a['title']
    for f in os.listdir(R + ('dist/en/scenarios' if en else 'dist/scenarios')):
        m = re.search(r'<h1>(.*?)</h1>', open(R + ('dist/en/scenarios/' if en else 'dist/scenarios/') + f, encoding='utf-8').read(), re.S)
        if m:
            out[f[:-5].upper()] = html.unescape(m.group(1)).strip()
    return out


def bloc(sid, v, en, T):
    k = (lambda c: v[c + '_en']) if en else (lambda c: v[c])
    pct = (lambda p: '%d%%' % round(p * 100)) if en else (lambda p: '%d %%' % round(p * 100))
    barres = ''.join('<div class="dx-bar"><span>%s</span><span class="dx-track"><span class="dx-fill" style="width:%d%%"></span></span><b>%s</b></div>'
                     % (lib(d, en), round(p * 100), pct(p)) for d, p in v['H'])
    pref = '/en' if en else ''
    def url(x):
        return pref + DOSSIER[x] if x in DOSSIER else '%s/scenarios/%s' % (pref, x.lower())
    liens = ' · '.join('<a href="%s">%s — %s</a>' % (url(x), x, e(T.get(x, x))) for x in v['L'])
    titre = "Observatory estimate (Claude's judgement, revisable)" if en else "Estimation de l'observatoire (jugement de Claude, révisable)"
    note = ("Estimated on %s at Clément's request (full pathway for every scenario). Any probability stated by the source author is kept separately; rank and assessment unchanged." if en
            else "Estimée le %s à la demande de Clément (chemin complet pour chaque scénario). La probabilité éventuellement donnée par l'auteur de la source reste à part ; rang et évaluation inchangés.") % DATE
    tag = 'BASCULE ESTIMATION ' + sid
    return ('<!-- %s START --><style>.dx-card{padding:1rem 1.1rem;border:1px solid #e2dccf;border-radius:12px;margin:1rem 0;background:#fff}'
            '.dx-bar{display:grid;grid-template-columns:7.5rem 1fr 3rem;gap:.6rem;align-items:center;margin:.45rem 0}'
            '.dx-track{display:block;background:#efeae0;border-radius:99px;height:.9rem;overflow:hidden}.dx-fill{display:block;height:100%%;background:#17959b}</style>'
            '<section id="estimation"><h2>%s</h2><div class="dx-card"><p>%s</p>%s<p>%s</p><p>%s</p><p>%s</p><p>%s</p><p>%s%s</p><p class="fnote">%s</p></div></section>'
            '<!-- %s END -->') % (tag, titre, e(k('event')), barres, e(k('why')), e(k('up')), e(k('down')), e(k('who')),
                                   'Related: ' if en else 'Liens : ', liens, e(note), tag)


def poser(f, sid, b, cible):
    h = open(f, encoding='utf-8', newline='').read()
    tag = 'BASCULE ESTIMATION ' + sid
    d, fin = h.find('<!-- %s START -->' % tag), h.find('<!-- %s END -->' % tag)
    if d >= 0:
        h = h[:d] + h[fin + len('<!-- %s END -->' % tag):]
    i = h.find(cible); assert i >= 0, (f, cible)
    h = h[:i] + b + h[i:]
    open(f, 'w', encoding='utf-8', newline='').write(h)


def chip(f, cible_sid, T, en):
    h = open(f, encoding='utf-8', newline='').read()
    pref = '/en' if en else ''
    href = '%s/scenarios/%s' % (pref, cible_sid.lower())
    h2 = 'The other futures on this subject</h2><div class="chips">' if en else 'Les autres futurs sur ce sujet</h2><div class="chips">'
    i = h.find(h2); assert i >= 0, f
    fin = h.find('</div>', i)
    if 'href="%s"' % href in h[i:fin]:
        return 0
    a = '<a href="%s">%s — %s</a>' % (href, cible_sid, e(T.get(cible_sid, cible_sid)))
    h = h[:i + len(h2)] + a + h[i + len(h2):]
    open(f, 'w', encoding='utf-8', newline='').write(h)
    return 1


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {x['id']: x for x in data['entries']}
    avant = {k: (x.get('rank'), json.dumps(x.get('probability')), json.dumps(x.get('tracking'))) for k, x in E.items()}
    for sid, v in S.items():
        assert sid in E and all(l in E or l in DOSSIER for l in v['L']), sid
        est = dict(type='jugement_claude_revisable', date=DATE, event_by_horizon={d: p for d, p in v['H']}, related=v['L'],
                   event=v['event'], event_en=v['event_en'], why=v['why'], why_en=v['why_en'], raise_if=v['up'], raise_if_en=v['up_en'],
                   lower_if=v['down'], lower_if_en=v['down_en'], actors=v['who'], actors_en=v['who_en'],
                   previous="Aucune estimation de l'observatoire avant le 21/12/2026.")
        x = E[sid]
        assert x.get('observatory_estimate', {}).get('date', DATE) == DATE, sid
        if x.get('observatory_estimate') != est:
            x['observatory_estimate'] = est
            x.setdefault('changes', []).append({'date': DATE, 'by': PAR, 'what': 'observatory_estimate (chemin complet : ' +
                                                ', '.join('%s %d %%' % (d[:4], round(p * 100)) for d, p in v['H']) + ')'})
    resume = ("Rattrapage du chemin complet, lot 4 (référentiel) : estimation de l'observatoire (événement vérifiable, probabilités par horizon, "
              "qui peut agir, liens) pour " + ', '.join(sorted(S)) + ". Rangs, verdicts et probabilités héritées inchangés.")
    data['changelog'] = [c for c in data['changelog'] if not (c.get('date') == DATE and 'lot 4 (référentiel)' in c.get('summary', ''))]
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary': resume})
    assert avant == {k: (x.get('rank'), json.dumps(x.get('probability')), json.dumps(x.get('tracking'))) for k, x in E.items()}
    for sid, v in S.items():
        print(sid, {d: p for d, p in v['H']})
    if not a.ecrire:
        return
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    ev_p = R + 'dist/data/evaluations.json'
    ev = open(ev_p, encoding='utf-8', newline='').read()
    sha = hashlib.sha256(txt.encode('utf-8')).hexdigest()
    ev2 = re.sub(r'("canonical_sha256": ")[0-9a-f]{64}(")', lambda m: m.group(1) + sha + m.group(2), ev, count=1)
    open(ev_p, 'w', encoding='utf-8', newline='').write(ev2)
    n = 0
    for en in (False, True):
        T = titres(en)
        base = R + ('dist/en/scenarios/' if en else 'dist/scenarios/')
        cible = '<section><h2>Historical audit of the file</h2>' if en else '<section><h2>Audit historique du dossier</h2>'
        for sid, v in S.items():
            poser(base + sid.lower() + '.html', sid, bloc(sid, v, en, T), cible)
            for l in [x for x in v['L'] if x not in DOSSIER]:
                n += chip(base + sid.lower() + '.html', l, T, en)
                n += chip(base + l.lower() + '.html', sid, T, en)
    print('pages :', 2 * len(S), 'blocs ; liens ajoutés :', n)


if __name__ == '__main__':
    main()
