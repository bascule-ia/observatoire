#!/usr/bin/env python3
"""Refuse de publier sans accord un lot qui change une probabilité ou ajoute un scénario.

Usage : python3 -B echanges/outils/verifier_lot.py [base] [lot]   (par défaut origin/main HEAD)
Filet de sécurité, pas une preuve : la règle de VEILLE.md reste celle qui compte.
"""
import collections, json, re, subprocess, sys

base, lot = (sys.argv[1:] + ['origin/main', 'HEAD'][len(sys.argv) - 1:])[:2]
PROB = re.compile(r'probab|estim|by_horizon', re.I)


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8').stdout


def releve(ref, chemin):
    """(valeurs chiffrées de probabilité, identifiants de scénarios) d'un fichier à une version donnée."""
    valeurs, scenarios = collections.Counter(), set()
    texte = git('show', f'{ref}:{chemin}')
    if not texte:
        return valeurs, scenarios
    if chemin.endswith('.js'):
        texte = texte[texte.index('=') + 1:].strip().rstrip(';')

    def parcourir(o, cles, qui):
        if isinstance(o, dict):
            qui = str(o.get('id') or o.get('evenement') or qui)
            if re.fullmatch(r'SC-\d{3}', qui):
                scenarios.add(qui)
            for k, v in o.items():
                parcourir(v, cles + (k,), qui)
        elif isinstance(o, list):
            for v in o:
                parcourir(v, cles, qui)
        elif isinstance(o, (int, float)) and not isinstance(o, bool) and any(PROB.search(k) for k in cles):
            valeurs[(qui, cles[-1], o)] += 1

    parcourir(json.loads(texte), (), '')
    return valeurs, scenarios


fichiers = git('diff', '--name-only', f'{base}...{lot}').split()
depart = git('merge-base', base, lot).strip()
avant, apres = collections.Counter(), collections.Counter()
connus, nouveaux = set(), set()
refus = []
for f in fichiers:
    if re.match(r'dist/exports-v13/(evenements|estimations[^/]*)\.csv$', f):
        refus.append(f'{f} : table des estimations modifiée')
    elif (re.match(r'(dist/data|referentiel|dist/exports-v13)/.*\.json$', f)
          or f in ('dist/explorateur-horizontal-data.json', 'dist/corrections-finales-data.js')):
        va, sa = releve(depart, f)
        vb, sb = releve(lot, f)
        avant += va
        apres += vb
        connus |= sa
        nouveaux |= sb
# Scénarios déjà connus : ceux du registre à la base, même si leur fichier n'est pas touché.
for f in ('referentiel/scenarios-top100.json', 'dist/data/scenarios.json',
          'dist/data/scenarios-frontieres-2026-12-12.json', 'dist/data/scenarios-opacite-humaine-2026-12-12.json',
          'dist/data/scenarios-dirigeants-exposes-2026-12-17.json',
          'dist/data/scenarios-production-images-2026-12-21.json',
          'dist/data/scenarios-correction-des-failles-2026-12-23.json',
          'dist/data/scenarios-jeunes-metiers-exposes-2026-12-23.json',
          'dist/data/scenarios-responsables-sans-comprendre-2026-12-23.json',
          'dist/data/scenarios-electricite-sous-condition-2026-12-23.json'):
    connus |= releve(depart, f)[1]

if nouveaux - connus:
    refus.append('nouveaux scénarios : ' + ', '.join(sorted(nouveaux - connus)))
for cle in sorted(set(avant) | set(apres), key=str):
    if avant[cle] != apres[cle]:
        refus.append(f'probabilité {"ajoutée" if apres[cle] > avant[cle] else "retirée"} : {cle[0]} {cle[1]} = {cle[2]}')

if refus:
    print('Ce lot attend le oui de Clément :')
    print('\n'.join(' - ' + r for r in refus[:30]))
    sys.exit(1)
print(f'Lot publiable : {len(fichiers)} fichiers, aucune probabilité changée, aucun scénario nouveau.')
