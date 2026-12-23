#!/usr/bin/env python3
"""Prépare le paquet envoyé à https://huggingface.co/datasets/bascule-ia/observatoire (voir .github/workflows/hugging-face.yml).

Copie les fichiers de référence sans changer une valeur, et ajoute :
- data/scenarios-*.json : les scénarios SC-152 et suivants, avec leurs sources ;
- data/scenarios_actifs.csv : une ligne par scénario actif, pour l'aperçu des tables ;
- des guillemets autour des textes qui contiennent un « ; » dans deux tables (la dernière cellule débordait et l'aperçu refusait le fichier).

Sans dépendance. Usage : python3 -B hugging-face/preparer.py <dossier du paquet>"""
import csv
import json
import re
import shutil
import sys
from html import unescape
from pathlib import Path

R = Path(__file__).resolve().parents[1]
EXPORTS, DONNEES = R / 'dist/exports-v13', R / 'dist/data'
# Colonne (à partir de 0) dont le texte contient un « ; » non protégé dans la table d'origine.
DEBORDE = {'DICTIONNAIRE-DES-CHAMPS.csv': 1, 'estimations_reexaminees.csv': 8}


def ecrire(chemin, lignes):
    with chemin.open('w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\n').writerows(lignes)


def copier_table(source, cible):
    with source.open(encoding='utf-8-sig', newline='') as f:
        lignes = list(csv.reader(f, delimiter=';'))
    n = len(lignes[0])
    if all(len(l) == n for l in lignes):
        shutil.copy(source, cible)
        return
    c = DEBORDE.get(source.name)
    if c is None:
        raise SystemExit(f'{source.name} : des lignes n’ont pas {n} colonnes, l’aperçu refuserait la table.')
    for i, l in enumerate(lignes):
        trop = len(l) - n
        if trop > 0:
            lignes[i] = l[:c] + [';'.join(l[c:c + trop + 1])] + l[c + trop + 1:]
        elif trop < 0:
            raise SystemExit(f'{source.name}, ligne {i + 1} : colonnes manquantes.')
    ecrire(cible, lignes)


def scenarios(paquet):
    registre = json.loads((DONNEES / 'scenarios-actifs.json').read_text(encoding='utf-8'))
    fiches = {}
    for nom in sorted({s['source'] for s in registre['active']}):
        source = R / 'dist' / nom.lstrip('/')
        contenu = json.loads(source.read_text(encoding='utf-8'))
        evenements = {e['id']: e for e in contenu.get('events', [])}  # dossiers du 12/12 : l'estimation est sur l'événement
        for e in contenu['entries']:
            fiches[e['id']] = {'observatory_estimate': evenements.get(e.get('event_id'), {}).get('observatory_estimate'), **e}
        if source.name != 'scenarios.json':  # SC-001 à SC-151 : scenarios-top100.json, déjà dans le paquet
            shutil.copy(source, paquet / source.name)
    shutil.copy(DONNEES / 'scenarios-actifs.json', paquet)
    lignes = [['scenario', 'theme', 'titre', 'titre_en', 'statut', 'horizon', 'evenement_suivi', 'estimations', 'type_d_estimation', 'page', 'fichier']]
    for s in registre['active']:
        e = fiches[s['id']]
        est = e.get('observatory_estimate') or {}
        proba = e.get('probability') if isinstance(e.get('probability'), dict) else {}
        horizons = proba.get('event_by_horizon') or est.get('event_by_horizon') or ({est['by']: est['probability']} if 'by' in est else {})
        evenement = est.get('event') or e.get('event_proposed') or ''
        fichier = 'scenarios-top100.json' if s['source'].endswith('/scenarios.json') else Path(s['source']).name
        horizon = e.get('horizon_exploratoire') or e.get('horizon') or ''
        if isinstance(horizon, dict):
            horizon = horizon.get('as_stated') or ''
        titre_en, page_en = e.get('title_en') or '', R / ('dist/en' + s['page'] + '.html')
        if not titre_en and s['page'].startswith('/scenarios/') and page_en.exists():
            titre_en = unescape(re.search(r'<h1[^>]*>(.*?)</h1>', page_en.read_text(encoding='utf-8'), re.S)[1])
        lignes.append([s['id'], s['theme'], s['title'], titre_en, e.get('status') or '', horizon, evenement,
                       json.dumps(horizons, ensure_ascii=False) if horizons else '',
                       'jugement de Claude (modèle d’IA), révisable, non calibré' if horizons else '',
                       'https://bascule-ia.org' + s['page'], fichier])
    ecrire(paquet / 'scenarios_actifs.csv', lignes)
    return len(lignes) - 1


def main():
    paquet = Path(sys.argv[1])
    data = paquet / 'data'
    data.mkdir(parents=True, exist_ok=True)
    lisezmoi = R / 'hugging-face/README.md'
    shutil.copy(lisezmoi, paquet)
    for f in sorted(EXPORTS.glob('*.csv')):
        copier_table(f, data / f.name)
    for f in [*EXPORTS.glob('*.md'), EXPORTS / 'observatoire.json', R / 'referentiel/scenarios-top100.json']:
        shutil.copy(f, data)
    n = scenarios(data)
    absents = [f for f in re.findall(r'data_files: "([^"]+)"', lisezmoi.read_text(encoding='utf-8')) if not (paquet / f).exists()]
    if absents:
        raise SystemExit('Tables déclarées dans README.md mais absentes : ' + ', '.join(absents))
    print(f'{len(list(data.iterdir()))} fichiers, {n} scénarios actifs.')


if __name__ == '__main__':
    main()
