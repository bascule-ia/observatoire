"""Applique la vérification des titulaires d'Opus pro (bloc A3, 29/11) et le constat A1 sur EVT-VAL-C1.

Lit entrants/opus-pro-20261129/BASCULE-OPUS-A3-2026-11-29/PROPOSITION-PAR-LIGNE-427.csv et écrit dans
dist/corrections-finales-data.js :
- titulaires_retires : nom affiché après correction (chaîne vide = rôle seul) pour chaque ligne dont un nom change ;
- titulaires_mentions : la mention de vérification datée qui remplace « vérifiée le 2026-11-27 ».
Aucun nom n'est ajouté : les successeurs proposés restent des propositions. Rejouable.
Usage, depuis bascule-ia/ : python -B echanges/outils/titulaires_opus.py
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOT = ROOT / 'echanges/entrants/opus-pro-20261129'
A3 = LOT / 'BASCULE-OPUS-A3-2026-11-29/PROPOSITION-PAR-LIGNE-427.csv'
DATA = ROOT / 'dist/corrections-finales-data.js'
ROLE = 'titulaire non vérifié'
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']


def date_fr(s):
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})', s) or re.search(r'(\d{2})/(\d{2})/(\d{4})', s)
    if not m:
        return None
    y, mo, d = (m.group(1), m.group(2), m.group(3)) if len(m.group(1)) == 4 else (m.group(3), m.group(2), m.group(1))
    return f'{int(d)} {MOIS[int(mo) - 1]} {y}'


def personnes(prop):
    out = []
    for part in prop.split(' ; '):
        if '→' in part:
            nom, verdict = [x.strip() for x in part.split('→', 1)]
            out.append([nom, verdict])
        elif out:
            out[-1][1] += ' ; ' + part.strip()
    return out


def main():
    t = DATA.read_text(encoding='utf-8')
    i = t.index('{')
    d, fin = json.JSONDecoder().raw_decode(t[i:])
    ret = d['titulaires_retires']
    ment = {}
    nouveaux = 0
    for r in csv.DictReader(open(A3, encoding='utf-8'), delimiter=';'):
        cle = r['événement'] + '|' + r['acteur']
        avant, ps = r['nom affiché (avant)'], personnes(r['proposition par personne (après)'])
        dates = [x for x in (date_fr(s) for s in r['sources (date)'].split(' ; ')) if x]
        quand = dates[0] if dates else ''
        apres, change, site, passe = avant, False, False, False
        for nom, v in ps:
            if nom not in apres:
                continue
            if v.startswith('rôle seul'):
                apres, change = apres.replace(nom, ROLE), True
            elif 'au passé' in v:
                apres, change, passe = apres.replace(nom, nom + (' (fonction exercée au ' + quand + ')' if quand else ' (fonction exercée à la date de la source)'), 1), True, True
            elif 'pour la direction' in v:
                apres = apres.replace('président du GIP, ', 'présidence du GIP : ' + ROLE + ' ; ')
                change = True
            elif 'mention de la source' in v:
                site = True
        if all(v.startswith('rôle seul') for _, v in ps):
            apres = ''
        if change:
            ret[cle] = apres
            nouveaux += 1
        if apres == '':
            continue
        if site:
            ment[cle] = 'Nom et fonction retrouvés sur le site de l’organisation' + (' (page du ' + quand + ')' if quand else '') + ', vérifié le 29 novembre 2026 ; ce n’est pas une source officielle.'
        elif passe:
            ment[cle] = 'Fonction exercée à la date indiquée, selon une source officielle ; vérifié le 29 novembre 2026.'
        else:
            ment[cle] = 'En fonction selon une source officielle' + (' du ' + quand if quand else '') + ' ; vérifié le 29 novembre 2026.'
    # Successeur attesté au compte rendu du Conseil des ministres (bloc A3, nom conservé) : texte réécrit sans le nom retiré.
    if 'EVT-POU-D1|ACT-MIN-MEAE' in ret:
        ret['EVT-POU-D1|ACT-MIN-MEAE'] = 'Jean-Noël Barrot (ministre) ; ambassadeur pour le numérique et l’IA : Adrien Abecassis (nommé au Conseil des ministres du 24 août 2026)'
    # Constat A1 (T1) : liste de parlementaires sans nom retrouvé dans la pièce locale citée.
    ret.setdefault('EVT-VAL-C1|ACT-PARL-VAL-AUTEURS', '')
    d['titulaires_retires'] = ret
    d['titulaires_mentions'] = ment
    d['titulaires_mentions_source'] = 'Opus pro, bloc A3 du 29 novembre 2026 (172 personnes, source officielle datée la plus récente) ; non indépendant. Successeurs proposés non ajoutés.'
    DATA.write_text(t[:i] + json.dumps(d, ensure_ascii=False) + t[i + fin:], encoding='utf-8')
    print(len(ret), 'lignes corrigées au total ;', nouveaux, 'par le bloc A3 ;', len(ment), 'mentions')


if __name__ == '__main__':
    main()
