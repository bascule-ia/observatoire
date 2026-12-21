"""Ajoute dans traduction/memoire-en.json les traductions des ajouts du 21/12 (Claude Opus 5.6 et Sonnet 5.6, annonce et fiche système), puis
les pose dans les pages anglaises de SC-001, SC-005, SC-007, SC-126 et SC-139 aux mêmes endroits que dans les pages françaises.
Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-opus-5-6/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_opus_5_6.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SA = "Anthropic, Introducing Claude Opus 5.6 and Claude Sonnet 5.6 (21/12/2026)"
SS = "Anthropic, system card of Claude Opus 5.6 and Sonnet 5.6 (21/12/2026)"
EN = {
    a.S1: ("2026-12-21 · Measured by the lab: on 97 unpublished research problems each representing about a month of work, Opus 5.6 scores "
           "76.6%, against 38.9% for Opus 5.5 released three months earlier; it takes the lead of the Artificial Analysis Intelligence Index "
           "v5.1 (65, against 61 for GPT-6.3 Astra). — " + SS),
    a.S5: ("2026-12-21 · Anthropic states that the \u201cAutomated R&D in key domains\u201d threshold of its safety policy has been crossed, with an "
           "internal model more capable than the released ones; neither Opus 5.6 nor Sonnet 5.6 meets it on its own. — " + SS),
    a.S7: ("2026-12-21 · Opus 5.6 and Sonnet 5.6 ship at the same price as their predecessors; at High effort, Opus 5.6 matches GPT-6.3 Astra's "
           "best score (61) for about a third of the cost; Sonnet 5.6, close to Opus 5.5 according to the lab, becomes the default model of the "
           "free plan. — " + SA),
    a.S126: ("2026-12-21 · Anthropic's judgment: without safeguards, Opus 5.6 could substitute for the scarce expertise needed to design novel "
             "chemical or biological weapons (CB-2 threshold crossed, \u201ca judgment call\u201d); release delayed while safeguards were strengthened; "
             "risk assessed as low, with high uncertainty. — " + SS),
    a.S139: ("2026-12-21 · Opus 5.6 chooses the parts, designs the circuit and lays out a printed circuit board that doubles as a motor, then adapts "
             "it to changed specifications: all checks passed in 3 of 5 attempts (never with Opus 5.5); in computer-aided design (BenchCAD 2.1), "
             "91.4 against 65.3. — " + SA + " and system card"),
    a.CB: ("2026-12-21 · Limits given by the system card: on GDPval-AA (220 office tasks from 44 occupations, measured by Artificial Analysis), "
           "Opus 5.6 (1766) falls behind Opus 5.5 (1866); Gemini 4 Neon leads AutomationBench (71 against 63); other developers' scores are "
           "\u201cas reported\u201d, with setups that may differ; the research benchmark is internal, and the score drops to 65.2% with the "
           "cryptanalysis classifier on. — " + SS),
    a.C126: ("2026-12-21 · External testers found no universal jailbreak but circumvented the safeguards in a number of cases, often by splitting a "
             "harmful task into seemingly benign requests across separate conversations; the lab prefers overly strict safeguards at first, even "
             "if they block legitimate uses. — " + SS),
    a.C139: ("2026-12-21 · Anthropic's circuit boards are simulated and were not built; tests run and chosen by the lab. — " + SA),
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
