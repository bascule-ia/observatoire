"""Intègre au référentiel les fiches bancaires préparées par Dot le 3 décembre 2026 (lot kerbl-2026-12-03),
d'après Stefan Kerbl, « Good AI – bad for banks? » (OeNB, Financial Stability Report 50, 2025, § 3.1 à 3.4).

Les anciens repères SC-137 à SC-140 du lot désignent déjà d'autres fiches : renumérotation au premier numéro libre.
- § 3.1 confiance bancaire -> SC-143 ; § 3.2 choc du crédit -> SC-144 ; § 3.3 choc de gouvernance -> SC-145 (fiches distinctes).
- § 3.4 « hiver de l'IA » : même mécanisme que SC-114 (déception sur les gains, correction des valorisations) ; pas de
  nouvelle fiche, l'article devient source secondaire et signal de SC-114.
Hypothèses conditionnelles de l'auteur : ni probabilité ni échéance prédite. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/kerbl-2026-12-04-integration/ajouter_kerbl.py
"""
import copy
import json
import os

ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
CAP = os.path.abspath(ICI + '../../../..') + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
DATE = '2026-12-04'
PAR = "Claude (Anthropic), fiches bancaires de Dot (GPT) du 03/12/2026 renumérotées, par PR"
NUM = {'SC-137': 'SC-143', 'SC-138': 'SC-144', 'SC-139': 'SC-145'}
AMPLEUR = {'SC-143': 2, 'SC-144': 3, 'SC-145': 3}
OEnB = "https://www.oenb.at/dam/jcr%3Ab5f7c75b-c6f5-464f-a0b8-c1ea05394cc6/FSR-50_Good-AI-bad-for-banks.pdf"


def main():
    data = json.load(open(P, encoding='utf-8'))
    ids = {e['id'] for e in data['entries']}
    src = json.load(open(ICI + '../kerbl-2026-12-03/fiches-source.json', encoding='utf-8'))
    nouveaux = []
    for f in src:
        if f['id'] not in NUM:
            continue
        nid = NUM[f['id']]
        if nid in ids:
            continue
        e = copy.deepcopy(f)
        frere = [NUM[x] for x in NUM if x != f['id']]
        e.update(id=nid, status='audited_first_pass', rank=None, probability=None)
        e['note'] = (e['note'] + " Variante d'un même article (avec " + ', '.join(frere) + " et SC-114, « hiver de l'IA ») : "
                     "ni étapes successives ni confirmations indépendantes. Distincte de SC-108 (agents comparateurs qui déplacent les dépôts).")
        e['tracking'] = [{'date': DATE, 'verdict': 'non_mesurable',
                          'observation': "Scénario conditionnel de l'auteur ; aucune mesure de réalisation. Le signal proposé n'est pas une observation.",
                          'cap_indicator': None, 'source': None}]
        e['links'] = {'cap_indicators': [], 'functions': ['f-finance-et-comptabilite', 'f-direction'], 'blind_spots': []}
        e['added'] = {'date': DATE, 'by': PAR, 'prepared': '2026-12-03, Dot (GPT), ancien repère ' + f['id']}
        e['changes'] = [{'date': DATE, 'by': PAR, 'summary': 'Ancien repère %s du lot de Dot, renuméroté %s (numéro déjà attribué).' % (f['id'], nid)}]
        e['audit'] = {'date': DATE, 'by': PAR, 'level': 'premier_passage',
                      'criteria': {'source': 2, 'ampleur': AMPLEUR[nid], 'proximite': 1.0, 'concordance': 1.5},
                      'ranking_value': None, 'polarity': 'neg',
                      'note': "Banque centrale (OeNB), article de stabilité financière ; scénario illustratif, non chiffré ni daté."}
        nouveaux.append(e)
    # § 3.4 -> SC-114
    sc114 = next(e for e in data['entries'] if e['id'] == 'SC-114')
    url = OEnB + '#page=9'
    fait114 = any(s.get('url') == url for s in sc114.get('secondary_sources') or [])
    if not fait114:
        f140 = next(f for f in src if f['id'] == 'SC-140')
        sc114.setdefault('secondary_sources', []).append({
            'url': url, 'author': 'Stefan Kerbl (Oesterreichische Nationalbank)',
            'title': 'Good AI – bad for banks? · Financial Stability Report 50, § 3.4 (« AI winter »)', 'date': '2025-11',
            'reading': 'primaire', 'consulted': '2026-12-03',
            'note': "Fiche préparée par Dot le 3/12/2026 (ancien repère SC-140), rattachée ici le 4/12/2026 : même mécanisme que ce scénario, "
                    "vu depuis les banques. " + f140['note']})
        sc114['signals'] = (sc114.get('signals') or []) + [
            DATE + " · Vu par une banque centrale : si les gains ou les bénéfices déçoivent, la correction des valorisations touche les détenteurs "
            "de titres et, indirectement, le patrimoine et la consommation des ménages ; l'auteur ne donne ni probabilité ni ampleur. — "
            "S. Kerbl, OeNB, Financial Stability Report 50 (2025), § 3.4"]
    if not nouveaux and fait114:
        print('déjà fait'); return
    data['entries'].extend(nouveaux)
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR,
        'summary': ("Fiches bancaires de Dot (3/12/2026, d'après S. Kerbl, OeNB, FSR 50) : SC-143 « IA modérée : choc de confiance bancaire », "
                    "SC-144 « IA puissante et rapide : choc du crédit », SC-145 « IA générale ou superintelligence : choc de gouvernance » "
                    "(anciens repères SC-137 à SC-139, déjà attribués) ; la variante « hiver de l'IA » (ancien SC-140) rejoint SC-114 comme "
                    "source et signal. Aucune probabilité ni échéance.")})
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('ajouté :', [e['id'] for e in nouveaux], '; SC-114 enrichi' if not fait114 else '')


if __name__ == '__main__':
    main()
