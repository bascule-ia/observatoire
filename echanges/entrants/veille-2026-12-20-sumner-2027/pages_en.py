"""Ajoute dans traduction/memoire-en.json les traductions des ajouts du 20/12 (prédictions de Jarred Sumner), puis les pose dans les pages anglaises
de SC-146 et SC-022 aux mêmes endroits que dans les pages françaises (signaux, éléments contradictoires, sources).
Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-20-sumner-2027/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_sumner.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SX = "Jarred Sumner (Anthropic, creator of Bun), X post of 19/12/2026"
EN = {
    a.S146: ("2026-12-20 · An opinion, not a measurement: for 2027, Bun's creator, an Anthropic employee, predicts that formal proofs start "
             "to replace unit tests, that teams of 1 to 2 people ship what used to take 1,000 engineers, and that much of the software in use "
             "gets rewritten, multiple times. — " + SX),
    a.S146B: ("2026-12-20 · Published fact: porting Bun to Rust (535,496 lines) took 11 days of agents and about $165,000 of compute, versus "
              "about three engineers for a year by hand. — Sulat (20/12/2026), from Jarred Sumner's write-up"),
    a.S22: "2026-12-20 · Opinion: in 2027, teams of 1 to 2 people would ship software that used to take 1,000 engineers. — " + SX,
    a.C: ("2026-12-20 · Press check: no published project has swapped its unit tests for proofs; no new product at that scale built by 1 to 2 "
          "people without an existing test suite; the Bun port equals about three engineer-years, and compilation is 3.4 times faster, not 10. "
          "— Sulat (20/12/2026)"),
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
