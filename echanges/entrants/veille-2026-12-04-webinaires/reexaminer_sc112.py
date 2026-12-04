"""Réexamen de « Disparition du premier emploi » (SC-112) à la lumière des données arrivées depuis le 24 novembre 2026.

Règle de Clément du 4 décembre 2026 : chaque nouvelle donnée qui touche Bascule IA est examinée et peut mettre à jour
l'évaluation. Le verdict du 24 novembre est conservé dans l'historique de suivi ; la relecture du 25 novembre est gardée
dans evaluate.py (PREVIOUS_REVIEWS). Aucune probabilité n'est créée. Le rang de lecture est ensuite recalculé par
tools/bascule_ia_scenarios.py rank (concordance plus faible : 84 → 101).
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-webinaires/reexaminer_sc112.py
Idempotent : ne fait rien si l'entrée du 4 décembre existe déjà.
"""
import html
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
DATE = '2026-12-04'
PAR = 'Claude (Anthropic), réexamen du 04/12/2026 par PR'

SUIVI = {
    'date': DATE, 'verdict': 'en_retard',
    'observation': ("Reculs mesurés des embauches et de l'emploi des débutants dans les métiers les plus exposés "
                    "(France : CDI des 21-29 ans −28,3 % depuis novembre 2022 contre −7,5 % dans les moins exposés ; "
                    "États-Unis : −4,2 % sur un an pour les 22-25 ans exposés), sans commune mesure avec la moitié des emplois "
                    "de bureau d'entrée en 1 à 5 ans. D'autres mesures ne trouvent pas d'effet propre aux débutants "
                    "(offres d'emploi de 110 économies, FMI ; Norvège ; chômage des jeunes diplômés américains) "
                    "et un travail cité situe le début du recul avant ChatGPT. Horizon 2030 non atteint."),
    'cap_indicator': 'i18',
    'source': 'https://digitaleconomy.stanford.edu/app/uploads/2026/11/AIEI_MU_Nov26.pdf',
    'sources_veille': ['DOC-VEI-0067', 'DOC-VEI-0071', 'DOC-VEI-0081', 'DOC-VEI-0187', 'DOC-VEI-0190',
                       'DOC-VEI-0019', 'DOC-VEI-0021'],
    'jugement': "Claude (Anthropic) ; verdict précédent conservé ci-dessus (2026-11-24 : compatible)",
}
CONTRE = ("2026-12-04 · Début du recul des embauches juniors situé début 2022, avant ChatGPT, et lié au télétravail "
          "(travail de Lambert et Schindler cité par D. Deming ; non relu à sa source). — Webinaire Budget Lab (Yale) et FMI "
          "sur l'IA et l'emploi, 2 décembre 2026 (DOC-VEI-0190)")

ANCIENNE_OBJ = "L&#x27;annonce de dirigeant et les associations d&#x27;embauche ne prouvent pas une disparition générale."


def main():
    data = json.load(open(P, encoding='utf-8'))
    e = next(x for x in data['entries'] if x['id'] == 'SC-112')
    if any(t.get('date') == DATE for t in e['tracking']):
        print('déjà fait'); return
    rang, proba = e.get('rank'), e.get('probability')
    e['tracking'].append(SUIVI)
    e['counterevidence'].append(CONTRE)
    e['changes'].append({'date': DATE, 'by': PAR,
                         'what': 'tracking (nouveau verdict « en retard » ; « compatible » du 24/11 conservé), counterevidence'})
    resume = ("Réexamen de SC-112 (Disparition du premier emploi) avec les données des 1er et 4 décembre : verdict de suivi "
              "« en retard » ajouté, « compatible » du 24 novembre conservé ; relecture du dossier mise à jour. Rang et probabilité inchangés.")
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary': resume})
    assert (e.get('rank'), e.get('probability')) == (rang, proba)
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))

    from importlib import util
    spec = util.spec_from_file_location('ev', CAP + 'docs/pro/bascule-ia/evaluation/evaluate.py')
    ev = util.module_from_spec(spec); spec.loader.exec_module(ev)
    a = next(x for x in ev.load_review()['entries'] if x['id'] == 'SC-112')

    for rel, en in (('bascule-ia/dist/scenarios/sc-112.html', False), ('bascule-ia/dist/en/scenarios/sc-112.html', True)):
        f = CAP + rel
        h = open(f, encoding='utf-8').read()
        ancien_eval = 'Évaluation du dossier · 25 novembre 2026'
        h = h.replace(ancien_eval, 'Évaluation du dossier · 4 décembre 2026', 1)
        h = h.replace('Dossier assessment · 25 November 2026', 'Dossier assessment · 4 December 2026', 1)
        hist = ('<p class="fnote">' + ('Previous wording (25 November 2026, GPT via Codex): ' if en else
                'Formulation précédente (25 novembre 2026, GPT via Codex) : ') + ANCIENNE_OBJ + '</p>')
        assert h.count(ANCIENNE_OBJ) == 1, f
        h = h.replace('<p>' + ANCIENNE_OBJ + '</p>', '<p>' + html.escape(a['objection_or_limit'], quote=True) + '</p>' + hist, 1)
        bloc = ('<div class="tracking"><p class="fnote">' + DATE + ' · en_retard</p><p>' + html.escape(SUIVI['observation'], quote=True)
                + '</p><p class="fnote">' + ('Judgement: ' if en else 'Jugement : ') + html.escape(SUIVI['jugement'], quote=True)
                + ' · ' + ', '.join(SUIVI['sources_veille']) + '</p><a href="' + SUIVI['source']
                + '" target="_blank" rel="noopener">' + ('Monitoring source' if en else 'Source du suivi') + '</a></div>')
        titre = '<h3>Signals to watch</h3>' if en else '<h3>Signaux à surveiller</h3>'
        assert h.count(titre) == 1, f
        h = h.replace(titre, bloc + titre, 1)
        tc = '<h3>Counterevidence</h3>' if en else '<h3>Éléments contradictoires</h3>'
        i = h.index(tc) + len(tc)
        fin = min(x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0)
        h = h[:fin] + '<p>' + html.escape(CONTRE, quote=True) + '</p>' + h[fin:]
        open(f, 'w', encoding='utf-8').write(h)
    for rel in ('bascule-ia/dist/selection.html', 'bascule-ia/dist/en/selection.html'):
        f = CAP + rel
        h = open(f, encoding='utf-8').read()
        assert h.count(ANCIENNE_OBJ) == 1, f
        open(f, 'w', encoding='utf-8').write(h.replace(ANCIENNE_OBJ, html.escape(a['objection_or_limit'], quote=True), 1))
    print('SC-112 réexaminé')


if __name__ == '__main__':
    main()
