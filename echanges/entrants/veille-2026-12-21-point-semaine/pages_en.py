"""Traductions des ajouts du 21/12 (point de la semaine) dans traduction/memoire-en.json, puis pose dans les pages anglaises des scénarios
concernés aux mêmes endroits que dans les pages françaises (signaux, éléments contradictoires, sources). Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-point-semaine/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_point_semaine.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
KOF = "Dorn, Etingin-Frati, Klaeui, Mueller, Siegenthaler, University of Zurich and KOF-ETH Zurich, working paper (11/12/2026)"
OCDE = "OECD, 2026 AI surveys of employers and workers (1/12/2026), read via 75secondes (2/12/2026)"
EN = {
    a.S_KOF: ("2026-12-21 · In Switzerland, from the full unemployment insurance records: since ChatGPT, unemployment in the occupations most "
              "exposed to generative AI rose about 44% more than in the least exposed; assuming no effect in industries that do not adopt AI, it "
              "added 0.8 points to the unemployment rate, more than half of the rise in private-sector unemployment, with little sign of "
              "levelling off. — " + KOF),
    a.S_KOF2: ("2026-12-21 · In Switzerland, the effect of generative AI on unemployment reaches almost all age groups, above all university "
               "graduates (+129% registered unemployed between 2022 and 2026); two thirds of the rise come from more inflows into unemployment, "
               "one third from fewer returns to work. — " + KOF),
    a.C_KOF: ("2026-12-21 · Limits stated by the authors: preliminary working paper; the level estimate assumes no effect in industries that do "
              "not adopt AI; Switzerland, where workplace AI use is among the highest in Europe and employment protection is weak, cannot be "
              "transposed as is. — " + KOF),
    a.S_OCDE: ("2026-12-21 · OECD 2026 surveys (over 8,000 employers, 22,000 workers): among firms that use AI, 39% increased headcount over "
               "the year and 11% reduced it, as many as non-users (12%); barely 1% attribute their cuts mainly to AI; large firms (250 staff or "
               "more) cite AI as a major factor in 19% of cases, against 6% below 50 staff. — " + OCDE),
    a.S_OCDE2: ("2026-12-21 · According to the OECD, when AI reduces headcount, 47% of the employers concerned say early-career staff are hit "
                "harder than seniors, and hiring freezes (38%) outweigh outright layoffs (28%); this still concerns only 1.7% of AI-using "
                "firms. — " + OCDE),
    a.S_SB: ("2026-12-21 · From 1 January 2027, California requires employers (establishments of 75 staff or more, 50 layoffs or more within 30 "
             "days) to declare when a mass layoff is caused \"in whole or in substantial part\" by AI or automation (positions, automated job "
             "functions, type of system), with a public quarterly summary. The law does not say when AI becomes a \"substantial\" cause. — "
             "California, SB 951 (signed 30/09/2026), read via Fisher Phillips' analysis (1/10/2026)"),
    a.S_CEGID: ("2026-12-21 · In France, 67% of office workers who use AI say they rely on tools their employer does not provide, often "
                "without telling it (77% in small firms, 81% in mid-sized ones); only 39% have AI tools provided. Vendor survey, 500 employees "
                "in France. — OpinionWay for Cegid (3/09/2026)"),
    a.S_IGF: ("2026-12-21 · In French public administrations, spontaneous and unregulated AI use could concern up to 40% of public servants, "
              "according to a joint report by the general inspectorates; the figure comes from an SNDGCT study of local authorities "
              "(September 2025). — IGF, IGAS, IGA, The deployment of AI in public administrations (April 2026)"),
    a.S_KPMG: ("2026-12-21 · Across 47 countries, almost one in two employees who use AI admit to use that breaches their organisation's "
               "rules, about half (48-49%) have uploaded sensitive company information into public tools, and over half hide when they use "
               "it. Measured late 2024 - early 2025. — University of Melbourne and KPMG, Trust, attitudes and use of AI (2025)"),
    a.S_KPMG2: ("2026-12-21 · Baseline measure in 47 countries (48,340 respondents): only 46% are willing to trust AI systems, 39% in "
                "advanced economies versus 57% in emerging ones; in Brazil, the share of worried people rose from half in 2022 to 75% in "
                "2024. Measured late 2024 - early 2025, before the models of autumn 2026. — University of Melbourne and KPMG (2025)"),
    a.S_CEGID2: ("2026-12-21 · In France, positive perceptions of AI fell 5 points in a year (62% in 2026), the steepest drop of the four "
                 "countries studied. Vendor survey. — OpinionWay for Cegid (3/09/2026)"),
    'Source primaire · Consultation : 2026-12-21': 'Primary source · Consulted: 2026-12-21',
    'Source secondaire · Consultation : 2026-12-21': 'Secondary source · Consulted: 2026-12-21',
}
VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}
rows = list(csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
did = {r['url']: r['document'] for r in rows}
lien = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
notes, consult = {}, {}
for sid, aj in a.AJOUTS.items():
    for s_ in aj['sources']:
        d = did[s_['url']]; l = lien[(d, sid)]
        fr_l, en_l = a.NOTE_SEC.get(s_['url'], (', lu en source primaire (', ', read in the primary source ('))
        fr = 'Vérification du 21 décembre 2026' + fr_l + d + ') : %s le scénario. Fiche : exports-v13/documents.csv.' % l
        EN[fr] = 'Check of 21 December 2026, ' + en_l.lstrip(', ') + d + '): %s the scenario. Record: exports-v13/documents.csv.' % VERBES[l]
        notes[(sid, s_['url'])] = fr
        consult[s_['url']] = ('Source secondaire' if s_['url'] in a.NOTE_SEC else 'Source primaire') + ' · Consultation : 2026-12-21'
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
        if con:
            if '<h3>Contradictory evidence</h3>' in h:
                h = avant_fin(h, '<h3>Contradictory evidence</h3>', con)
            else:
                i = h.find('<h3>Signals to watch</h3>'); fin = h.find('</section>', i)
                h = h[:fin] + '<h3>Contradictory evidence</h3>' + con + h[fin:]
    else:
        h = avant_fin(h, '<h2>Tracking, signals and contradictions</h2>', sig + con)
    bloc = ''
    for s_ in aj['sources']:
        if 'href="%s"' % s_['url'] in h:
            continue
        bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                 % (s_['url'], html.escape(s_['author']), html.escape(s_['title']), s_['date'], E(consult[s_['url']]), E(notes[(sid, s_['url'])])))
    i = h.find('<h2>Sources and attribution</h2>'); fin = h.find('</section>', i)
    h = h[:fin] + bloc + h[fin:]
    open(f, 'w', encoding='utf-8').write(h); print('page EN :', sid)
