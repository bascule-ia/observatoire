"""SC-137 : précise que la pratique n'est pas « permise » (Code du travail, RGPD), à la demande de Clément du 4 décembre 2026.

Clément : « je n'ai pas envie d'être celui qui dit : vous avez le droit » ; option choisie : garder la page en ligne, corrigée.
L'ancienne formulation du signal est gardée dans `changes`. Idempotent.
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
PAR = "Claude (Anthropic), précision demandée par Clément le 04/12/2026, par PR"
ANCIEN = ("2026-12-04 · Périmètre de l'interdit : selon la Commission, l'interdiction de l'article 5 §1 f ne vise que l'inférence fondée sur "
          "des données biométriques ; l'inférence d'émotions à partir d'un texte écrit n'en relève pas. — Lignes directrices sur les pratiques "
          "d'IA interdites (4 février 2025)")
NOUVEAU = ANCIEN + (" Elle n'est pas permise pour autant : en France, aucune information personnelle sur un candidat ou un salarié ne peut être "
                    "collectée par un dispositif qui ne lui a pas été annoncé (Code du travail, L1221-9 et L1222-4), et le RGPD impose loyauté "
                    "et transparence. Le risque porte sur l'effectivité du contrôle, pas sur un vide juridique.")
NOTE_AJOUT = (" Cette hypothèse décrit un risque ; elle ne dit pas que la pratique serait permise : le Code du travail (L1221-9, L1222-4) "
              "et le RGPD interdisent déjà une collecte cachée.")


def main():
    data = json.load(open(P, encoding='utf-8'))
    e = next(x for x in data['entries'] if x['id'] == 'SC-137')
    if NOUVEAU in e['signals']:
        print('déjà fait'); return
    e['signals'][e['signals'].index(ANCIEN)] = NOUVEAU
    e['note'] += NOTE_AJOUT
    e['secondary_sources'].append({'url': 'https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072050/LEGISCTA000006189415/',
                                   'author': 'République française (Légifrance)',
                                   'title': "Code du travail, articles L1221-6 à L1221-9 (recrutement) et L1222-4 (salariés)",
                                   'date': 'en vigueur', 'reading': 'a_relire', 'consulted': '2026-12-04',
                                   'note': "Collecte d'informations par un dispositif non annoncé interdite ; texte de L1221-9 lu sur une base juridique secondaire."})
    e['changes'].append({'date': '2026-12-04', 'by': PAR,
                         'what': 'signals, note, secondary_sources (cadre légal hors règlement sur l\'IA). Formulation précédente du signal : ' + ANCIEN})
    data['changelog'].append({'date': '2026-12-04', 'version': data.get('schema_version'), 'by': PAR,
                              'summary': "SC-137 : précision que la pratique décrite n'est pas permise (Code du travail L1221-9 et L1222-4, RGPD) ; "
                                         "le risque porte sur l'effectivité du contrôle. Formulation précédente gardée dans l'historique de l'entrée."})
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('SC-137 précisé')


if __name__ == '__main__':
    main()
