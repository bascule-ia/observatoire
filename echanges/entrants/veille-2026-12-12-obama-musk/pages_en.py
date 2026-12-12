"""Pose dans les pages anglaises de SC-098 et SC-097 les mêmes ajouts que dans les pages françaises (traductions de
traduction/memoire-en.json), aux mêmes endroits. Idempotent. Remplace ici langues_en.py, qui, lancé hors de la chaîne
d'export de CAP, réécrit les liens de toutes les pages.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-12-gout-recherche/pages_en.py"""
import html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', ICI + '/integrer_obama_musk.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
DOC = 'DOC-VEI-0413'
R = os.path.abspath(ICI + '/../../..') + '/'
m = json.load(open(R + 'traduction/memoire-en.json', encoding='utf-8'))['fr_en']
E = lambda s: html.escape(m[s], quote=True)


def avant_fin(h, debut, bloc):
    i = h.find(debut); assert i >= 0, debut
    fins = [x for x in (h.find('<h3>', i + len(debut)), h.find('</section>', i)) if x >= 0]
    fin = min(fins)
    return h[:fin] + bloc + h[fin:]


for sid, aj in g.AJOUTS.items():
    f = R + 'dist/en/scenarios/' + sid.lower() + '.html'
    h = open(f, encoding='utf-8').read(); h0 = h
    if E(aj['signals'][0]) in h:
        continue
    sig = ''.join('<p>' + E(v) + '</p>' for v in aj['signals'])
    con = ''.join('<p>' + E(v) + '</p>' for v in aj['counterevidence'])
    if '<h3>Signals to watch</h3>' in h:
        h = avant_fin(h, '<h3>Signals to watch</h3>', sig)
        if '<h3>Contradictory evidence</h3>' in h:
            h = avant_fin(h, '<h3>Contradictory evidence</h3>', con)
        else:
            h = avant_fin(h, '<h3>Signals to watch</h3>', '<h3>Contradictory evidence</h3>' + con)
    else:
        h = avant_fin(h, '<h2>Tracking, signals and contradictions</h2>', sig + con)
    s_ = aj['sources'][0]
    note = g.DATE_LONG[1]
    src = ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
           % (s_['url'], html.escape(s_['author']), html.escape(s_['title']), s_['date'], E('Presse · Consultation : ' + g.DATE),
              E("Vérification du %s, lu dans la presse, extraits d'entretien (%s) : documente le scénario. Fiche : exports-v13/documents.csv." % (g.DATE_LONG[0], DOC))))
    i = h.find('<h2>Sources and attribution</h2>'); fin = h.find('</section>', i)
    h = h[:fin] + src + h[fin:]
    open(f, 'w', encoding='utf-8').write(h); print('page EN :', sid)
