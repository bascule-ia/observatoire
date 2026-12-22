"""Ajoute dans traduction/memoire-en.json les traductions de la suite du 21/12 (santé, cybersécurité, matériaux, robotique simulée d'Opus 5.6),
puis les pose dans les pages anglaises de SC-035, SC-050, SC-083 et SC-126 aux mêmes endroits que dans les pages françaises.
Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-opus-5-6-suite/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/completer_opus_5_6.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SS = "Anthropic, system card of Claude Opus 5.6 and Sonnet 5.6 (21/12/2026)"
EN = {
    a.S35: ("2026-12-21 · Measured by Artificial Analysis: on 525 clinical conversations written by physicians (consults, documentation, research), "
            "Opus 5.6 scores 76.7% (73.9% adjusted for response length) and ranks first of the nine models compared. — " + SS),
    a.C35: ("2026-12-21 · On 100 physician tasks carried out in an electronic health record (PhysicianBench), Opus 5.6 passes 57.8% of attempts, "
            "11 points below Opus 5.5: it more often recommends or defers a test or prescription instead of placing it. — " + SS),
    a.S126: ("2026-12-21 · Cybersecurity: Opus 5.6 is the strongest model Anthropic has released; with cyber and biology safeguards off, it "
             "rediscovers 91.2% of 2,198 real vulnerabilities published in November 2026 (Opus 5.5: 81.2%). According to the lab, it meaningfully "
             "helps with known attack techniques, with no sign of novel offensive capability. — " + SS),
    a.C126: ("2026-12-21 · Limits of the cybersecurity score: measured with safeguards off, on an internal benchmark; the lab cannot rule out that "
             "some of the code or advisories were part of training. — " + SS),
    a.S83: ("2026-12-21 · Computational materials science: on an internal Anthropic benchmark, Opus 5.6 scores 56.6, against 46.3 for Opus 5.5 "
            "released three months earlier and 54.1 for Fable 5.2. — " + SS),
    a.C83: "2026-12-21 · Internal, unpublished benchmark, without tools; no real materials discovery is claimed. — " + SS,
    a.S50: ("2026-12-21 · Simulated robotic manipulation (RoboDojo, two arms, 41 tasks such as stacking bowls or plugging in a charger): Opus 5.6 "
            "succeeds 82.2% of the time, against 39.4% for Opus 5.5, and succeeds more than half the time on tasks no earlier model completed. — " + SS),
    a.C50: ("2026-12-21 · Simulation only, with the lab's own harness: scores not comparable with other published results, and nothing is measured "
            "on a real robot. — " + SS),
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
