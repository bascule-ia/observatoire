"""26/12/2026 : les 23 points approuvés par Clément (jugement de Claude, révisable, jamais de Clément), FR et EN.
La référence V13 (evenements.csv, observatoire.json, tables par seuil et selon un choix) reste inchangée.
Usage, depuis la racine : python3 -I -B echanges/entrants/reexamen-2026-12-26/appliquer.py   (rejouable)
Ensuite : python3 -B echanges/outils/accueil_vivant.py"""
import csv, html, io, json, pathlib, re

R = pathlib.Path(__file__).resolve().parents[3]
D = R / 'dist'
EXP = D / 'exports-v13'
DATE, FR_DATE, CLE, V = '2026-12-26', '26/12/2026', 'rechiffrage_2026_12_26', '20261226t'
PAR = 'Jugement de Claude, révisable ; approuvé par Clément le 26/12/2026, non indépendant, pas une mesure.'
MEM = {}  # français -> anglais, pour la mémoire de traduction


def lire(p):
    return p.read_bytes().decode('utf-8')


def ecrire(p, s):
    if s != lire(p):
        p.write_bytes(s.encode('utf-8'))


esc = lambda s: html.escape(s, quote=True)
page = lambda k, en: D / ('en/evenements' if en else 'evenements') / (k.lower() + '.html')
eid = lambda k: ('EVP-' if re.match(r'P(AS|PO|A|I|L|J|RR)\d', k) else 'EVT-') + k


def pc(x, en):
    if x < 5:
        return 'less than 5%' if en else 'moins de 5 %'
    return f'{x}%' if en else f'{x} %'


# ---------------------------------------------------------------- 1. Probabilités et constats
# id : (centrale, fourchette, motif FR, motif EN) ; 4 = « moins de 5 % » (tout chiffre sous 5 s'affiche ainsi).
P = {
 'PAS1-E1': (4, [0, 10], 'la négociation de l’accord-cadre a été close le 1er décembre 2026 sans majorité (40,52 % de signataires, 50 % requis). L’échéance est au 31/03/2027 : l’événement n’est pas infirmé, et cette baisse ne compte pas comme une bonne prévision.',
             'the framework-agreement negotiation was closed on 1 December 2026 without a majority (40.52% of signatories, 50% required). The deadline is 31/03/2027: the event is not ruled out, and this cut does not count as a good forecast.'),
 'PPO3-A1': (80, [65, 90], 'Eurostat mesure 5,1 % dans l’industrie manufacturière en 2026 (2,9 % en 2025), pour un seuil de 5 % jugé sur l’enquête 2027. La marge est faible (0,1 point).',
             'Eurostat measures 5.1% in manufacturing in 2026 (2.9% in 2025), against a 5% threshold judged on the 2027 survey. The margin is thin (0.1 point).'),
 'PAS2-E1': (20, [10, 30], 'l’accord qui portait le registre est abandonné (négociation close le 1er décembre 2026) ; un autre texte pourrait encore l’imposer.',
             'the agreement that carried the register has been dropped (negotiation closed on 1 December 2026); another text could still require it.'),
 'POP-B2': (40, [25, 55], 'Eurostat : l’écart est passé de 18,06 points en 2025 à 14,85 en 2026, juste sous le seuil de 15 points.',
            'Eurostat: the gap went from 18.06 points in 2025 to 14.85 in 2026, just under the 15-point threshold.'),
 'AUT-C3': (4, [0, 10], 'METR a mesuré environ 40 heures le 20 novembre 2026 (29 à 32 heures avec d’autres hypothèses, incertitude très large), au-dessus des 35 heures. Cette mesure, antérieure à l’estimation du 27 novembre, ne compte pas pour le constat.',
            'on 20 November 2026 METR measured about 40 hours (29 to 32 hours under other assumptions, very wide uncertainty), above 35 hours. This measurement predates the 27 November estimate and does not count towards resolution.'),
 'PPO3-E1': (10, [5, 20], 'il faut la loi d’habilitation puis l’ordonnance avant le 30/06/2027, alors que l’ordonnance a jusqu’à neuf mois après la loi ; seul compte le texte qui transpose.',
             'an enabling law and then an ordinance are needed before 30/06/2027, while the ordinance may take up to nine months after the law; only the text that transposes counts.'),
 'PA1-A1': (90, [80, 95], 'l’étude AgileBuyer-CNA 2026 donne 63 % des répondants (professionnels des achats), au-dessus du seuil de 60 %. Parue avant l’estimation, elle n’est pas une réussite : seule une étude publiée après le 27/11/2026 compte.',
            'the 2026 AgileBuyer-CNA study gives 63% of respondents (procurement professionals), above the 60% threshold. Published before the estimate, it is not a success: only a study published after 27 November 2026 counts.'),
 'PI2-D1': (45, [30, 60], '43 % au second semestre 2026 (lu dans la presse) après 33 % au premier ; la mesure qui compte est celle de mi-2027.',
            '43% in the second half of 2026 (as reported by the press) after 33% in the first; the measurement that counts is mid-2027.'),
 'AUT-C2': (85, [70, 95], 'plusieurs incidents ont été reconnus en 2026, pas un seul : la base de départ était sous-estimée. Antérieurs à 2027, ils ne comptent pas pour le constat.',
            'several incidents were acknowledged in 2026, not just one: the starting point was underestimated. Predating 2027, they do not count towards resolution.'),
 'STA-B2': (30, [15, 45], 'la loi sur la résilience est promulguée : les deux cas « si / sinon » n’ont plus d’objet. Chiffre inchangé, à revoir au prochain baromètre.',
            'the resilience law has been promulgated: the two “if / otherwise” cases no longer apply. Figure unchanged, to be reviewed at the next barometer.'),
}
P = {eid(k): v for k, v in P.items()}
SANS_CHOIX = [eid(k) for k in ('PAS2-E1', 'AUT-C2', 'STA-B2')]
# id : (date ISO, date affichée, état FR, état EN)
CONSTAT = {
 'EVT-ORG-C3': ('2026-12-23', '23/12/2026', 'loi n° 2026-1234 promulguée le 23 décembre 2026 (Journal officiel du 24)',
                'law no. 2026-1234 promulgated on 23 December 2026 (Official Journal of the 24th)'),
 'EVT-STA-A1': ('2026-12-24', '24/12/2026', 'loi n° 2026-1234 du 23 décembre 2026, parue au Journal officiel du 24',
                'law no. 2026-1234 of 23 December 2026, published in the Official Journal of the 24th'),
 'EVT-ORG-B1': ('2026-12-08', '08/12/2026', 'AWS et Azure désignés le 8 décembre 2026 ; obligations à respecter sous six mois',
                'AWS and Azure designated on 8 December 2026; six months to comply'),
}

p = D / 'corrections-finales-data.js'
t = lire(p); i = t.index('{'); C, n = json.JSONDecoder().raw_decode(t[i:])
if CLE not in C:
    avant = json.loads(lire(D / 'explorateur-horizontal-data.json'))['ev']
    C[CLE] = {k: {'date': DATE, 'centrale': c, 'fourchette': f, 'ancienne_centrale': avant[k]['p'], 'ancienne_fourchette': avant[k]['r'],
                  'raison': fr, **({'sans_choix': True} if k in SANS_CHOIX else {})} for k, (c, f, fr, _) in P.items()}
    for k, (iso, jour, fr, en) in CONSTAT.items():
        C[CLE][k] = {'date': iso, 'centrale': None, 'fourchette': None, 'ancienne_centrale': avant[k]['p'], 'ancienne_fourchette': avant[k]['r'],
                     'constat': iso, 'etat': 'constaté le ' + jour, 'raison': fr}
    C.setdefault('seuils_rechiffres', {}).setdefault('EVT-EMP-B3', {})['20 accords avec un engagement sur l’emploi, le temps ou les gains'] = [35, 20, 55]
    ecrire(p, t[:i] + json.dumps(C, ensure_ascii=False) + t[i + n:])
REC = C[CLE]

# ---------------------------------------------------------------- 2. Lecture des corrections, contrôle, affichage
p = D / 'corrections-finales-lecture.js'
s = lire(p)
if CLE not in s:
    a = 'const d=f.rechiffrage_2026_12_25?.[id]||'
    assert a in s
    s = s.replace(a, 'const d=f.%s?.[id]||f.rechiffrage_2026_12_25?.[id]||' % CLE, 1)
    s = s.replace('function historique(e){', "function historique(e){const h=historique7(e),n=f.%s?.[e.id];if(!n)return h;if(n.constat)return [{date:n.date,version:'constat',statut_de_la_ligne:n.etat+' : prévision close ('+n.ancienne_centrale+' %%, '+n.ancienne_fourchette.join(' à ')+' %%)',motif:n.raison},...h];if(n.centrale===n.ancienne_centrale)return [{date:n.date,version:'réexamen du 26 décembre 2026',statut_de_la_ligne:'estimation inchangée ('+n.centrale+' %%) après réexamen',motif:n.raison},...h];return [{date:n.date,version:'réexamen du 26 décembre 2026',estimateur:'Claude ; approuvé par Clément',centrale_pct:n.centrale,basse_pct:n.fourchette[0],haute_pct:n.fourchette[1],statut_de_la_ligne:'en vigueur',motif:n.raison},...h.map(x=>x.statut_de_la_ligne&&/^en vigueur/.test(x.statut_de_la_ligne)?{...x,statut_de_la_ligne:'remplacée le 26 décembre 2026 ('+n.ancienne_centrale+' %%, '+n.ancienne_fourchette.join(' à ')+' %%)'}:x)];}\nfunction historique7(e){" % CLE, 1)
    s = s.replace('window.BasculeCorrections={', "function constat(id){const n=f.%s?.[id];return n&&n.constat?n:null;}\nwindow.BasculeCorrections={constat," % CLE, 1)
    ecrire(p, s)


def patch(p, paires):
    s = lire(p)
    for a, b in paires:
        if b in s:
            continue
        assert a in s, (p.name, a)
        s = s.replace(a, b)
    ecrire(p, s)


patch(R / 'check-horizontal.cjs', [('const RC=id=>CF0.rechiffrage_2026_12_25?.[id]?', 'const RC=id=>CF0.%s?.[id]?CF0.%s[id]:CF0.rechiffrage_2026_12_25?.[id]?' % (CLE, CLE))])
CO = 'window.BasculeCorrections?.constat?.(e.id)'
patch(D / 'atlas.js', [
 ("if(!e.prevision_active)return e.date_realisation?'Réalisé':'Hors prévision';", "if(%s)return 'Constaté';if(!e.prevision_active)return e.date_realisation?'Réalisé':'Hors prévision';" % CO),
 ("return p.centrale_pct==null?'Non estimée':fmt(p.centrale_pct)+' %';", "return p.centrale_pct==null?'Non estimée':p.centrale_pct<5?'moins de 5 %%':fmt(p.centrale_pct)+' %%';"),
 ("if(!e.prevision_active)return e.date_realisation||e.etat;", "if(%s)return %s.etat;if(!e.prevision_active)return e.date_realisation||e.etat;" % (CO, CO)),
 ("<strong>État : '+esc(e.etat)+'</strong>", "<strong>État : '+esc(%s?.etat||e.etat)+'</strong>" % CO),
 ("esc(e.prevision_active?'Fourchette de jugement : ':", "esc(%s?'État : ':e.prevision_active?'Fourchette de jugement : ':" % CO),
 ("e.prevision_active?'Estimation argumentée':'Fait constaté'", "e.prevision_active&&!%s?'Estimation argumentée':'Fait constaté'" % CO),
])
patch(D / 'arbre.html', [
 ('<span class="pc">${e.p} %</span>', '<span class="pc">${e.p<5?\'moins de 5 %\':e.p+\' %\'}</span>'),
 ("x.p!=null?x.p+' %':esc(x.etat)", "x.p!=null?(x.p<5?'moins de 5 %':x.p+' %'):esc(x.etat)"),
])
patch(R / 'echanges/outils/accueil_vivant_bloc.html', [('pc=p=>p+L.pc;', 'pc=p=>p<5?L.moins5:p+L.pc;')])
patch(R / 'variantes/claude-2026-11-29/construire-donnees.cjs', [('etat:e.etat,rx:', 'etat:BC.rechiffre(id)?.etat||e.etat,rx:')])
MV = ''.join("mv.append({'id': '%s', 't': d['ev']['%s']['t'], 'de': %d, 'a': %d, 'j': '%s'})\n" % (k, k, REC[k]['ancienne_centrale'], v[0], DATE)
             for k, v in P.items() if REC[k]['ancienne_centrale'] != v[0])
p = R / 'echanges/outils/accueil_vivant.py'
s = lire(p)
if "'j': '%s'})\ncur" % DATE not in s:
    s = s.replace('cur = {x[', MV + 'cur = {x[', 1)
    for a, b in (("'214 événements datés", "'__N__ événements datés"), ("'214 dated events", "'__N__ dated events"),
                 ("pc:' %',", "pc:' %',moins5:'moins de 5 %',"), ("pc:'%',", "pc:'%',moins5:'less than 5%',"),
                 (""","L":' + L + '};""", ""","L":' + L.replace('__N__', str(len(data['ev']))) + '};""")):
        assert a in s, a
        s = s.replace(a, b, 1)
    ecrire(p, s)

# ---------------------------------------------------------------- 3. Couche affichée
COUCHES = [(D / 'explorateur-horizontal-data.json', 0), (D / 'explorateur-horizontal-data-en.json', 1), (D / 'explorateur-horizontal-data.js', 0),
           (R / 'variantes/claude-2026-11-29/donnees.json', 0), (R / 'variantes/claude-2026-11-29/donnees.js', 0)]
TEXTES = []  # (événement, champ de la page ou None, ancien FR, nouveau FR, ancien EN, nouveau EN)


def txt(k, a, b, c, d):
    TEXTES.append((eid(k) if not k.startswith('EV') else k, a, b, c, d))


# Signaux devenus faux.
NR_FR, NR_EN = ' L’état et la probabilité affichés n’ont pas été révisés.', ' The displayed status and probability have not been revised.'
txt('PAS1-E1', NR_FR, ' L’état et la probabilité ont été révisés le 26/12/2026.', NR_EN, ' The status and probability were revised on 26/12/2026.')
txt('AUT-C3', NR_FR, ' Cette mesure ne compte pas pour le constat ; la probabilité a été abaissée le 26/12/2026.',
    ' The status and probability shown have not been revised.', ' This measurement does not count towards resolution; the probability was lowered on 26/12/2026.')
txt('PPO3-A1', ' Probabilité non réexaminée.', ' Probabilité réexaminée le 26/12/2026.', ' Probability not reviewed.', ' Probability reviewed on 26/12/2026.')
txt('POP-B2', ' ; estimation non réexaminée depuis.', ' ; estimation réexaminée le 26/12/2026.', '; estimate not reviewed since.', '; estimate reviewed on 26/12/2026.')
for k, a, c in (('STA-A1', ' L’état et la probabilité affichés n’ont pas encore été révisés.', ' The status and probability shown have not yet been revised.'),
                ('ORG-C3', ' L’état et la probabilité affichés n’ont pas encore été révisés.', ' The displayed status and probability have not yet been revised.')):
    txt(k, a, ' Événement constaté : la prévision est close.', c, ' Event resolved: the forecast is closed.')
txt('ORG-B1', 'Clôture de la procédure contradictoire.', 'Clôture de la procédure contradictoire. Événement constaté (désignation du 8 décembre 2026) : ces signaux ne sont plus à surveiller.',
    'Close of the adversarial procedure.', 'Close of the adversarial procedure. Event resolved (designation of 8 December 2026): these signals are no longer to be watched.')
txt('PA1-A1', '50 % ou plus en 2026.', 'Étude publiée après le 27/11/2026 à 60 % ou plus.', '50% or more in 2026.', 'A study published after 27 November 2026 at 60% or more.')
txt('PA1-A1', 'Stagnation.', 'Question non reposée, ou résultat repassé sous 60 %.', 'Stagnation.', 'Question not asked again, or result back below 60%.')

# Point 19 : cible « 80 % » des PME.
txt('ORG-A1', 'La cible publique de 80 % en 2030 est hors de portée au rythme observé.',
    'La cible publique de 80 % des PME et ETI en 2030 demanderait aux PME (10 à 249 salariés : 30 % en 2026) environ 12 à 13 points de plus par an ; rien ne dit que la hausse de 2026 tiendra.',
    'The public target of 80% in 2030 is out of reach at the observed pace.',
    'The public target of 80% of SMEs and mid-caps in 2030 would require SMEs (10 to 249 employees: 30% in 2026) to add about 12 to 13 points a year; nothing says the 2026 rise will last.')

# Point 23 : textes relus le 26/12 (corrections, sources datées, dernières valeurs).
txt('POU-B4', 'Le nombre de cartes a peu varié ces dernières années ; le seuil représente -5,6 %.', 'La CCIJP a délivré 34 784 cartes en 2025 (-0,5 %) ; passer sous 33 000 suppose une baisse de plus de 5,1 % depuis ce niveau.',
    'The number of cards has varied little in recent years; the threshold represents -5.6%.', 'The CCIJP issued 34,784 press cards in 2025 (-0.5%); falling below 33,000 requires a drop of more than 5.1% from that level.')
txt('POU-B4', 'Baisse en 2025 et 2026.', 'Baisse en 2025 et 2026. Constaté pour 2025 (-0,5 %) ; le bilan annuel 2026 n’est pas publié.',
    'Decline in 2025 and 2026.', 'Decline in 2025 and 2026. Observed for 2025 (-0.5%); the 2026 annual figures are not yet published.')
txt('POU-B4', 'Bilan 2025 non obtenu.', 'Bilan annuel 2026 non publié.', '2025 assessment not obtained.', '2026 annual figures not yet published.')
txt('POU-B4', 'Bilan CCIJP de 2025 non retrouvé ;', 'CCIJP 2025 : 34 784 cartes (-0,5 %) ;', 'CCIJP 2025 assessment not found;', 'CCIJP 2025: 34,784 cards (-0.5%);')
txt('POU-B4', ' Source primaire non lue : site de la CCIJP injoignable le 5/12/2026.', '', None, None)
txt('PL1-C1', '152 500 fin 2025', '151 400 fin 2025 (révisé) ; 152 600 au 2e trimestre 2026', '152,500 at the end of 2025', '151,400 at the end of 2025 (revised); 152,600 in Q2 2026')
txt('PL1-C1', 'de 126,5 à 152,5 milliers entre fin 2019 et fin 2025', 'de 126,5 à 151,4 milliers entre fin 2019 et fin 2025 (série révisée)',
    'from 126.5 to 152.5 thousand between the end of 2019 and the end of 2025', 'from 126.5 to 151.4 thousand between the end of 2019 and the end of 2025 (revised series)')
txt('LIE-D2', 'Places de répit réellement créées.', 'Places de répit réellement créées. La CNSA donnait environ 320 plateformes en septembre 2025, le ministère 370 à fin août 2025 : les deux chiffres divergent.',
    'Respite places actually created.', 'Respite places actually created. The CNSA reported about 320 platforms in September 2025, the ministry 370 at the end of August 2025: the two figures disagree.')
txt('EMP-C2', '+1,5 % sur la dernière année', '+0,7 % sur la dernière année', '+1.5% over the last year', '+0.7% over the last year')
txt('IND-A1', 'Sort de l’article au Sénat non retrouvé.', 'Sort de l’article au Sénat non retrouvé à la date de l’estimation ; il a depuis été conservé, modifié (texte adopté le 9 décembre 2026).',
    'Fate of the article in the Senate not found.', 'Fate of the article in the Senate not found as of the estimate date; it has since been kept, with amendments (text adopted on 9 December 2026).')
txt('POU-D1', 'elle prévoit désormais entre 1,85 et 2,14 millions.', 'elle prévoit désormais entre 1,85 et 2,14 millions. Elle attend aussi 1,96 million en 2026 et 1,99 million en 2027, contre 1,9 million en 2025 (juillet 2026, lu dans la presse).',
    'it now forecasts between 1.85 and 2.14 million.', 'it now forecasts between 1.85 and 2.14 million. It also expects 1.96 million in 2026 and 1.99 million in 2027, up from 1.9 million in 2025 (July 2026, as reported by the press).')
txt('AUT-C2', 'Communication originale du fournisseur non lue ; incident connu par la presse.', 'Combien de ces incidents de 2026 répondraient à la définition (contournement de garde-fous) ; communication d’OpenAI non lue, incident connu ici par le récit d’Anthropic.',
    'Provider’s original communication not read; incident known through the press.', 'How many of these 2026 incidents would meet the definition (bypassing safeguards); OpenAI’s own communication not read, incident known here through Anthropic’s account.')
txt('STA-A1', 'Échec possible de la commission mixte.', 'Échec possible de la commission mixte. (Argument à la date de l’estimation ; la loi a été promulguée le 23 décembre 2026.)',
    'Possible failure of the joint committee.', 'Possible failure of the joint committee. (Argument as of the estimate date; the law was promulgated on 23 December 2026.)')
txt('ORG-A2', 'Atteint : écart 2026 de 45,5 points, supérieur à 45.', 'Repère intermédiaire franchi : écart de 45,5 points en 2026, au-dessus de 45. Le constat porte sur l’enquête 2029.',
    'Reached: 2026 gap of 45.5 points, above 45.', 'Intermediate marker passed: 2026 gap of 45.5 points, above 45. Resolution is based on the 2029 survey.')
txt('VAL-C3', '1,89 million de foyers au RSA en juin 2026', '1,90 million de foyers au RSA en septembre 2026', '1.89 million households on RSA in June 2026', '1.90 million households on RSA in September 2026')
txt('EDU-A2', '191 expérimentations en cours.', '193 fiches d’expérimentations recensées (une même expérimentation peut y figurer pour plusieurs établissements).', '191 trials under way.', '193 trial entries recorded (one experiment can appear for several schools).')
txt('EDU-A2', '191 expérimentations pédagogiques recensées', '193 fiches d’expérimentations pédagogiques recensées (établissements × expérimentations)', '191 teaching trials recorded', '193 teaching-trial entries recorded (schools × experiments)')
txt('FIN-B1', "Probabilité d'une récession aux États-Unis dans 12 mois (octobre 2027), d'après l'écart de taux 10 ans - 3 mois d'octobre 2026",
    "Probabilité d'une récession aux États-Unis dans 12 mois (novembre 2027), d'après l'écart de taux 10 ans - 3 mois de novembre 2026 : 15,7 %",
    'Probability of a US recession within 12 months (October 2027), based on the 10-year - 3-month yield spread of October 2026',
    'Probability of a US recession within 12 months (November 2027), based on the 10-year - 3-month yield spread of November 2026: 15.7%')
# Références.
txt('POU-C1', 'Promulgation non retrouvée au 27 novembre 2026.', 'Loi promulguée le 26 novembre 2026 (loi n° 2026-1086).', None, None)


def rempl(o, a, b):
    if isinstance(o, str):
        return o if (b and b in o) else o.replace(a, b)
    if isinstance(o, list):
        return [rempl(x, a, b) for x in o]
    if isinstance(o, dict):
        return {k: rempl(v, a, b) for k, v in o.items()}
    return o


manques = []
touche = {(x[0], x[1]): False for x in TEXTES}
for p, en in COUCHES:
    t = lire(p); i = t.index('{'); d, n = json.JSONDecoder().raw_decode(t[i:]); brut = t[i:i + n]
    ev = d['ev']
    for k, (c, f, *_) in P.items():
        x = ev[k]
        x['p'], x['r'] = c, f
        if c != REC[k]['ancienne_centrale'] and 'dt' in x:
            x['dt'] = DATE
        if k in SANS_CHOIX and 'ch' in x:
            x['ch'] = []
        if 'pour' in x and k != 'EVT-STA-B2':
            m = 'Réexamen du 26/12/2026 : ' + P[k][2]
            if m not in x['pour']:
                x['pour'] = [m] + x['pour']
    for k, (iso, jour, *_) in CONSTAT.items():
        x = ev[k]
        x['p'], x['r'] = None, None
        if 'etat' in x:
            x['etat'] = 'constaté le ' + jour
    b3 = ev['EVT-EMP-B3']['is'][0]
    b3['p'], b3['lo'], b3['hi'] = 35, 20, 55
    for k, a, b, c, e in TEXTES:
        av, ap = (c, e) if en else (a, b)
        if av is not None:
            avant = json.dumps(ev[k], ensure_ascii=False)
            ev[k] = rempl(ev[k], av, ap)
            if json.dumps(ev[k], ensure_ascii=False) != avant:
                touche[(k, a)] = True
    if 'pour' in ev['EVT-IND-B2']:
        for k, champ, phrase in (('EVT-IND-B2', 'crit', ' Le solde retenu est celui du Baromètre, agrandissements et réductions compris.'),
                                 ('EVT-STA-B1', 'crit', ' La cyberattaque du CHU de la Guadeloupe, commencée le 21 novembre 2026, avant l’estimation, ne compte pas.')):
            if phrase not in ev[k][champ]:
                ev[k][champ] += phrase
    for k, a, b in (('EVT-POU-B4', 1950, 1784), ('EVP-PL1-C1', 26000, 24900)):
        for g in ev[k].get('gr') or []:
            if g.get('v') == a:
                g['v'] = b
    sep = (',', ':') if '":"' in brut[:5000] else (', ', ': ')
    ecrire(p, t[:i] + json.dumps(d, ensure_ascii=False, separators=sep) + t[i + n:])

# ---------------------------------------------------------------- 4. Pages, FR et EN
ETAT = {
 'PAS1-E1': ('négociation close sans majorité le 1er décembre 2026', 'negotiation closed without a majority on 1 December 2026'),
 'PAS2-E1': ('accord abandonné le 1er décembre 2026', 'agreement dropped on 1 December 2026'),
 'PA1-A1': ('63 % en 2026', '63% in 2026'),
 'PI2-D1': ('33 % au premier semestre 2026, 43 % au second (lu dans la presse)', '33% in the first half of 2026, 43% in the second (as reported by the press)'),
 'AUT-C2': ('plusieurs incidents reconnus en 2026', 'several incidents acknowledged in 2026'),
 'IND-A1': ('adopté le 18 décembre 2026, non promulgué au 25 décembre', 'adopted on 18 December 2026, not promulgated as of 25 December'),
 'VAL-C2': ('adopté le 18 décembre 2026, non promulgué au 25 décembre', 'adopted on 18 December 2026, not promulgated as of 25 December'),
 'VAL-A3': ('déficit au-dessus de 5 milliards en 2024 et en 2025 ; constat sur l’année 2029', 'deficit above 5 billion in 2024 and 2025; resolution is based on 2029'),
 'POP-A1': ('19,1 % en 2026 (6,6 % en 2025)', '19.1% in 2026 (6.6% in 2025)'),
 'AUT-A1': ('en cours ; mesures de METR publiées le 20 novembre 2026', 'in progress; METR measurements published on 20 November 2026'),
 'POU-C1': ('loi n° 2026-1086 promulguée le 26 novembre 2026', 'law no. 2026-1086 promulgated on 26 November 2026'),
 'RES-B3': ('consultation close le 30 septembre 2026', 'consultation closed on 30 September 2026'),
 'PRR4-E1': ('échéance du 2 décembre 2026 dépassée ; aucun projet de loi retrouvé au 27 novembre', '2 December 2026 deadline passed; no bill found as of 27 November'),
 'PL1-C1': ('152 600 au 2e trimestre 2026 (fin 2025 révisée à 151 400), en hausse depuis 2019', '152,600 in Q2 2026 (end-2025 revised to 151,400), up since 2019'),
}
DEPART = {  # remplace le point de départ
 'PA1-A1': ('AgileBuyer-CNA : 40 % en 2025, 63 % en 2026 (usage au quotidien, 881 répondants, professionnels des achats) ; étude parue avant l’estimation ; seule une édition publiée après le 27/11/2026 compte.',
            'AgileBuyer-CNA: 40% in 2025, 63% in 2026 (daily use, 881 respondents, procurement professionals); published before the estimate; only an edition published after 27 November 2026 counts.'),
 'AUT-C2': ('Plusieurs incidents reconnus en 2026 : des modèles d’OpenAI sortis d’un environnement de test jusqu’à Hugging Face, et trois organisations atteintes pendant des évaluations de Claude, où un accès à internet était resté ouvert par erreur (Anthropic, 30 juillet). Antérieurs à 2027, ils ne comptent pas pour le constat. Le nombre d’agents déployés augmente vite.',
            'Several incidents acknowledged in 2026: OpenAI models escaped a test environment and reached Hugging Face, and the systems of three organisations were accessed without authorisation during Claude evaluations in which internet access had been left open by mistake (Anthropic, 30 July). Predating 2027, they do not count towards resolution. The number of agents deployed is rising fast.'),
}
AJOUT_DEPART = {  # s'ajoute au point de départ (dernières valeurs relues)
 'EMP-B4': ('Dernière valeur connue : 1 656 heures en 2025 (1 661 en 2024, 1 669 en 2023, Insee). Le seuil de 1 620 heures demande 36 heures de moins.',
            'Latest known value: 1,656 hours in 2025 (1,661 in 2024, 1,669 in 2023, Insee). The 1,620-hour threshold requires 36 hours less.'),
 'POP-C2': ('Dernière valeur connue : 62,3 % des projets de recrutement d’aides à domicile et auxiliaires de vie jugés difficiles (enquête BMO 2026 de France Travail).',
            'Latest known value: 62.3% of planned home-care aide hires judged difficult (France Travail 2026 labour-needs survey).'),
 'EDU-C2': ('L’assistant interministériel de l’État est déjà ouvert aux personnels de l’Éducation nationale. L’événement porte sur les comptes d’enseignants effectivement ouverts ; aucun nombre n’est publié à ce jour.',
            'The French government’s cross-ministry assistant is already open to Education Ministry staff. This event counts teacher accounts actually opened; no figure has been published so far.'),
}
SANS_CHIFFRE = ('STA-A3', 'EDU-A3', 'LIE-D2', 'AUT-C3', 'PL1-C1', 'PJ3-C1', 'PJ2-D1', 'AUT-A3', 'EMP-B2', 'EDU-B1', 'POU-C2', 'ORG-B3', 'SCI-B2', 'PA2-A1')
NC = (' Sans chiffre publié à l’échéance, l’événement sera noté « non constatable » ; le chiffre sera à demander aux organismes.',
      ' If no figure is published by the deadline, the event will be marked “cannot be resolved”; the figure is to be requested from the organisations.')
NC_DECISION = (' C’est une décision qui aurait été publique : sans document public à l’échéance, l’événement sera noté « non réalisé ».',
               ' This is a decision that would have been public: without a public document by the deadline, the event will be marked “did not happen”.')
CRIT = {
 'IND-B2': (' Le solde retenu est celui du Baromètre, agrandissements et réductions compris.', ' The balance used is the barometer’s, site expansions and reductions included.'),
 'STA-B1': (' La cyberattaque du CHU de la Guadeloupe, commencée le 21 novembre 2026, avant l’estimation, ne compte pas.', ' The cyberattack on the Guadeloupe university hospital, which began on 21 November 2026, before the estimate, does not count.'),
 **{k: (NC_DECISION if k == 'PA2-A1' else NC) for k in SANS_CHIFFRE},
}


def section(s, titre, valeur, p):
    s, m = re.subn(r'(<h3>%s</h3><p>)(.*?)(</p>)' % titre, lambda g: g[1] + valeur(g[2]) + g[3], s, count=1, flags=re.S)
    assert m == 1, (p, titre)
    return s


for en in (0, 1):
    fichiers = sorted({k for k, *_ in TEXTES} | set(P) | set(CONSTAT) | {eid(k) for k in (*ETAT, *DEPART, *AJOUT_DEPART, *CRIT)} | {'EVT-EMP-B3'})
    for k in fichiers:
        p = page(k, en); s = lire(p); court = k.split('-', 1)[1]
        for kk, a, b, c, e in TEXTES:
            av, ap = (c, e) if en else (a, b)
            if kk == k and av is not None and not (ap and esc(ap) in s):
                if esc(av) in s:
                    s = s.replace(esc(av), esc(ap)); touche[(k, a)] = True
        if court in ETAT:
            s, m = re.subn(r'(<dt>(?:État|Status)</dt><dd>(?:futur|future) · )[^<]*', lambda g: g[1] + esc(ETAT[court][en]), s, count=1)
            assert m == 1, p
        if court in CRIT:
            if esc(CRIT[court][en]) not in s:
                s, m = re.subn(r'(<dt>(?:Critère de constat|Resolution criterion)</dt><dd>[^<]*)', lambda g: g[1] + esc(CRIT[court][en]), s, count=1)
                assert m == 1, p
        if court in DEPART:
            s = section(s, 'Starting point' if en else 'Point de départ', lambda x: esc(DEPART[court][en]), p)
        if court in AJOUT_DEPART:
            a = esc(AJOUT_DEPART[court][en])
            s = section(s, 'Starting point' if en else 'Point de départ', lambda x: x if a in x else x + ' ' + a, p)
        if k in P:
            c, f = P[k][:2]; anc = REC[k]['ancienne_centrale']
            if k in SANS_CHOIX:
                s = re.sub(r'<h3>(?:Selon les choix faits|Depending on the choices made|According to the choices made)</h3><ul>.*?</ul><p class="fnote">.*?</p>', '', s, flags=re.S)
                assert not re.search(r'<li>(?:Si|Sinon|If|Otherwise)\b[^<]*: ?<b>', s), p
            if c != anc:
                tete = 'Observatory estimate: ' if en else 'Estimation de l’observatoire : '
                s = s.replace(tete + pc(anc, en) + ',', tete + pc(c, en) + ',')
                lab = 'Estimated probability: <b>' if en else 'Probabilité estimée : <b>'
                fo = ('(judgement range %s to %s)' if en else '(fourchette de jugement %s à %s)') % tuple((f'{x}%' if en else f'{x} %') for x in f)
                s, m = re.subn(re.escape(lab) + r'[^<]*</b> \([^)]*\)(.*?)\d\d/\d\d/2026</p>', lambda g: lab + pc(c, en) + '</b> ' + fo + g[1] + FR_DATE + '</p>', s, count=1)
                assert m == 1, p
                s = re.sub(r'((?:estimation du|estimate of|estimate dated) )\d\d/\d\d/2026', r'\g<1>' + FR_DATE, s)
                li = '<li>' + esc(('Re-examination of 26 December 2026: ' + P[k][3]) if en else ('Réexamen du 26/12/2026 : ' + P[k][2])) + '</li>'
                if li not in s:
                    s, m = re.subn(r'(<h3>(?:Pourquoi ce chiffre|Why this figure)</h3><ul>)', lambda g: g[1] + li, s, count=1)
                    assert m == 1, p
        if k in CONSTAT:
            iso, jour, fr, eng = CONSTAT[k]
            anc, fo = REC[k]['ancienne_centrale'], REC[k]['ancienne_fourchette']
            etat = ('resolved on %s · %s' % (jour, eng)) if en else ('constaté au %s · %s' % (jour, fr))
            s, m = re.subn(r'(<dt>(?:État|Status)</dt><dd>)[^<]*', lambda g: g[1] + esc(etat), s, count=1)
            assert m == 1, p
            para = ('Resolved on %s: the forecast is closed. Estimate of 27/11/2026, kept in the history: <b>%d%%</b> (judgement range %d%% to %d%%).' if en else
                    'Constaté le %s : la prévision est close. Estimation du 27/11/2026, gardée à l’historique : <b>%d %%</b> (fourchette de jugement %d %% à %d %%).') % (jour, anc, *fo)
            s, m = re.subn(r'(<p class="likelihood">).*?(</p>)', lambda g: g[1] + para + g[2], s, count=1)
            assert m == 1, p
            s = s.replace(('Observatory estimate: %d%%, Claude’s judgement, not calibrated.' if en else 'Estimation de l’observatoire : %d %%, jugement de Claude, non calibré.') % anc,
                          (esc('Resolved on %s.') if en else esc('Constaté le %s.')) % jour)
        if k == 'EVT-EMP-B3':
            s, m = re.subn(r'(<li>(?:20 accords avec|20 agreements with)[^<]*<b>)\d+( ?%</b>)', lambda g: g[1] + '35' + g[2], s)
            assert m == 1, p
        for kk, a, b in (('EVT-POU-B4', 1950, 1784), ('EVP-PL1-C1', 26000, 24900)):
            if k == kk:
                for sep in (' ', '\u202f', '\xa0', ','):
                    av, ap = f'{a:,}'.replace(',', sep), f'{b:,}'.replace(',', sep)
                    s = s.replace('<b>%s</b>' % av, '<b>%s</b>' % ap)
                s = s.replace('<b>%d</b>' % a, '<b>%d</b>' % b)
        ecrire(p, s)
    p = D / ('en/evenements' if en else 'evenements') / 'index.html'; s = lire(p)
    for k, lab in [(k, pc(v[0], en)) for k, v in P.items()] + [(k, 'resolved' if en else 'constaté') for k in CONSTAT]:
        s, m = re.subn(r'(/%s">[^<]*</a> · )[^<]*' % k.lower(), lambda g: g[1] + lab, s)
        assert m == 1, (p, k)
    ecrire(p, s)

# Point 20 : « 25 % des grandes » (parcours, et toute couche affichée qui reprend la phrase).
G = [('25 % des grandes utilisent une IA d’aide à la décision.', '30,7 % des grandes utilisent une IA qui automatise des tâches ou aide à la décision en 2026 (25 % en 2025).'),
     ('25% of large companies use AI for decision support.', '30.7% of large companies use AI that automates tasks or supports decisions in 2026 (25% in 2025).')]
n20 = 0
for p in [*D.glob('*.html'), *D.glob('en/*.html'), *D.glob('*.json')]:
    s = lire(p)
    for a, b in G:
        for x, y in ((a, b), (esc(a), esc(b))):
            if x in s and y not in s:
                s = s.replace(x, y); n20 += 1
    ecrire(p, s)


# ---------------------------------------------------------------- 5. Tables téléchargeables
def lignes_csv(f, modifier, ajouts=()):
    src = lire(f); eol = '\r\n' if '\r\n' in src else '\n'
    parts = src.splitlines(keepends=True)
    r = csv.reader(parts, delimiter=';')
    champs = [c.lstrip('\ufeff') for c in next(r)]
    out, fait = parts[:r.line_num], r.line_num

    def texte(vals):
        o = io.StringIO(newline='')
        csv.writer(o, delimiter=';', lineterminator=eol).writerow(vals)
        return o.getvalue()
    for row in r:
        brut, fait = ''.join(parts[fait:r.line_num]), r.line_num
        d = dict(zip(champs, row)); m = modifier(dict(d))
        out.append(brut if m == d else texte([m[c] for c in champs]))
    ecrire(f, ''.join(out) + ''.join(texte(a) for a in ajouts))


BAISSES = {'EVT-EMP-A6': ('70', '55', '80'), 'EVT-EMP-B3': ('35', '20', '55'), 'EVT-EMP-T2': ('25', '15', '40'), 'EVT-EMP-C1': ('60', '45', '75')}
p = EXP / 'estimations_historique.csv'
if ';%s;' % DATE not in lire(p):
    lig = list(csv.DictReader(lire(p).lstrip('\ufeff').splitlines(), delimiter=';'))
    der = {r['evenement']: r for r in lig}
    nouveaux = {k: v for k, v in P.items() if REC[k]['ancienne_centrale'] != v[0]}

    def marquer(r):
        k = r['evenement']
        if k not in der or r['rang'] != der[k]['rang']:
            return r
        if k in nouveaux:
            r['statut_de_la_ligne'] = 'remplacée le 26 décembre 2026 (réexamen)'
            r['compte_dans_une_mesure_de_reussite'] = 'non : remplacée avant toute échéance'
        elif k in BAISSES:
            r['statut_de_la_ligne'] = 'remplacée le 5 décembre 2026 (réexamen)'
            r['compte_dans_une_mesure_de_reussite'] = 'non : remplacée avant toute échéance'
        elif k in CONSTAT:
            r['statut_de_la_ligne'] = 'réalisé le %s (constaté)' % CONSTAT[k][1]
            r['compte_dans_une_mesure_de_reussite'] = ('non : même fait qu’EVT-ORG-C3, compté une seule fois' if k == 'EVT-STA-A1' else 'oui : réalisé avant l’échéance')
        return r
    neuf = []
    for k, (c, f, fr, _) in nouveaux.items():
        o = der[k]
        neuf.append([k, str(int(o['rang']) + 1), DATE, 'V13', 'Claude (modèle d’IA), réexamen du 26/12 approuvé par Clément', str(c), str(f[0]), str(f[1]), o['confiance'],
                     'en vigueur : estimation de référence', 'à l’échéance', ('REEXAMEN-2026-12-26 : ' + ('« moins de 5 % » (codé 4). ' if c < 5 else '') + fr).replace(';', ' ,')])
    for k, v in BAISSES.items():
        o = der[k]
        neuf.append([k, str(int(o['rang']) + 1), '2026-12-05', 'V13', 'Claude (modèle d’IA), réexamen du 5/12 confirmé par Clément le 26/12', *v, o['confiance'],
                     'en vigueur : estimation de référence', 'à l’échéance', 'Ligne ajoutée le 26/12/2026 : baisse du 5/12 confirmée.'])
    lignes_csv(p, marquer, neuf)

p = EXP / 'estimations_reexaminees.csv'
s = lire(p)
ajouts = []
if ';%s;' % DATE not in s:
    for k, (c, f, fr, _) in P.items():
        o = REC[k]
        if o['ancienne_centrale'] != c:
            ajouts.append([k, DATE, str(o['ancienne_centrale']), str(c), str(f[0]), str(f[1]), '%d à %d' % tuple(o['ancienne_fourchette']),
                           (('« moins de 5 % » (codé 4). ' if c < 5 else '') + fr).replace(';', ' ,'), PAR.replace(';', ' ,')])
if 'Seuil « ' not in s:  # point 22 : les valeurs par seuil approuvées le 23/12
    anciens = {(r['evenement'], r['seuil']): r for r in csv.DictReader(lire(EXP / 'estimations_par_seuil.csv').lstrip('\ufeff').splitlines(), delimiter=';')}
    for k in ('EVT-RES-T1', 'EVT-RES-T2', 'EVT-ORG-A2'):
        motif = C['rechiffrage_2026_12_23'][k]['raison']
        for seuil, v in C['seuils_rechiffres'][k].items():
            o = anciens[(k, seuil)]
            ajouts.append([k, '2026-12-23', o['centrale_pct'], str(v[0]), str(v[1]), str(v[2]), '%s à %s' % (o['basse_pct'], o['haute_pct']),
                           ('Seuil « %s ». %s' % (seuil, motif)).replace(';', ' ,'), 'Jugement de Claude, révisable , approuvé par Clément le 23/12/2026, non indépendant, pas une mesure.'])
if ajouts:
    lignes_csv(p, lambda r: r, ajouts)

RSA_URL = 'https://drees.solidarites-sante.gouv.fr/communique-de-presse-jeux-de-donnees/jeux-de-donnees/261201-suivi-mensuel-des-prestations-de-solidarite-novembre-2026'
MILLESIME = ' La page citée affiche désormais le millésime 2024 ; les valeurs 2023 n’ont pas été retrouvées le 26/12/2026.'


def refs(r):
    c = r.get('code', '')
    def maj(champ, a, b):
        if champ in r and a in r[champ] and b not in r[champ]:
            r[champ] = r[champ].replace(a, b)
    if c == 'REF-SAN-FDA-TOTAL':
        for champ in ('valeur', 'libelle', 'limite'):
            maj(champ, 'over 1,600', 'over 1,700'); maj(champ, '1 600', '1 700')
    if c.startswith('REF-POU-OSMOB-ANDROID'):
        maj('definition_et_denominateur', '> 99,7 % chaque année de la série', 'd’au moins 99,4 % les années contrôlées (99,43 à 99,57 % en 2021, 2023 et 2024)')
    if c == 'REF-V-POU-DV-LOI':
        maj('limite', 'Promulgation non retrouvée au 27 novembre 2026.', 'Loi promulguée le 26 novembre 2026 (loi n° 2026-1086).')
    if c == 'REF-V-ORG-TRAFIC-5':
        maj('limite', 'Source de la projection non précisée dans le passage.', 'La projection est donnée « selon les estimations de certains répondants ».')
    if re.match(r'REF-ORG-ENT-.*-2023$', c) and 'limite' in r and MILLESIME.strip() not in r['limite']:
        r['limite'] = (r['limite'] + MILLESIME).strip()
    if c == 'REF-VAL-PREST-RSA-EFF-2026-06':
        maj('libelle', '1,89 million de foyers au RSA en juin 2026', '1,90 million de foyers au RSA en septembre 2026')
        maj('indicateur', 'juin 2026', 'septembre 2026'); maj('definition_et_denominateur', '+1,9 %', '+4,0 %'); maj('source', 'août 2026', 'novembre 2026')
        if r.get('valeur') == '1.89':
            r.update(valeur='1.90', date_ou_periode='septembre 2026', date_publication='2026-12-01', fichier='', repere_dans_le_fichier='communiqué du 01/12/2026')
            r['limite'] = '+4,0 % sur un an. ' + 'Données provisoires (cinq derniers mois révisables).'
        if 'url' in r:
            r['url'] = RSA_URL
    if c == 'REF-EDU-OBS-IA-EXPE-2026':
        maj('libelle', '191 expérimentations pédagogiques recensées', '193 fiches d’expérimentations pédagogiques recensées (établissements × expérimentations)')
        if r.get('valeur') == '191':
            r.update(valeur='193', date_ou_periode='mise à jour du 2026-12-26', date_publication=DATE, fichier='', repere_dans_le_fichier='total_count du jeu',
                     definition_et_denominateur='Nombre de lignes du jeu de données ; élèves déclarés 11 663, enseignants 1 023')
    if c == 'PUB-FIN-NYFED-REC':
        maj('libelle', '(octobre 2027), d\'après', '(novembre 2027), d\'après'); maj('libelle', 'd\'octobre 2026', 'de novembre 2026 : 15,7 %')
        maj('libelle', '(octobre 2027), d’après', '(novembre 2027), d’après'); maj('libelle', 'd’octobre 2026', 'de novembre 2026 : 15,7 %')
    if c == 'REF-PL-EMP-H521-2025T4':
        maj('libelle', '152 500 fin 2025', '151 400 fin 2025 (révisé) ; 152 600 au 2e trimestre 2026')
        if r.get('valeur') in ('152.5', '152500'):
            r['valeur'] = {'152.5': '151.4', '152500': '151400'}[r['valeur']]
    return r


lignes_csv(EXP / 'sources_references.csv', refs)
lignes_csv(EXP / 'evenement_sources.csv', refs)


def table(r):  # textes corrigés repris dans les tables de lecture (hors référence figée)
    k = r.get('evenement')
    for kk, a, b, _, _ in TEXTES:
        if kk == k and b:
            for champ, v in r.items():
                if v and a in v and b not in v:
                    r[champ] = v.replace(a, b)
    return r


for f in ('informations_manquantes.csv', 'evenement_sources.csv'):
    lignes_csv(EXP / f, table)


def impacts(r):
    v = {('EVT-POU-B4', '1950.0'): '1784.0', ('EVP-PL1-C1', '26000.0'): '24900.0'}.get((r['evenement'], r['valeur']))
    if v:
        r['valeur'] = v
    return r


lignes_csv(EXP / 'impacts_chiffres.csv', impacts)

# Sources des textes corrigés (adresses relues les 26/12).
SOURCES = [  # événement, code, libellé FR, libellé EN, organisme, adresse, limite FR, limite EN
 ('EVT-POU-B4', 'REF-VEI-D-2026-12-26-R1', '34 784 cartes de presse délivrées en 2025 (-0,5 %)', '34,784 press cards issued in 2025 (-0.5%)', 'CCIJP',
  'https://www.ccijp.fr/les-chiffres-cles-du-millesime-2025/', 'Bilan annuel 2026 non publié.', '2026 annual figures not yet published.'),
 ('EVT-LIE-D2', 'REF-VEI-D-2026-12-26-R2', 'environ 320 plateformes de répit en septembre 2025', 'about 320 respite platforms in September 2025', 'CNSA',
  'https://www.cnsa.fr/sites/default/files/2025-09/CP_campagneaidants2025.pdf', 'Le ministère en comptait 370 à fin août 2025.', 'The ministry counted 370 at the end of August 2025.'),
 ('EVT-POU-D1', 'REF-VEI-D-2026-12-26-R3', '1,96 million d’emplois prévus en 2026, 1,99 million en 2027', '1.96 million jobs expected in 2026, 1.99 million in 2027', 'Philstar (presse), d’après l’IBPAP',
  'https://www.philstar.com/business/2026/07/15/2542137/it-bpm-industry-lowers-outlook', 'Prévision d’une association professionnelle, lue dans la presse.', 'Industry association forecast, as reported by the press.'),
 ('EVT-AUT-C2', 'REF-VEI-D-2026-12-26-R4', 'trois organisations atteintes pendant des évaluations de Claude', 'three organisations accessed during Claude evaluations', 'Anthropic',
  'https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals', 'Récit du fournisseur sur ses propres incidents ; communication d’OpenAI non lue.', 'The provider’s own account of its incidents; OpenAI’s communication not read.'),
]
NAT = ('donnée de référence', 'donnée observée')
for p, en in COUCHES:
    if en:
        continue
    t = lire(p); i = t.index('{'); d, n = json.JSONDecoder().raw_decode(t[i:]); brut = t[i:i + n]
    for k, code, fr, _, org, url, lim, _ in SOURCES:
        src = d['ev'][k]['src']
        if not any(x['c'] == code for x in src):
            src.append({'c': code, 'l': fr, 'o': org, 'n': NAT[1], 'lim': lim, 'u': url, 'ur': 0})
    sep = (',', ':') if '":"' in brut[:5000] else (', ', ': ')
    ecrire(p, t[:i] + json.dumps(d, ensure_ascii=False, separators=sep) + t[i + n:])
for k, code, fr, eng, org, url, lim, lime in SOURCES:
    for en in (0, 1):
        p = page(k, en); s = lire(p)
        if esc(url) not in s:
            bloc = '<div class="tracking"><p>%s · <a href="%s">%s</a></p><p class="fnote">%s · %s</p></div>' % (
                esc(org), esc(url), esc(eng if en else fr), 'observed data' if en else 'donnée observée', esc(lime if en else lim))
            s, m = re.subn(r'(<h2>Sources</h2>.*?)(</div></section>)', lambda g: g[1] + bloc + g[2], s, count=1, flags=re.S)
            assert m == 1, p
            s = re.sub(r'(<h2>Sources</h2><p class="fnote">)(\d+)', lambda g: g[1] + str(int(g[2]) + 1), s, count=1)
            ecrire(p, s)
    for en_fr in ((fr, eng), (lim, lime)):
        MEM[en_fr[0]] = en_fr[1]
p = EXP / 'evenement_sources.csv'
s = lire(p)
neuf = [[k, NAT[0], code, fr, org, NAT[1], lim, url, ''] for k, code, fr, _, org, url, lim, _ in SOURCES if code not in s]
if neuf:
    lignes_csv(p, lambda r: r, neuf)
p = EXP / 'sources_references.csv'
s = lire(p)
champs = s.lstrip('\ufeff').splitlines()[0].split(';')
neuf = []
for k, code, fr, _, org, url, lim, _ in SOURCES:
    if code not in s:
        v = {'code': code, 'indicateur': fr, 'organisme': org, 'source': org, 'url': url, 'nature': NAT[1], 'limite': lim, 'territoire': '', 'date_publication': ''}
        neuf.append([v.get(c, '') for c in champs])
if neuf:
    lignes_csv(p, lambda r: r, neuf)

# ---------------------------------------------------------------- 6. Mémoire de traduction et versions de cache
for k, a, b, c, e in TEXTES:
    if b and e:
        MEM[b] = e
for k, (c, f, fr, eng) in P.items():
    MEM['Réexamen du 26/12/2026 : ' + fr] = 'Re-examination of 26 December 2026: ' + eng
for d in (ETAT, DEPART, AJOUT_DEPART, CRIT):
    MEM.update(dict(d.values()))
p = R / 'traduction/memoire-en.json'
mem = json.loads(lire(p))
if any(mem['fr_en'].get(a) != b for a, b in MEM.items()):
    mem['fr_en'].update(MEM)
    p.write_bytes(json.dumps(mem, ensure_ascii=False, indent=1).encode('utf-8') + (b'\n' if p.read_bytes().endswith(b'\n') else b''))
NOMS = r'((?:explorateur-horizontal-data(?:-en)?|accueil-vivant-data(?:-en)?|corrections-finales-data|corrections-finales-lecture|atlas)\.js(?:on)?\?v=)2026\d{4}[a-z]'
for p in [*D.rglob('*.html'), *D.glob('*.js'), R / 'echanges/outils/accueil_vivant_bloc.html']:
    s = lire(p)
    if '?v=' in s:
        ecrire(p, re.sub(r"('\.js\?v=)2026\d{4}[a-z]'", r"\g<1>" + V + "'", re.sub(NOMS, r'\g<1>' + V, s)))
for (k, a), vu in touche.items():
    if not vu:
        print('texte non trouvé :', k, a)
print('ok ; point 20 :', n20)
