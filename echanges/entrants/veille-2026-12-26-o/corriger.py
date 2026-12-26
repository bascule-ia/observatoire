"""25/12/2026 (o) : quatre corrections revérifiées à la source. Aucune probabilité, aucun seuil, aucun statut,
aucun scénario nouveau. Idempotent.
Sources relues le 25/12/2026 : BFM Tech (21/12, mannequins) ; PDF OIT-CESAO (DOC-VEI-0360) ; METR (05/11) ;
Energinet (en.energinet.dk, 4/3, et energinet.dk, 27/05 : pause du 2 mars, fin prévue le 3 juin, pas de nouvel
accord avant l'automne) ; Dansk Fjernvarme via Ritzau (19/10 : fin de la pause, plan d'urgence en vigueur).
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-o/corriger.py
"""
import glob, hashlib, html, json, re

R = [
    # SC-078 / DOC-VEI-0442 : la page BFM ne dit rien d'une loi ni d'une demande d'étiquetage
    ("Des images de mannequins générées par IA sont montrées aux clients d'Asos sans qu'ils en soient avertis ; aucune loi britannique n'oblige à le signaler et les agences réclament un étiquetage.",
     "Des marques de prêt-à-porter remplacent des mannequins par des images générées par IA sans avertir les consommateurs ; chez Asos, les cinq images testées par le Guardian ont été identifiées comme manipulées par l'IA ; les agences de mannequins s'en inquiètent."),
    ('AI-generated model images are shown to Asos customers without telling them; no UK law requires disclosure and agencies are calling for labelling.',
     'Clothing brands are replacing models with AI-generated images without telling consumers; at Asos, all five images tested by the Guardian were flagged as AI-manipulated; model agencies are worried.'),
    ('Des images de mannequins générées par IA sont montrées aux clients sans le leur dire ; les agences réclament un étiquetage.',
     "Des images de mannequins générées par IA sont montrées aux clients sans les avertir ; les agences de mannequins s'en inquiètent."),
    ('AI-generated model images are shown to customers without telling them; agencies are calling for labelling.',
     'AI-generated model images are shown to customers without warning them; model agencies are worried.'),
    # SC-135 : la phrase citée porte sur le monde, pas sur la région arabe
    ("dans la région arabe, les preuves d'effets de l'IA sur l'emploi restent « plus anecdotiques que causales » (CESAO-OIT, 21/05/2026).",
     "à l'échelle mondiale, hors une étude américaine sur les débutants, les autres éléments restent « plus anecdotiques qu'irréfutablement causaux », selon un rapport sur la région arabe (CESAO-OIT, 21/05/2026)."),
    ("in the Arab region, evidence of AI's effects on employment remains “more anecdotal than causal” (ESCWA-ILO, 21 May 2026).",
     "worldwide, apart from a US study on early-career workers, other evidence remains “more anecdotal than irrefutably causal”, according to a report on the Arab region (ESCWA-ILO, 21 May 2026)."),
    # DOC-VEI-0436
    ('1,9 à 2,2 selon les variantes ;',
     '1,9 à 2,2 selon les instantanés, évaluations et régularisation retenus, mais 1,1 à 2,9 selon la fonction de lien choisie ;'),
    # SC-055 : la pause danoise est terminée
    (" et le Danemark (Energinet : pause temporaire des nouveaux raccordements) ont suspendu de nouveaux raccordements. Pour le Danemark, la page officielle d'Energinet cite notamment les centres de données.",
     " a suspendu de nouveaux raccordements. Le Danemark (Energinet) avait suspendu les nouveaux accords de raccordement au réseau de transport à partir du 2 mars 2026, face à la demande notamment des centres de données ; la pause, d'abord prévue jusqu'au 3 juin, sans nouvel accord avant l'automne, a pris fin le 19 octobre 2026 (Dansk Fjernvarme), remplacée par un ordre de priorité pour l'accès au réseau."),
    (" and Denmark (Energinet: temporary pause on new grid connections) have suspended new connections. For Denmark, Energinet's official page cites data centres among others.",
     " has suspended new connections. Denmark (Energinet) had suspended new transmission grid connection agreements from 2 March 2026, because of demand from data centres among others; the pause, first due to end on 3 June, with no new agreements before the autumn, ended on 19 October 2026 (Dansk Fjernvarme) and was replaced by a priority order for grid access."),
    ('la preuve que la pause danoise ne vise pas les centres de données.', 'la preuve que la pause danoise ne visait pas les centres de données.'),
    ('evidence that the Danish pause does not concern data centres.', 'evidence that the Danish pause did not concern data centres.'),
]
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False),
       lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
fichiers = [f for motif in ('dist/**/*', 'referentiel/**/*.json', 'traduction/*.json',
                            'echanges/entrants/reexamen-2026-12-25/donnees.json')
            for f in glob.glob(motif, recursive=True) if f.endswith(('.html', '.json', '.js', '.csv'))]
compte = [0] * len(R)
for f in sorted(set(fichiers)):
    t = t0 = open(f, encoding='utf-8', newline='').read()
    for i, (a, b) in enumerate(R):
        for e in ENC:
            if e(a) in t and not (e(a) in e(b)):
                compte[i] += t.count(e(a)); t = t.replace(e(a), e(b))
    if t != t0:
        open(f, 'w', encoding='utf-8', newline='').write(t); print(f)
print('remplacements :', compte)

lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
ecrire('dist/data/scenarios.json', lire('referentiel/scenarios-top100.json').replace('\r\n', '\n').replace('\n', '\r\n'))
h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
E = 'dist/data/evaluations.json'
ecrire(E, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(E)))
