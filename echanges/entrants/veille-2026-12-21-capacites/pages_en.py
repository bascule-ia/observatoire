"""Ajoute dans traduction/memoire-en.json les traductions des ajouts du 21/12 (veille capacités IA), puis les pose dans la page anglaise
de SC-005 aux mêmes endroits que dans la page française (signaux, éléments contradictoires, sources). Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-capacites/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_veille.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SO = "OpenAI, Staying in the loop (18/12/2026)"
SE = "Epoch AI, Álvarez and Barry, Faulty benchmarking could understate frontier AI progress (14/12/2026)"
EN = {
    a.S5: ("2026-12-21 · Measured by the lab: at OpenAI, research design decisions made by Codex grew 16-fold from April to November 2026 "
           "(traffic grew 8-fold); 20% of researchers' conversations contain at least one, but almost none yet set the direction of research. "
           "Codex discloses just under half of its decisions; on the most important ones, researchers identify what the agent did 51% of the "
           "time (33% by chance). — " + SO),
    a.C5O: ("2026-12-21 · Limits stated by OpenAI: internal data; survey asked after the fact; most agent decisions barely change the "
            "results, and important results are reviewed separately. — " + SO),
    a.C5E: ("2026-12-21 · Measurement limit: a capabilities index built without screening benchmark quality puts the best model at 168 "
            "instead of 172, about three months of progress, enough according to the authors to change the assessment of whether AI R&D is "
            "accelerating; three quarters of the gap comes from score ceilings. — " + SE),
    'Source primaire · Consultation : 2026-12-21': 'Primary source · Consulted: 2026-12-21',
}
VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}
rows = list(csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
did = {r['url']: r['document'] for r in rows}
lien = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
notes = {}
for sid, aj in a.AJOUTS.items():
    for s_ in aj['sources']:
        d = did[s_['url']]; l = lien[(d, sid)]
        fr = 'Vérification du 21 décembre 2026, lu en source primaire (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (d, l)
        EN[fr] = 'Check of 21 December 2026, read in the primary source (%s): %s the scenario. Record: exports-v13/documents.csv.' % (d, VERBES[l])
        notes[(sid, s_['url'])] = fr
M = R + 'traduction/memoire-en.json'
mem = json.load(open(M, encoding='utf-8'))
mem['fr_en'].update(EN)
open(M, 'w', encoding='utf-8').write(json.dumps(mem, ensure_ascii=False, indent=1))
E = lambda s: html.escape(EN[s], quote=True)


def avant_fin(h, debut, bloc):
    i = h.find(debut); assert i >= 0, debut
    fin = min(x for x in (h.find('<h3>', i + len(debut)), h.find('</section>', i)) if x >= 0)
    return h[:fin] + bloc + h[fin:]


for sid, aj in a.AJOUTS.items():
    f = R + 'dist/en/scenarios/' + sid.lower() + '.html'
    h = open(f, encoding='utf-8').read()
    if E(aj['signals'][0]) in h:
        continue
    sig = ''.join('<p>' + E(v) + '</p>' for v in aj['signals'] if E(v) not in h)
    con = ''.join('<p>' + E(v) + '</p>' for v in aj['counterevidence'] if E(v) not in h)
    if '<h3>Signals to watch</h3>' in h:
        h = avant_fin(h, '<h3>Signals to watch</h3>', sig)
        h = avant_fin(h, '<h3>Contradictory evidence</h3>', con)
    else:
        h = avant_fin(h, '<h2>Tracking, signals and contradictions</h2>', sig + con)
    bloc = ''
    for s_ in aj['sources']:
        if 'href="%s"' % s_['url'] in h:
            continue
        bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                 % (s_['url'], html.escape(s_['author']), html.escape(s_['title']), s_['date'], E('Source primaire · Consultation : ' + a.DATE), E(notes[(sid, s_['url'])])))
    i = h.find('<h2>Sources and attribution</h2>'); fin = h.find('</section>', i)
    h = h[:fin] + bloc + h[fin:]
    open(f, 'w', encoding='utf-8').write(h); print('page EN :', sid)
