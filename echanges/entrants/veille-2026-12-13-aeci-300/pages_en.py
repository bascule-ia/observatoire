"""Ajoute dans traduction/memoire-en.json les traductions des ajouts du 13/12 (AECI 300), puis les pose dans les pages anglaises
de SC-001 et SC-005 aux mêmes endroits que dans les pages françaises (signaux, éléments contradictoires, sources). Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-13-aeci-300/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_aeci_300.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SRC = "Jones, Hermle, Jones, Korinek, Tonetti, McCrory, Anthropic Institute, Working Paper 2026-04 (10/12/2026)"
EN = {
    a.S1A: ("2026-12-13 · A projection, not a measurement: in an economic model published by Anthropic economists, the AECI capabilities index "
            "(Anthropic's version of Epoch AI's index: about 186 today, +32 points a year since October 2025 versus +15 before) exceeds 300 by the "
            "end of 2028 in 69% of the 216 cases studied (44% if compute's weight stays stable, 94% if it rises). These shares reflect the parameter "
            "grid and are not probabilities; the authors' view: a better than even chance that, absent pacing, AI is vastly more capable than the "
            "best humans at most cognitive tasks by the end of 2028. — " + SRC),
    a.S1D: ("2026-12-13 · OpenAI also sees a steep acceleration in 2026; its chief scientist judges that \"as soon as 2027\" an avalanche of "
            "fundamental pretraining advances is conceivable, and proposes common limits across labs. — Jakub Pachocki, OpenAI (22/11/2026)"),
    a.S5A: ("2026-12-13 · Projection by Anthropic economists (model of recursive self-improvement): absent pacing, the AECI goes from 186 to over "
            "300 by the end of 2028 in 69% of the 216 cases in their grid (not probabilities). At 300, the length of software tasks completed with "
            "50% success would rise from about a week of human work to more than 100,000 years, a number the authors themselves call almost "
            "meaningless. Waiting 1 to 3 months before using a new model for research delays that threshold by a median of 3 to 9 months. — " + SRC),
    a.CA: ("2026-12-13 · Limits of the AECI 300 projection: an index built by the lab itself on evals that are not randomly selected and are "
           "easier to improve in coding and math; depending on measurement uncertainty, the share of cases at 300 by the end of 2028 ranges from "
           "39% to 96%; freezing research inputs from January 2027 delays it by about a year at the median; \"intelligence is not GDP\": real-world "
           "experiments and approvals remain bottlenecks. — " + SRC),
    a.CB: ("2026-12-13 · A contrary reading of the same Anthropic data: progress 1.91 times faster after October 2025, but R&D spending up 6.19 "
           "times and technical staff up 3.10 times, so capability gains per dollar fell by about 69%; the authors conclude we are not in the "
           "middle of an intelligence explosion, without ruling out that one is approaching. — Luis Garicano and Alex Imas (13/11/2026)"),
    a.CC: ("2026-12-13 · According to a back-of-the-envelope calculation by nine economists, AI's feedback loops on its own research are not yet "
           "strong enough for a self-sustaining acceleration, but appear to be strengthening. — Cunningham et al., arXiv 2609.15802 (14/09/2026)"),
    a.CD: ("2026-12-13 · At OpenAI, the steep 2026 acceleration is attributed mostly to long-term research and compute investments, and only in a "
           "smaller part to automation. — Jakub Pachocki, OpenAI (22/11/2026)"),
    'Source primaire · Consultation : 2026-12-13': 'Primary source · Consulted: 2026-12-13',
}
VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}
rows = list(csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
did = {r['url']: r['document'] for r in rows}
lien = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
notes = {}
for sid, aj in a.AJOUTS.items():
    for s_ in aj['sources']:
        d = did[s_['url']]; l = lien[(d, sid)]
        fr = 'Vérification du 13 décembre 2026, lu en source primaire (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (d, l)
        EN[fr] = 'Check of 13 December 2026, read in the primary source (%s): %s the scenario. Record: exports-v13/documents.csv.' % (d, VERBES[l])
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
    sig = ''.join('<p>' + E(v) + '</p>' for v in aj['signals'])
    con = ''.join('<p>' + E(v) + '</p>' for v in aj['counterevidence'])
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
