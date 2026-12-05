"""Passe Afrique du 5/12/2026 : relie les chiffres africains et l'absence de mesure (« non mesuré ») à SC-135, SC-124 et SC-116.
Copie de veille-2026-12-05-monde/relier_monde.py. À lancer après integrer_afrique.py --ecrire. Ajoute des signaux et contre-éléments chiffrés (les lignes automatiques d'integrer_monde.py
renvoient aux documents sans les chiffres) et les reporte dans les pages FR et EN. Aucune probabilité, aucun rang ni verdict changé. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-05-afrique/relier_afrique.py
"""
import html, json, os, re

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-05'
PAR = "Claude (Anthropic), passe Afrique demandée par Clément le 05/12/2026, par PR"

NM = ("2026-12-05 · Non mesuré en Afrique : aucun institut statistique ni banque centrale africains consultés ne publient de mesure de l'usage de "
      "l'IA ou de son effet sur l'emploi (HCP Maroc, INS Tunisie, ANSD Sénégal, Stats SA, Banque de réserve sud-africaine, NBS et Banque centrale du "
      "Nigeria, Bank Al-Maghrib, BCEAO) ; Afrobaromètre ne pose aucune question sur l'IA ; le premier module IA de Research ICT Africa n'est pas "
      "publié ; l'Union africaine annonce son indice de préparation pour 2027. L'usage n'est mesuré que par la télémétrie de Microsoft reprise par "
      "la Banque mondiale. L'absence de mesure est elle-même un résultat sur la fracture mondiale. — Passe Afrique de l'observatoire (05/12/2026)")
AJOUTS = {
    'SC-135': {
        'signals': [
            NM,
            "2026-12-05 · Afrique subsaharienne, mesuré : 7,2 % (Rwanda) à 23,1 % (Afrique du Sud) des 15-64 ans utilisent l'IA générative au 1er "
            "trimestre 2026, et la diffusion progresse moins vite qu'en Asie (+1,35 point contre +1,93 en Asie du Sud) ; 2,6 % des emplois à risque "
            "d'automatisation à court terme contre 14,2 % dans les pays riches ; au Mali, 1,2 % des travailleurs sont à la fois exposés et connectés. "
            "Le risque immédiat est la captation des gains par les plus instruits et les entreprises formelles. — Banque mondiale, Africa Economic Update (06/10/2026 ; DOC-VEI-0371)",
            "2026-12-05 · Externalisation menacée : plus de 40 % des tâches des centres d'appels et services informatiques africains seraient "
            "automatisables, surtout des postes juniors de jeunes et de femmes (Harambee, 18/02/2026 ; prévision) ; l'agence égyptienne ITIDA qualifie "
            "elle-même la concentration sur les centres d'appels de « strategic risk » face à l'automatisation par l'IA (appel d'offres, 06/2026). "
            "— DOC-VEI-0372, DOC-VEI-0365",
        ],
        'counterevidence': [
            "2026-12-05 · Pas encore de choc visible : l'externalisation sud-africaine crée encore 20 518 emplois en 2024, presque tous pour des jeunes "
            "(Harambee, 11/2025) ; dans la région arabe, les preuves d'effets de l'IA sur l'emploi restent « plus anecdotiques que causales » "
            "(CESAO-OIT, 21/05/2026). — DOC-VEI-0373, DOC-VEI-0363",
        ],
    },
    'SC-124': {
        'signals': [
            "2026-12-05 · Fracture du calcul mesurée : l'Afrique a 0,6 % de la capacité mondiale des centres de données pour 18 % de la population, et "
            "5 % de ses centres sont prêts pour l'IA (Banque mondiale, 06/10/2026) ; 65 % des entreprises d'IA africaines citent le cloud et le calcul, "
            "hébergés à l'étranger et payés en devises, comme premier poste de coût (GIZ-Briter, 10/2026). — DOC-VEI-0371, DOC-VEI-0374",
            NM,
        ],
        'counterevidence': [],
    },
    'SC-116': {
        'signals': [],
        'counterevidence': [
            "2026-12-05 · Au niveau de préparation actuel, le gain de PIB cumulé de l'IA en Afrique sur dix ans serait de 0,2 à 4 %, loin du scénario "
            "« pleine activation » de la BAD (1 000 milliards de dollars, 35 à 40 millions d'emplois numériques en 2035). — Banque mondiale (06/10/2026 ; DOC-VEI-0371)",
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
        if (aj['signals'] or aj['counterevidence'])[0] in e['signals'] + e['counterevidence']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence (passe Afrique : chiffres et absence de mesure)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': 'SC-135, SC-124 et SC-116 : chiffres africains et absence de mesure publique de l\'IA en Afrique reliés (passe Afrique). Aucune probabilité changée.'})
        assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, aj in AJOUTS.items() for rel in ('scenarios/', 'en/scenarios/')
             if page(CAP + 'bascule-ia/dist/' + rel + sid.lower() + '.html', aj)]
    print('fait :', fait, 'pages :', pages)


if __name__ == '__main__':
    main()
