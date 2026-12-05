"""Passe mondiale du 5/12/2026 : relie les chiffres d'Israël, d'Australie, du Canada, du Pakistan, de Malaisie, d'Amérique latine et de Chine
à SC-146, SC-112 et SC-134. Copie de veille-2026-12-05-asie/relier_sc146.py. À lancer après integrer_monde.py --ecrire. Ajoute des signaux et contre-éléments chiffrés (les lignes automatiques d'integrer_monde.py
renvoient aux documents sans les chiffres) et les reporte dans les pages FR et EN. Aucune probabilité, aucun rang ni verdict changé. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-05-monde/relier_monde.py
"""
import html, json, os, re

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-05'
PAR = "Claude (Anthropic), passe mondiale demandée par Clément le 05/12/2026, par PR"

AJOUTS = {
    'SC-146': {
        'signals': [
            "2026-12-05 · Israël, mesuré : en 2025, les emplois de R&D de la tech (développeurs, ingénieurs) reculent pour la première fois en dix ans "
            "(environ -3 500, de 51 % à 49 % des effectifs) pendant que les emplois « produit » gagnent 15 000 postes ; au 1er semestre 2026, le taux de "
            "licenciement des éditeurs de logiciels atteint 6,6 % et 9,8 % des entreprises tech disent avoir réduit leurs embauches à cause de l'IA "
            "(environ 3 % en décembre 2025 ; déclaré). — Autorité israélienne de l'innovation (mai et août 2026 ; DOC-VEI-0342, DOC-VEI-0341)",
            "2026-12-05 · Australie, mesuré : les programmeurs et les analystes TIC sont parmi les métiers qui pèsent le plus dans la baisse des offres "
            "d'emploi depuis novembre 2022, avec des signes provisoires d'emploi plus faible chez les jeunes des métiers exposés ; des éditeurs de "
            "logiciels font produire du code par lots par des agents (entretiens). — Banque de réserve d'Australie (09/11/2026 ; DOC-VEI-0348, DOC-VEI-0349)",
            "2026-12-05 · Pakistan, mesuré : les exportations de services informatiques doublent (1,67 à 3,24 milliards de dollars, 2021 à 2025) mais "
            "la valeur médiane d'une mission freelance baisse de 41 % (106 à 63 dollars) ; les dirigeants attendent la fin de la facturation au temps "
            "passé d'ici un à trois ans. — Pakistan Business Council et CDPR (mai 2026 ; DOC-VEI-0351)",
            "2026-12-05 · Chine, déclaré : le modèle ouvert Kimi K3.1 Pro annonce 75,5 sur DeepSWE contre 74,2 pour Opus 5.5, mais 31,5 contre 65,0 "
            "sur Program Bench ; bancs choisis par le laboratoire. — Moonshot AI (02/11/2026 ; DOC-VEI-0332)",
        ],
        'counterevidence': [
            "2026-12-05 · L'emploi tech total tient encore : 424 000 salariés en Israël au 1er trimestre 2026 ; au Brésil, le ralentissement de "
            "l'emploi formel des TIC est attribué aux charges sociales, pas à l'IA ; en Australie, aucun écart notable de retour à l'emploi selon "
            "l'exposition. — Autorité israélienne de l'innovation (08/2026) ; Brasscom (05/2026) ; Banque de réserve d'Australie (09/11/2026)",
        ],
    },
    'SC-112': {
        'signals': [
            "2026-12-05 · Le premier emploi est le plus exposé dans plusieurs pays : au Canada, 36,1 % des 15-24 ans travaillent dans un métier "
            "fortement exposé à l'IA contre 21,4 % des 25-54 ans, et l'ajustement passe par l'embauche (Banque du Canada, 08/2026) ; en Australie, "
            "signes provisoires d'emploi plus faible chez les jeunes des métiers exposés (Banque de réserve, 09/11/2026) ; en Amérique latine, "
            "ralentissement des embauches junior signalé (CEPAL-CENIA, ILIA 2026). — DOC-VEI-0350, DOC-VEI-0348, DOC-VEI-0334",
        ],
        'counterevidence': [
            "2026-12-05 · En Malaisie, les pertes d'emploi des métiers exposés touchent surtout les 25-44 ans diplômés et les femmes, pas les "
            "débutants, et l'effet devient non significatif une fois pondéré par l'emploi (+3 %). — ISIS Malaisie, données PERKESO (10/06/2026 ; DOC-VEI-0352)",
        ],
    },
    'SC-134': {
        'signals': [
            "2026-12-05 · Ajustement par l'embauche mesuré hors États-Unis : en Israël, la part d'entreprises tech ayant réduit leurs embauches à "
            "cause de l'IA passe d'environ 3 % à 9,8 % en six mois, presque le double de ce qu'elles prévoyaient (déclaré) ; la Banque mondiale "
            "prévoit en Amérique latine une « double contraction » par moins d'embauches, plus de 90 % des entreprises adoptantes ne déclarant "
            "aucune perte d'emploi. — Autorité israélienne de l'innovation (08/2026) ; Banque mondiale (06/10/2026)",
        ],
        'counterevidence': [
            "2026-12-05 · En Malaisie, ce sont les licenciements décidés par l'employeur qui augmentent dans les métiers exposés (+69 % par rapport à "
            "la moyenne, avant pondération), pas seulement les embauches qui gèlent. — ISIS Malaisie (10/06/2026)",
        ],
    },
}
TITRES = {'signals': ('Signaux à surveiller', 'Signals to watch'), 'counterevidence': ('Éléments contradictoires', 'Counterevidence')}


def page(f, aj):
    if not os.path.exists(f):
        return False
    h = open(f, encoding='utf-8').read(); h0 = h
    for champ, titres in TITRES.items():
        for t in titres:
            tag = '<h3>%s</h3>' % t
            if tag not in h:
                continue
            bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in aj[champ] if html.escape(v, quote=True) not in h)
            if not bloc:
                continue
            i = h.find(tag) + len(tag)
            fin = min([x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0])
            h = h[:fin] + bloc + h[fin:]
    if h != h0:
        open(f, 'w', encoding='utf-8').write(h)
    return h != h0


def main():
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    avant = {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
    fait = []
    for sid, aj in AJOUTS.items():
        e = E[sid]
        if aj['signals'][0] in e['signals']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence (passe mondiale : Israël, Australie, Canada, Pakistan, Malaisie, Amérique latine, Chine)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': 'SC-146, SC-112 et SC-134 : chiffres d\'Israël, d\'Australie, du Canada, du Pakistan, de Malaisie, d\'Amérique latine et de Chine reliés (passe mondiale). Aucune probabilité changée.'})
        assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, aj in AJOUTS.items() for rel in ('scenarios/', 'en/scenarios/')
             if page(CAP + 'bascule-ia/dist/' + rel + sid.lower() + '.html', aj)]
    print('fait :', fait, 'pages :', pages)


if __name__ == '__main__':
    main()
