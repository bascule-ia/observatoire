"""Corrige les cartes chiffrées (FR et EN) après relecture des sources. Idempotent."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))

R = [  # (motif, remplacement)
 (r'5,26 % en octobre 2026', '5,26 % début novembre 2026'),
 (r'5\.26% in October 2026', '5.26% in early November 2026'),
 (r'4 à 10 (pts|points)', r'1,5 à 10 \1'),
 (r'4 to 10 (pts|points)', r'1.5 to 10 \1'),
 (r'sur les barrières que créent quelques fournisseurs de modèles\.', 'sur les barrières à la concurrence dans ces marchés liés à l’IA.'),
 (r'on the barriers created by a few model providers\.', 'on barriers to competition in these AI-related markets.'),
 (r'd’écart de taux sur les obligations à haut rendement : aucun stress de crédit visible aujourd’hui\.',
  'd’écart de taux sur les obligations américaines à haut rendement au 20 novembre 2026 : pas de stress de crédit visible à cette date.'),
 (r'(high-yield bond spread|(of )?spread on high-yield bonds): no (visible credit stress|credit stress visible) today\.',
  'spread on US high-yield bonds on 20 November 2026: no visible credit stress on that date.'),
 (r'des conversations étudiées relèvent de l’apprentissage ou de l’itération plutôt',
  'des conversations Claude.ai étudiées (novembre 2025) relèvent de l’apprentissage, de l’itération ou de la vérification plutôt'),
 (r'Un peu plus de la moitié des conversations relèvent de l’apprentissage ou de l’itération plutôt',
  'Un peu plus de la moitié des conversations (novembre 2025) relèvent de l’apprentissage, de l’itération ou de la vérification plutôt'),
 (r'of the conversations studied (involve|are) learning or iteration rather',
  'of the Claude.ai conversations studied (November 2025) involve learning, iteration or validation rather'),
 (r'(Just over|Slightly more than) half of (the )?conversations involve learning or iteration rather',
  r'\1 half of the conversations (November 2025) involve learning, iteration or validation rather'),
 (r'\(Pologne ; non retrouvé en Norvège\)\.',
  '(Pologne ; une étude norvégienne, qui mesurait les polypes d’au moins 5 mm et non les adénomes, ne le retrouve pas).'),
 (r'\(Poland; not found in Norway\)\.',
  '(Poland; a Norwegian study, which measured polyps of at least 5 mm rather than adenomas, did not find it).'),
 (r'de symptômes dépressifs \(−31 % anxieux\) avec un chatbot thérapeutique conçu par des cliniciens, au premier essai randomisé\.',
  'de symptômes dépressifs chez les participants déprimés traités (−31 % d’anxiété chez les anxieux), avant/après et non face au groupe témoin ; chatbot thérapeutique conçu par des cliniciens, premier essai randomisé.'),
 (r'in depressive symptoms \(−31% anxiety\) with a therap(y|eutic) chatbot designed by clinicians, in the first randomi[sz]ed trial\.',
  'in depressive symptoms among treated participants with depression (−31% anxiety among those with anxiety), before versus after, not against the control group; therapy chatbot designed by clinicians, first randomized trial.'),
 (r'des 12-21 ans américains ont demandé de l’aide à un chatbot \(13,1 % un an plus tôt\) ; 63 % n’en ont parlé à personne\.',
  'des 12-21 ans américains ont demandé conseil ou aide à un chatbot quand ils se sentaient tristes, en colère, nerveux ou stressés (13,1 % un an plus tôt) ; 63 % de ces utilisateurs n’en ont parlé à personne.'),
 (r'of (Americans aged 12-21|US 12–21 year-olds) have asked a chatbot for help \(13\.1% a year earlier\); 63% (have )?told (no one|nobody)\.',
  r'of \1 have asked a chatbot for advice or help when feeling sad, angry, nervous or stressed (13.1% a year earlier); 63% of these users told no one.'),
 (r'depuis fin 2022, contre \+3,8 % sur trois années comparables avant le Covid\.',
  'de fin 2022 au 3e trimestre 2026, contre +7,0 % sur une durée égale avant le Covid.'),
 (r'since (the end of|late) 2022, (versus|against) \+3\.8% over three comparable years before Covid\.',
  'from late 2022 to Q3 2026, versus +7.0% over an equally long period before Covid.'),
 (r'depuis fin 2022 : −0,89 % par an', 'de fin 2022 au 3e trimestre 2026 : −1,02 % par an'),
 (r'since (the end of|late) 2022: −0\.89% a year', 'from late 2022 to Q3 2026: −1.02% a year'),
 (r'à 51,5 % mi-2026\. En Allemagne : \+2,3 pts\.', 'à 51,1 % au 3e trimestre 2026. En Allemagne : +1,8 pt.'),
 (r'to 51\.5% in mid-2026\. In Germany: \+2\.3 (points|pts)\.', 'to 51.1% in Q3 2026. In Germany: +1.8 points.'),
 (r'quand la part du travail recule de 3,3 %', 'quand la part du travail recule de 3,8 %'),
 # fiches des sources liées à ces cartes
 (r'\+10,6 % ; fin 2015 à fin 2018 : \+3,8 %', '+11,0 % ; du 1er trimestre 2016 au 4e trimestre 2019 (même durée) : +7,0 % (relu le 02/01/2027)'),
 (r'\+10\.6%; (end of|late) 2015 to (end of|late) 2018: \+3\.8%', '+11.0%; Q1 2016 to Q4 2019 (same length): +7.0% (checked 02/01/2027)'),
 (r'−3,3 % ; rythme annuel −0,89 %', '−3,8 % ; rythme annuel −1,02 %'),
 (r'−3\.3%; annual pace −0\.89%', '−3.8%; annual pace −1.02%'),
 (r'→ 51,53 % \(T2 2026\) ; Allemagne 52,2 % → 54,49 %', '→ 51,1 % (T3 2026, provisoire) ; Allemagne 52,2 % → 54,0 %'),
 (r'→ 51\.53% \(Q2 2026\); Germany 52\.2% → 54\.49%', '→ 51.1% (Q3 2026, provisional); Germany 52.2% → 54.0%'),
 (r'(\(B1GQ\)[^{}]{0,200}?)2e trimestre 2026', r'\g<1>3e trimestre 2026'),
 (r'(\(B1GQ\)[^{}]{0,200}?)Q2 2026', r'\g<1>Q3 2026'),
 (r'−3\.3%; annual rate −0\.89%', '−3.8%; annual rate −1.02%'),
 # bloc de données qui porte ces mêmes valeurs
 (r'("part_travail_2022T4_2026T3": *)-3\.3', r'\g<1>-3.8'),
 (r'("productivite_2022T4_2026T3": *)10\.6', r'\g<1>11.0'),
 (r'"productivite_2015T4_2018T4": *3\.8', '"productivite_2016T1_2019T4": 7.0'),
 (r'("baisse_par_an_2022_2026": *)-0\.89', r'\g<1>-1.02'),
 (r'"2026-Q2": *51\.53(\s*\},\s*"DE": *\{\s*"2022-Q4": *52\.2,\s*)"2026-Q2": *54\.49', r'"2026-Q3": 51.12\1"2026-Q3": 54.03'),
]
# chiffres en gros des trois cartes américaines et françaises (ces valeurs n'existent nulle part ailleurs)
for a, b in [('+10,6 %', '+11,0 %'), ('+10.6%', '+11.0%'), ('−3,3 %', '−3,8 %'), ('−3.3%', '−3.8%'), ('−0,6 pt', '−1,0 pt'), ('−0.6 pt', '−1.0 pt')]:
    R.append((r'(?<=[>"])' + re.escape(a) + r'(?=["<])', b))

FICHIERS = [f for motif in ('dist/**/*', 'traduction/**/*', 'referentiel/*') for f in glob.glob(motif, recursive=True)
            if f.endswith(('.html', '.json', '.js', '.md')) and not f.startswith(('dist/exports', 'dist/audit'))
            and f not in ('dist/data/scenarios.json',)]
compte = [0] * len(R); modifies = 0
for f in FICHIERS:
    s = open(f, 'rb').read().decode('utf-8')
    t = s
    for i, (a, b) in enumerate(R):
        t, n = re.subn(a, b, t); compte[i] += n
    if t != s:
        open(f, 'wb').write(t.encode('utf-8')); modifies += 1
print(modifies, 'fichiers')
for (a, _), n in zip(R, compte): print(n, a[:70])
