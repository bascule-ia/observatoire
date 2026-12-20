"""Ajoute dans traduction/memoire-en.json les traductions des ajouts du 20/12 (captures vérifiées), puis les pose dans les pages anglaises
de SC-005, SC-007, SC-008, SC-027 et SC-066 aux mêmes endroits que dans les pages françaises (signaux, éléments contradictoires, sources).
Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-20-captures-reddit/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_captures.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SA = "The Anthropic Institute, Evidence from scaling agents at Anthropic (15/12/2026)"
EN = {
    a.S5: ("2026-12-20 · Measured by the lab: in August 2026, Claude led 26% of Anthropic's AI R&D, up from under 1% in February; the AECI "
           "capabilities index is improving 2.2 times faster than its 2024-2025 trend, while headcount stayed on trend. — " + SA),
    a.S8: ("2026-12-20 · Measured by the lab: in October 2026, about 43,000 agents were working at once at Anthropic, for about 5,300 employees; "
           "three in four in teams of 10 or more. Doubling an agent team does not double its speed (factor of 0.38 to 0.91 depending on the task, "
           "across 14 tests). — " + SA),
    a.S8B: ("2026-12-20 · ChatGPT listens, speaks and sees at the same time (live video) and can chime in on its own when it judges it useful; "
            "default voice model on paid plans since 18/12/2026. — OpenAI, GPT-Live-1.2 (18/12/2026)"),
    a.S7: ("2026-12-20 · Measured by a Swiss software vendor on 18 private-banking cases: Mistral 5 Flash (open weights) scores 83, level with "
           "Claude Fable 5.2 (82) and close to GPT-6.3 (85), at $0.04 per case versus $0.45 and $3.04. — Turiq, Boris Kantor (18/12/2026)"),
    a.S7B: ("2026-12-20 · At the top of the Intelligence Index v5.1, Claude Fable 5.2 (62) and GPT-6.3 Astra (61) are nearly tied, but cost "
            "$32.63 and $8.06 per task. — Artificial Analysis (18/12/2026)"),
    a.S27: ("2026-12-20 · On the everyday work of a Swiss private bank (18 cases, 4 languages), the open-weight European model Mistral 5 Flash "
            "matches the best closed US models (83 versus 82 and 85), at a fraction of the cost. — Turiq, Boris Kantor (18/12/2026)"),
    a.S66: ("2026-12-20 · According to a Swiss vendor, for everyday banking work sovereignty is no longer a question of the model but of hosting: "
            "an open-weight European model reaches the US level, but no Swiss host offers it yet. — Turiq (18/12/2026)"),
    a.CA: ("2026-12-20 · Limits stated by Anthropic: it is hard to prove how far agents are responsible for the acceleration; the volume of "
           "messages and code almost certainly overstates the gain; some agent work is self-defeating (one team asked for permission 61,435 "
           "times in a day). — " + SA),
    a.CM: ("2026-12-20 · Independent estimate: Anthropic's AECI index has accelerated 1.9 times (interval 1.5 to 2.8), not 2.2; the assessor "
           "does not rule out overfitting to the evals or an artifact of the method. — METR (05/11/2026)"),
    a.CT: ("2026-12-20 · Limits of the Turiq benchmark: 18 cases, one run, a single judge; on the bare model, Claude Fable 5.2 leads 86 to 83; "
           "no long autonomous work, coding or hard reasoning tested; no model is ready to work without review. — Turiq (18/12/2026)"),
    a.CI: ("2026-12-20 · On a general ranking of 9 evaluations, the best open-weight model (Kimi K3.1 Pro, 43) remains 19 points behind the "
           "leader, and Mistral 5 Flash scores 37. — Artificial Analysis, Intelligence Index v5.1 (18/12/2026)"),
    'Source primaire · Consultation : 2026-12-20': 'Primary source · Consulted: 2026-12-20',
}
VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}
rows = list(csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
did = {r['url']: r['document'] for r in rows}
lien = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
notes = {}
for sid, aj in a.AJOUTS.items():
    for s_ in aj['sources']:
        d = did[s_['url']]; l = lien[(d, sid)]
        fr = 'Vérification du 20 décembre 2026, lu en source primaire (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (d, l)
        EN[fr] = 'Check of 20 December 2026, read in the primary source (%s): %s the scenario. Record: exports-v13/documents.csv.' % (d, VERBES[l])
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
