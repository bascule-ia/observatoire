"""Ajoute dans traduction/memoire-en.json les traductions des ajouts du 22/12 (indice d'automatisation de la R&D d'Anthropic), puis les pose
dans les pages anglaises de SC-005, SC-008 et SC-126 aux mêmes endroits que dans les pages françaises.
Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-22-automatisation-rd/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_automatisation_rd.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SR = "Anthropic, How AI is changing AI research (21/12/2026)"
EN = {
    a.S5: ("2026-12-22 · Measured by the lab: by late November 2026, about half (51%) of Anthropic's AI R&D work is at automation level AL4 or "
           "above (AI leads the task end to end, humans direct, course-correct and approve), against 26% in August and under 1% in February. "
           "No area is fully automated (AL5). — " + SR),
    a.C5: ("2026-12-22 · Limits stated by Anthropic: uncalibrated, approximate figures, rated by Claude; from January to October, the median "
           "researcher's agent spend grew about 100 times, but completed work per person only about nine times; the core ideas behind the vast "
           "majority of advances still come from humans. — " + SR),
    a.S8: ("2026-12-22 · Anthropic researchers are becoming managers of agents: in October, 75% of analysis and building tasks (writing code, "
           "interpreting an experiment) were led by AI, against 14% of deciding tasks (choosing what to work on); almost all merged code is now "
           "written by internal agents. — " + SR),
    a.C8: ("2026-12-22 · Humans still decide whether most agent work goes into production, and work with fuzzy goals remains little automated "
           "(14% at AL4 or above, against 78% for the most clearly defined work). — " + SR),
    a.S126: ("2026-12-22 · Anthropic says it is slowing itself down: next major pretraining run delayed to strengthen model-weight security and "
             "alignment, staff time on risk mitigation nearly tripled from January to October (against +37% for model development), and support "
             "for regulation including a speed limit on recursive self-improvement. — " + SR),
    a.C126: ("2026-12-22 · Voluntary measures by a single lab, described by itself; it considers them insufficient without regulation, and no "
             "single metric shows how close AI is to building its own successor. — " + SR),
    'Source primaire · Consultation : 2026-12-22': 'Primary source · Consulted: 2026-12-22',
}
VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}
rows = list(csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
did = {r['url']: r['document'] for r in rows}
lien = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
notes = {}
for sid, aj in a.AJOUTS.items():
    for s_ in aj['sources']:
        d = did[s_['url']]; l = lien[(d, sid)]
        fr = 'Vérification du 22 décembre 2026, lu en source primaire (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (d, l)
        EN[fr] = 'Check of 22 December 2026, read in the primary source (%s): %s the scenario. Record: exports-v13/documents.csv.' % (d, VERBES[l])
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
