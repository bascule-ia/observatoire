#!/usr/bin/env python3
"""Phrases périmées ou doublées sur des pages événement, sans jugement ni chiffre neuf (FR et EN).
Aucune probabilité. Idempotent."""
import html, json, os, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
D = 'Dernière valeur connue : 62,3 % des projets de recrutement d’aides à domicile et auxiliaires de vie jugés difficiles (enquête BMO 2026 de France Travail).'
H = 'Dernière valeur connue : 1 656 heures en 2025 (1 661 en 2024, 1 669 en 2023), Insee.'
P = [
 ('31,3 % ; la valeur affichée reste celle de 2025.', '31,3 %.'), ('31.3%; the value shown remains the 2025 one.', '31.3%.'),
 ('futur · 43 % fin 2024', 'futur · 57 % sans stratégie fin 2024'), ('future · 43% at the end of 2024', 'future · 57% without a strategy at the end of 2024'),
 ('Le débat budgétaire se poursuit jusqu’à la mi-décembre : un amendement peut encore être adopté au Sénat ou en commission mixte.', 'À la date de l’estimation, le débat budgétaire devait se poursuivre jusqu’à la mi-décembre, avec un amendement encore possible au Sénat ou en commission mixte.'),
 ('The budget debate continues until mid-December: an amendment may still be adopted in the Senate or in the joint committee.', 'At the date of the estimate, the budget debate was due to continue until mid-December, with an amendment still possible in the Senate or in the joint committee.'),
 ('L’accord-cadre en négociation dans la fonction publique prévoit que les gains soient « prioritairement » réinvestis.', 'Le projet d’accord-cadre dans la fonction publique, dont la négociation est close, prévoyait que les gains soient « prioritairement » réinvestis.'),
 ('The framework agreement under negotiation in the civil service provides that gains be reinvested “as a priority”.', 'The draft framework agreement in the civil service, whose negotiation has closed, provided that gains be reinvested “as a priority”.'),
 (' (ligne 2152)', ''), (' (line 2152)', ''),
 ('la transposition a plus de deux ans de retard sur l’échéance européenne.', 'la transposition a plus de deux ans de retard sur l’échéance européenne. (Situation à la date de l’estimation ; la loi a été promulguée le 23 décembre 2026.)'),
 ('transposition is more than two years behind the European deadline.', 'transposition is more than two years behind the European deadline. (Position at the date of the estimate; the law was promulgated on 23 December 2026.)'),
 ('Obligations nouvelles si la loi est promulguée.', 'Obligations nouvelles : la loi a été promulguée le 23 décembre 2026.'),
 ('New obligations if the law is enacted.', 'New obligations: the law was enacted on 23 December 2026.'),
 (H + ' ' + H.replace('), Insee.', ', Insee).'), H),
 ('Latest known value: 1,656 hours in 2025 (1,661 in 2024, 1,669 in 2023), INSEE. Latest known value: 1,656 hours in 2025 (1,661 in 2024, 1,669 in 2023, Insee).', 'Latest known value: 1,656 hours in 2025 (1,661 in 2024, 1,669 in 2023), INSEE.'),
 (D.replace('’', "'") + ' ' + D, D),
]
P += [('(%s) · estimation du 27/11/2026' % e, '(%s) · estimation du 05/12/2026' % e) for e in ('EVT-EMP-A6', 'EVT-EMP-B3', 'EVT-EMP-C1', 'EVT-EMP-T2')]
P += [('(%s) · estimate of 27/11/2026' % e, '(%s) · estimate of 05/12/2026' % e) for e in ('EVT-EMP-A6', 'EVT-EMP-B3', 'EVT-EMP-C1', 'EVT-EMP-T2')]
done = set(); vus = []
for a, n in P:
    for enc in (lambda s: s, lambda s: json.dumps(s, ensure_ascii=False)[1:-1], lambda s: html.escape(s, False), html.escape, lambda s: s.replace('’', '&#x27;')):
        x, y = enc(a), enc(n)
        r = subprocess.run(['git', 'grep', '-lF', '-e', x, '--', 'dist', 'traduction'], cwd=R, capture_output=True, text=True)
        for p in r.stdout.split():
            t = open(R + p, encoding='utf-8', newline='').read()
            if x in t and not (x in y and y in t):
                open(R + p, 'w', encoding='utf-8', newline='').write(t.replace(x, y)); done.add(p); vus.append(a[:40])
print(len(done), 'fichiers ;', len(set(vus)), 'phrases sur', len(P)); print('sans effet :', [a[:50] for a, n in P if a[:40] not in vus])
