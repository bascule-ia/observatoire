"""Chasse Chine et Asie du 5/12/2026 : relie les chiffres asiatiques à SC-146 « La bascule du code de 2026 » et à SC-112 (premier emploi).
À lancer après integrer_asie.py --ecrire. Ajoute des signaux et contre-éléments chiffrés (les lignes automatiques d'integrer_asie.py
renvoient aux documents sans les chiffres) et les reporte dans les pages FR et EN. Aucune probabilité, aucun rang ni verdict changé. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-05-asie/relier_sc146.py
"""
import html, json, os, re

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-05'
PAR = "Claude (Anthropic), chasse Chine et Asie demandée par Clément le 05/12/2026, par PR"

AJOUTS = {
    'SC-146': {
        'signals': [
            "2026-12-05 · Chine, mesuré par enquête (2 109 réponses) : la part des suggestions de code d'IA acceptées par les développeurs passe de "
            "26,81 % en 2023 à 42,61 % en 2025 (40,67 % pour le code versé au dépôt) ; les entreprises où plus de 90 % des développeurs utilisent "
            "l'IA passent de 5,71 % à 27,65 % en un an. Taux d'acceptation, pas part du code écrit ; données 2025. — CAICT, rapport AI4SE 2026 (mars 2026 ; DOC-VEI-0304)",
            "2026-12-05 · Chine, politique d'État : le plan « IA+logiciel » du ministère de l'Industrie (2/09/2026) fait des agents capables de "
            "développer un projet entier une priorité, avec des outils de programmation par IA dans 20 000 entreprises logicielles en 2028, et "
            "demande d'évaluer l'impact sur l'emploi des développeurs. Objectif, pas mesure. — MIIT (DOC-VEI-0305)",
            "2026-12-05 · Corée, mesuré : entre juin 2022 et juin 2026, l'emploi des 15-29 ans baisse de 285 000, dont 94 % dans les branches très "
            "exposées à l'IA ; la programmation informatique perd 16,6 % de ses jeunes salariés pendant que l'emploi des 50-59 ans y progresse. "
            "— Banque de Corée, note 2026-19 (18/08/2026 ; DOC-VEI-0315)",
            "2026-12-05 · Inde, déclaré par la fédération du secteur : « Automation is decoupling revenue growth from headcount expansion » ; l'IA "
            "comprime les postes débutants et la maintenance applicative, ajustement attendu sur 12 à 18 mois. — NASSCOM (04/11/2026 ; DOC-VEI-0319)",
        ],
        'counterevidence': [
            "2026-12-05 · Pas de rupture dans les statistiques chinoises : l'emploi dans le logiciel et les services informatiques a « nettement "
            "augmenté » en 2026 (non chiffré) et le chômage urbain reste stable (5,2 % en moyenne sur trois trimestres, 5,1 % en octobre). "
            "— Bureau national des statistiques de Chine (20/10 et 16/11/2026 ; DOC-VEI-0310, DOC-VEI-0309)",
            "2026-12-05 · Inde : les effectifs des entreprises technologiques progressent encore de 1,3 % sur le trimestre juillet-septembre 2026, "
            "après 0,7 % (chiffres publiés par les entreprises). — NASSCOM, revue trimestrielle (04/12/2026 ; DOC-VEI-0320)",
            "2026-12-05 · Causalité non établie : la Banque de Corée écrit que ces régularités « do not establish that AI caused » la baisse ; l'IA "
            "accélérerait des changements de recrutement déjà en cours. Tencent déclare 50 % du nouveau code généré par IA mais un gain global de R&D "
            "de 20 % : écrire le code n'est pas le seul goulet. — Banque de Corée (18/08/2026) ; Tencent Cloud / Omdia (20/05/2026, déclaré)",
        ],
    },
    'SC-112': {
        'signals': [
            "2026-12-05 · Corée, mesuré : l'emploi des 15-29 ans baisse de 285 000 entre juin 2022 et juin 2026, dont 94 % dans les branches très "
            "exposées à l'IA (programmation -16,6 %, services d'information -31,4 %), tandis que l'emploi des 50-59 ans y progresse ; baisse plus "
            "forte là où l'IA automatise que là où elle assiste. Causalité non établie selon les auteurs. — Banque de Corée (18/08/2026 ; DOC-VEI-0315)",
        ],
        'counterevidence': [
            "2026-12-05 · Chine : la hausse estivale du chômage des 16-24 ans a été plus faible qu'en 2025 et l'emploi logiciel augmente nettement "
            "(niveau non publié dans la note) ; une revue de l'université de Pékin conclut que les études chinoises trouvent une hausse nette de la "
            "demande d'embauche liée à l'IA, avec des exigences relevées plutôt qu'un gel. — BNS (20/10/2026) ; Université de Pékin (03/08/2026)",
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
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence (chiffres asiatiques : Chine, Corée, Inde)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': 'SC-146 et SC-112 : chiffres de Chine (CAICT, MIIT, BNS), Corée (Banque de Corée) et Inde (NASSCOM) reliés. Aucune probabilité changée.'})
        assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, aj in AJOUTS.items() for rel in ('scenarios/', 'en/scenarios/')
             if page(CAP + 'bascule-ia/dist/' + rel + sid.lower() + '.html', aj)]
    print('fait :', fait, 'pages :', pages)


if __name__ == '__main__':
    main()
