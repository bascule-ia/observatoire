"""SC-137 : vérification des textes de loi à la source, à la demande de Clément du 4 décembre 2026
(« que je ne sois pas en train de raconter n'importe quoi »). Idempotent.

Lu le 4/12/2026 :
- Code du travail L1221-6, L1221-8, L1221-9, L1222-2, L1222-3, L1222-4, L2312-38 sur le Code du travail numérique
  (ministère du Travail ; Légifrance refuse la lecture automatique) : textes conformes à ce qui était cité.
- RGPD art. 5 (licéité, loyauté, transparence) sur le site de la CNIL ; art. 13 et 14 (information) présents.
- Règlement IA : art. 5 §1 f, art. 3 (39) et (34), art. 99 §3, art. 113 consolidé (omnibus) sur le service d'assistance
  de la Commission ; lignes directrices C(2025) 5052 du 29 juillet 2025, points 5, 250-251, 265.
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
S = CAP + 'docs/pro/bascule-ia/evaluation/sources.json'
PAR = "Claude (Anthropic), vérification des textes demandée par Clément le 04/12/2026, par PR"
GL = ('https://ai-act-service-desk.ec.europa.eu/sites/default/files/2025-08/guidelines_on_prohibited_artificial_intelligence_practices_'
      'established_by_regulation_eu_20241689_ai_act_english_ied3r5nwo50xggpcfmwckm3nuc_112367-1.PDF')

ANCIEN_DEBUT = ("2026-12-04 · Périmètre de l'interdit : selon la Commission, l'interdiction de l'article 5 §1 f ne vise que l'inférence fondée sur "
                "des données biométriques ; l'inférence d'émotions à partir d'un texte écrit n'en relève pas. — Lignes directrices sur les pratiques "
                "d'IA interdites (4 février 2025)")
NOUVEAU_SIGNAL = (
    "2026-12-04 · Périmètre de l'interdit : l'article 5 §1 f interdit l'inférence des émotions au travail et à l'école ; selon la Commission, "
    "il ne vise que les systèmes de reconnaissance des émotions, définis comme fondés sur des données biométriques (article 3, point 39). "
    "Visage, voix, gestes et même rythme de frappe au clavier en relèvent ; un texte écrit, non. Analyser la voix d'un entretien est donc "
    "interdit ; analyser sa transcription écrite échappe à cet interdit précis. — Lignes directrices de la Commission C(2025) 5052 du "
    "29 juillet 2025, points 250-251 et 265 (non contraignantes : seule la Cour de justice tranche)"
    ". L'analyse cachée d'une transcription n'est pas permise pour autant : en France, aucune information personnelle sur un candidat ou un salarié ne peut être collectée "
    "par un dispositif qui ne lui a pas été annoncé (Code du travail, L1221-9 et L1222-4) ; il doit être informé à l'avance des méthodes "
    "de recrutement ou d'évaluation utilisées (L1221-8, L1222-3), le comité social et économique aussi (L2312-38), et le RGPD impose "
    "loyauté et transparence (article 5). Le risque porte sur l'effectivité du contrôle, pas sur un vide juridique.")
ANCIEN_CONTRE = "obligations reportées au 2 décembre 2027 (omnibus numérique, règlement (UE) 2026/1744, selon des sources secondaires)"
NOUVEAU_CONTRE = ("obligations reportées au 2 décembre 2027 (omnibus numérique, règlement (UE) 2026/1744 ; date lue dans l'article 113 "
                  "consolidé publié par la Commission)")


def maj_sources_json():
    t = open(S, encoding='utf-8').read()
    a = ("lignes directrices de la Commission sur les pratiques interdites (4 février 2025)\", \"url\": \"https://eur-lex.europa.eu/eli/reg/2024/1689/oj\", "
         "\"scope\": \"Texte officiel ; lignes directrices lues à travers des résumés juridiques, à relire dans le document\"")
    b = ("lignes directrices de la Commission sur les pratiques interdites (C(2025) 5052, 29 juillet 2025)\", \"url\": \"https://eur-lex.europa.eu/eli/reg/2024/1689/oj\", "
         "\"scope\": \"Articles et lignes directrices (points 250-251, 265) lus à la source le 04/12/2026 ; Code du travail L1221-6 à L1221-9, L1222-2 à L1222-4, L2312-38 et RGPD art. 5 relus le même jour\"")
    if a in t:
        open(S, 'w', encoding='utf-8').write(t.replace(a, b, 1))


def main():
    maj_sources_json()
    data = json.load(open(P, encoding='utf-8'))
    e = next(x for x in data['entries'] if x['id'] == 'SC-137')
    if NOUVEAU_SIGNAL in e['signals']:
        print('déjà fait'); return
    i = next(k for k, s in enumerate(e['signals']) if s.startswith(ANCIEN_DEBUT))
    ancien = e['signals'][i]
    e['signals'][i] = NOUVEAU_SIGNAL
    e['counterevidence'] = [c.replace(ANCIEN_CONTRE, NOUVEAU_CONTRE) for c in e['counterevidence']]
    for s in e['secondary_sources']:
        if s['url'] == GL:
            s.update(date='2025-07-29', reading='primaire',
                     title=s['title'] + ' — C(2025) 5052 final, 29 juillet 2025',
                     note="Interprétation non contraignante (point 5). Lu dans le document le 04/12/2026 : seule l'inférence sur données "
                          "biométriques est visée (point 250) ; le rythme de frappe en est, le texte écrit non (point 251) ; "
                          "hors interdit, le droit des données reste applicable (point 266).")
        elif 'legifrance' in (s['url'] or ''):
            s.update(reading='primaire',
                     title="Code du travail, articles L1221-6, L1221-8, L1221-9 (candidats), L1222-2 à L1222-4 (salariés), L2312-38 (CSE)",
                     note="Textes lus le 04/12/2026 sur le Code du travail numérique du ministère du Travail (code.travail.gouv.fr), "
                          "Légifrance refusant la lecture automatique. Collecte par un dispositif non annoncé interdite ; "
                          "information préalable des personnes et du CSE sur les méthodes de recrutement et d'évaluation.")
    e['secondary_sources'].append({'url': 'https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113',
                                   'author': 'Commission européenne (service d\'assistance sur le règlement IA)',
                                   'title': "Règlement (UE) 2024/1689, article 113 consolidé après l'omnibus numérique : annexe III applicable au 2 décembre 2027",
                                   'date': 'en vigueur', 'reading': 'primaire', 'consulted': '2026-12-04',
                                   'note': "Version consolidée publiée par la Commission ; le Journal officiel (EUR-Lex) n'a pas pu être lu automatiquement."})
    e['changes'].append({'date': '2026-12-04', 'by': PAR,
                         'what': 'signals, counterevidence, secondary_sources (textes relus à la source). Formulation précédente du signal : ' + ancien})
    data['changelog'].append({'date': '2026-12-04', 'version': data.get('schema_version'), 'by': PAR,
                              'summary': "SC-137 : textes de loi relus à la source (Code du travail, RGPD, règlement IA, lignes directrices du "
                                         "29 juillet 2025). Rien d'infirmé ; précisions : le rythme de frappe compte comme biométrique, "
                                         "information préalable du CSE (L2312-38), report du haut risque lu dans l'article 113 consolidé."})
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('SC-137 vérifié')


if __name__ == '__main__':
    main()
