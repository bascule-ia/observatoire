"""Applique le rechiffrage des 45 estimations en réexamen (décision de Clément du 4 décembre 2026, 3 h 24).

Lit echanges/retours/2026-12-04-rechiffrage-45/propositions.json (chiffres proposés par un modèle d’IA à partir des pièces
relues par Opus pro les 29/11 ; même système, non indépendant) et écrit dans dist/corrections-finales-data.js :
- rechiffrage : nouvelle estimation par événement (fourchette absente = estimation inchangée après réexamen) ;
- seuils_rechiffres : estimations par seuil corrigées ;
- seuils_libelles : libellés d'issues corrigés (EVT-ORG-A2, intervalles fermés, même décision de Clément, 3 h 24) ;
- reexamen vidé : les 45 estimations ont été réexaminées.
Les données brutes ne changent pas ; l'ancien chiffre reste dans l'historique affiché. Rejouable.
Usage, depuis bascule-ia/ : python -B echanges/outils/rechiffrage_45.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'dist/corrections-finales-data.js'
PROP = ROOT / 'echanges/retours/2026-12-04-rechiffrage-45/propositions.json'
SEUILS = {'EVP-PJ3-B1': {'30 ou plus': [45, 30, 60], '50 ou plus': [20, 10, 35], '100 ou plus': [5, 2, 12]}}
LIBELLES = {'EVT-ORG-A2': {'Écart entre 36 et 44 points': 'Écart de plus de 35 et de moins de 45 points'}}
NOTE_ORG_A2 = 'Les trois issues couvrent désormais tous les cas : 45 points ou plus, plus de 35 et moins de 45 points, 35 points ou moins (intervalles fermés le 4 décembre 2026 sur décision de Clément, sans transfert d’estimation). Niveau de 2025 : environ 43 points.'


def main():
    t = DATA.read_text(encoding='utf-8')
    i = t.index('{')
    d, fin = json.JSONDecoder().raw_decode(t[i:])
    p = json.loads(PROP.read_text(encoding='utf-8'))
    d['rechiffrage'] = {k: {'centrale': v['centrale'], 'fourchette': v['fourchette'], 'raison': v['raison']} for k, v in p.items()}
    d['rechiffrage_date'] = '2026-12-04'
    d['rechiffrage_source'] = 'Réexamen sur pièces : chiffres proposés par un modèle d’IA à partir des pièces relues par Opus pro (29/11), validés par Clément le 4 décembre 2026 ; même système, non indépendant ; jugements, pas des mesures.'
    d['seuils_rechiffres'] = SEUILS
    d['seuils_libelles'] = LIBELLES
    d['notes']['EVT-ORG-A2'] = [NOTE_ORG_A2]
    d['reexamen'] = [x for x in d.get('reexamen', []) if x not in p]
    DATA.write_text(t[:i] + json.dumps(d, ensure_ascii=False) + t[i + fin:], encoding='utf-8')
    # Export publié à côté de la référence V13 (inchangée) : les téléchargements disent le chiffre affiché.
    obs = json.loads((ROOT / 'dist/exports-v13/observatoire.json').read_text(encoding='utf-8'))['evenements']
    lignes = ['evenement;date;ancienne_centrale_pct;centrale_pct;basse_pct;haute_pct;ancienne_fourchette;motif;source']
    for k, v in p.items():
        if not v['fourchette']:
            continue
        a = obs[k].get('estimation_actuelle') or {}
        lignes.append(';'.join(str(x).replace(';', ',') for x in (k, '2026-12-04', a.get('centrale_pct'), v['centrale'], v['fourchette'][0], v['fourchette'][1],
                                                                       ' à '.join(map(str, a.get('fourchette_de_jugement_pct') or [])), v['raison'], d['rechiffrage_source'])))
    for k, s in SEUILS.items():
        for lib, (c, lo, hi) in s.items():
            lignes.append(';'.join(map(str, (k + ' · ' + lib, '2026-12-04', '', c, lo, hi, '', 'estimation par seuil réexaminée', d['rechiffrage_source']))))
    (ROOT / 'dist/exports-v13/estimations_reexaminees.csv').write_text('\n'.join(lignes) + '\n', encoding='utf-8')
    print(sum(1 for v in p.values() if v['fourchette']), 'chiffres changés ;', len(p), 'réexaminés ;', len(d['reexamen']), 'encore en réexamen')


if __name__ == '__main__':
    main()
