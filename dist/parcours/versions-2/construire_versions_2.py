# -*- coding: utf-8 -*-
"""Versions 2 proposées pour trois événements (27 novembre 2026). Aucune estimation. Ne modifie pas le corpus.
Usage : python3 construire_versions_2.py [dossier des livrables intégrés]"""
import csv, json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(ICI)
LIV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'livrables-claude-2026-11-27-v13e')
E = json.load(open(os.path.join(LIV, 'integration', 'observatoire.json'), encoding='utf-8'))['evenements']
DATE = '2026-11-27'
COMMUN = dict(etat='proposé, non instruit', prevision_active=False, estimation=None, estimateur=None, date_de_la_version=DATE, territoire='France',
              regle_d_historique='La version 1 garde son identifiant, sa définition, son estimation et son historique. Son estimation ne se transpose pas à la version 2 et ne compte dans aucune mesure de réussite au titre de la version 2.')
V2 = [
 dict(id='EVT-EMP-C1-V2', version_1='EVT-EMP-C1', reserve='PC-01',
  titre='L’emploi total des entreprises qui adoptent l’IA générative ne recule pas',
  definition='Avant le 31 décembre 2029, une étude sur données administratives françaises, qui date l’adoption de l’IA générative par chaque entreprise, estime l’écart d’évolution de l’emploi total entre entreprises adoptantes et non adoptantes après l’adoption, et publie l’intervalle de confiance à 95 % de cet écart.',
  population='Entreprises du secteur privé présentes dans les données administratives et dans une enquête qui date l’adoption.',
  denominateur='Entreprises adoptantes comparées à des entreprises non adoptantes ; une comparaison entre degrés d’usage déclarés après coup ne suffit pas.',
  seuil='L’intervalle de confiance à 95 % de l’écart d’emploi total exclut une baisse relative supérieure à la marge d’équivalence. Marge proposée : 2 % ; c’est un choix éditorial, à arrêter avant toute estimation.',
  horizon='Publication avant le 31 décembre 2029, sur des données d’emploi postérieures à 2023.',
  critere_de_constat='Publication de l’Insee, de la Dares ou de la Banque de France en leur nom, ou article accepté dans une revue à comité de lecture. Un document de travail ou une note d’auteurs ne suffit pas.',
  ne_compte_pas='Une absence de différence statistiquement significative sans intervalle publié ; une association mesurée sans dater l’adoption ; un résultat portant sur les seules embauches ; une étude sur l’IA d’avant 2023.',
  issues={'constaté': 'Une étude répondant au critère publie un intervalle qui exclut une baisse supérieure à la marge.', 'infirmé': 'Une étude répondant au critère publie un intervalle entièrement situé au-delà de la marge, du côté de la baisse.', 'indéterminé': 'Une étude répondant au critère est publiée, mais son intervalle chevauche la marge.', 'non vérifiable': 'Aucune étude répondant au critère n’est publiée à l’échéance. Ce n’est pas un événement faux.'},
  ce_qui_change='Le titre dit ce que mesure la définition (l’emploi total, non les embauches). Un seul critère de publication. « Égal ou supérieur » devient un test d’équivalence explicite : une absence de différence significative ne vaut plus égalité. L’adoption doit être datée.',
  a_valider=['La marge d’équivalence (2 % proposés).', 'L’horizon d’observation après adoption (non fixé : deux ans au moins ?).', 'Si plusieurs études répondent au critère et divergent : laquelle fait foi (la première publiée, ou la plus récente à l’échéance).'],
  ce_qui_reste_fragile='Dépend de la parution d’une étude ; les auteurs de celle d’octobre 2026 en annoncent une qui datera l’adoption, sans date. Un résultat par entreprise ne dit rien du secteur ni de l’économie : ce que gagne l’adoptante peut être pris à ses concurrentes.'),
 dict(id='EVP-PAS2-D1-V2', version_1='EVP-PAS2-D1', reserve='PC-02',
  titre='L’opérateur public de l’emploi réaffecte des postes à l’accompagnement grâce à l’IA',
  definition='Avant le 31 décembre 2028, un rapport public constate qu’au moins 500 postes en équivalent temps plein ont été effectivement réaffectés, à l’opérateur public de l’emploi, à des fonctions d’accompagnement des demandeurs d’emploi ou des entreprises entre le 1er janvier 2025 et le 31 décembre 2027, et attribue explicitement cette réaffectation aux outils d’IA.',
  population='Agents de l’opérateur public de l’emploi.',
  denominateur='Postes en équivalent temps plein réaffectés d’une fonction à une autre, comptés une fois : ni un cumul d’années, ni du temps réemployé dans le même poste.',
  seuil='500 postes en équivalent temps plein, constatés.',
  horizon='Réaffectations intervenues du 1er janvier 2025 au 31 décembre 2027 ; rapport publié avant le 31 décembre 2028.',
  critere_de_constat='Rapport de la Cour des comptes ou d’une inspection générale ; ou rapport de l’opérateur, à condition qu’il expose sa méthode de comptage et la part attribuée à l’IA.',
  ne_compte_pas='Un gain de temps estimé ou attendu ; un redéploiement « au sein des postes » ; un total tous leviers d’efficience confondus ; un objectif ou une projection ; une équivalence en temps plein d’un temps libéré.',
  issues={'constaté': 'Un rapport répondant au critère constate au moins 500 postes réaffectés et attribués à l’IA sur la période.', 'infirmé': 'Un rapport répondant au critère constate, sur la période entière, un nombre inférieur à 500, ou constate que les gains n’ont pas donné lieu à des réaffectations de postes.', 'indéterminé': 'Un rapport chiffre des réaffectations sans isoler la part de l’IA, ou sans méthode.', 'non vérifiable': 'Aucun rapport répondant au critère n’est publié à l’échéance.'},
  ce_qui_change='« Redéployés » devient « postes effectivement réaffectés », comptés une fois. La période est fixée. L’attribution à l’IA doit être explicite. Le rapport de l’opérateur n’est admis qu’avec sa méthode.',
  a_valider=['Le seuil de 500, repris de la version 1.', 'La période 2025-2027, calée sur le plan d’efficience de l’opérateur.', 'Si une réaffectation vers le contrôle de la recherche d’emploi compte comme « accompagnement » (proposé : non).'],
  ce_qui_reste_fragile='L’opérateur dit ne pas viser un nombre précis de postes et distingue lui-même des gains « non redéployables » : il est possible qu’aucun rapport ne compte jamais des postes réaffectés. L’issue la plus probable d’un critère strict peut être « indéterminé » ou « non vérifiable » : c’est une information, pas un défaut de la définition.'),
 dict(id='EVT-EMP-C4-V2', version_1='EVT-EMP-C4', reserve='constat C-03 de la revue critique',
  titre='Un autre service public réaffecte des postes au contact des usagers grâce à l’IA',
  definition='Avant le 31 décembre 2029, un rapport public constate, pour au moins un ministère ou opérateur de l’État autre que l’opérateur public de l’emploi, que des postes en équivalent temps plein ont été effectivement réaffectés à des fonctions au contact des usagers, attribue explicitement cette réaffectation aux outils d’IA, et constate que les effectifs de l’organisme n’ont pas baissé en net sur la même période.',
  population='Ministères et opérateurs de l’État, hors opérateur public de l’emploi.',
  denominateur='Postes en équivalent temps plein réaffectés d’une fonction à une autre, comptés une fois, dans un même organisme.',
  seuil='Au moins 100 postes réaffectés dans un même organisme. Seuil proposé : la version 1 n’en fixait aucun ; c’est un choix éditorial, à arrêter avant toute estimation.',
  horizon='Rapport publié avant le 31 décembre 2029 ; réaffectations postérieures au 1er janvier 2025.',
  critere_de_constat='Rapport de la Cour des comptes, d’une inspection générale ou d’une commission parlementaire. Un rapport de l’organisme lui-même ne suffit pas.',
  ne_compte_pas='Un gain de temps estimé ; un redéploiement « au sein des postes » ; un total tous leviers confondus ; un objectif ; une clause d’accord prévoyant de réinvestir les gains ; le cas de l’opérateur public de l’emploi, traité par EVP-PAS2-D1.',
  issues={'constaté': 'Un rapport répondant au critère constate au moins 100 postes réaffectés au contact des usagers, attribués à l’IA, sans baisse nette des effectifs.', 'infirmé': 'Ne peut pas être constaté par un rapport : l’absence de cas n’est pas un fait publié. À l’échéance, l’événement est « non constaté ».', 'indéterminé': 'Un rapport constate des gains ou des redéploiements sans compter des postes, sans isoler l’IA, ou avec une baisse nette des effectifs.', 'non vérifiable': 'Sans objet : l’absence de rapport à l’échéance vaut « non constaté ».'},
  ce_qui_change='Même vocabulaire que la version 2 de EVP-PAS2-D1 : des postes réaffectés, non du temps réemployé. Un seuil apparaît. Le critère exclut l’auto-déclaration. La base « un cas constaté » de la version 1 ne vaut plus : ce cas relevait d’un redéploiement au sein des postes.',
  a_valider=['Le seuil de 100 postes.', 'La liste des organismes visés : État et opérateurs seulement, ou aussi collectivités, hôpitaux et organismes de sécurité sociale.', '« Au contact des usagers » : accueil, accompagnement, instruction avec relation directe ; le contrôle en fait-il partie (proposé : non).'],
  ce_qui_reste_fragile='L’événement mesure la publication d’un constat, pas le phénomène : un redéploiement réel mais jamais contrôlé resterait « non constaté ». Aucun précédent ne répond à cette définition.'),
]
ids = set(E)
assert all(v['version_1'] in ids and v['id'] not in ids for v in V2)
for v in V2:
    v.update(COMMUN); e = E[v['version_1']]; d = e['definition']
    v['version_1_rappel'] = dict(titre=e['titre'], definition=d['evenement'], seuil=d['seuil'], horizon=d['echeance'], critere_de_constat=d['critere_de_constat'], etat=e['etat'], estimation='inchangée ; voir la table de référence', note='conservée telle quelle')
json.dump(dict(date=DATE, statut='propositions ; aucune n’est intégrée au corpus ; aucune estimation', versions_2=V2), open(os.path.join(ICI, 'versions_2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
C = ['id', 'version_1', 'reserve', 'etat', 'titre', 'definition', 'territoire', 'population', 'denominateur', 'seuil', 'horizon', 'critere_de_constat', 'ne_compte_pas', 'issue_constate', 'issue_infirme', 'issue_indetermine', 'issue_non_verifiable', 'ce_qui_change', 'a_valider', 'ce_qui_reste_fragile', 'estimation', 'date_de_la_version']
with open(os.path.join(ICI, 'versions_2.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(C)
    for v in V2: w.writerow([v['id'], v['version_1'], v['reserve'], v['etat'], v['titre'], v['definition'], v['territoire'], v['population'], v['denominateur'], v['seuil'], v['horizon'], v['critere_de_constat'], v['ne_compte_pas'], v['issues']['constaté'], v['issues']['infirmé'], v['issues']['indéterminé'], v['issues']['non vérifiable'], v['ce_qui_change'], ' | '.join(v['a_valider']), v['ce_qui_reste_fragile'], '', v['date_de_la_version']])
L = ['# Versions 2 proposées pour trois événements — 27 novembre 2026', '', '**Aucune estimation.** Ces trois définitions sont des propositions à valider ; aucune n’est intégrée au corpus. Les versions 1 gardent leur identifiant, leur définition, leur estimation et leur historique : les 216 événements de référence ne sont pas modifiés. Une estimation ne pourra être écrite qu’après que les points « à valider » auront été arrêtés ; celle de la version 1 ne se transpose pas.', '',
     '| Version 2 | Remplace à terme | Origine | État |', '|---|---|---|---|'] + [f"| `{v['id']}` | `{v['version_1']}` | {v['reserve']} | {v['etat']} |" for v in V2] + ['']
for v in V2:
    r = v['version_1_rappel']
    L += [f"## `{v['id']}` — {v['titre']}", '', f"**Définition.** {v['definition']}", '', '| Élément | Version 2 | Version 1, pour mémoire |', '|---|---|---|',
          f"| Titre | {v['titre']} | {r['titre']} |", f"| Population | {v['population']} | — |", f"| Dénominateur | {v['denominateur']} | non précisé |", f"| Seuil | {v['seuil']} | {r['seuil']} |", f"| Horizon | {v['horizon']} | {r['horizon']} |", f"| Critère de constat | {v['critere_de_constat']} | {r['critere_de_constat']} |", '',
          f"**Ne compte pas.** {v['ne_compte_pas']}", '', '**Issues possibles.**', ''] + [f"- *{k}* : {t}" for k, t in v['issues'].items()] + ['', f"**Ce qui change.** {v['ce_qui_change']}", '', '**À valider avant toute estimation.**', ''] + [f"- {x}" for x in v['a_valider']] + ['', f"**Ce qui reste fragile.** {v['ce_qui_reste_fragile']}", '', '**Estimation.** Aucune.', '']
L += ['## Règles communes', '', '- Les deux événements sur le redéploiement emploient désormais le même vocabulaire : des postes effectivement réaffectés, comptés une fois, attribués explicitement à l’IA.', '- Chaque version 2 distingue quatre issues. « Indéterminé » et « non vérifiable » ne sont ni un succès ni un échec de prévision.', '- Si une version 2 est adoptée, la version 1 correspondante garde son estimation à l’historique. Deux options restent à décider pour son état : la juger sur sa définition initiale si quelqu’un accepte de trancher les ambiguïtés, ou la marquer « non vérifiable : définition remplacée ». Dans les deux cas, elle ne nourrit pas la mesure de réussite de la version 2.', '- Les seuils nouveaux (marge de 2 %, 100 postes) sont des choix éditoriaux signalés comme tels : ils définissent l’événement, ils ne mesurent pas la gravité sociale.', '']
open(os.path.join(ICI, 'VERSIONS-2.md'), 'w', encoding='utf-8').write('\n'.join(L))
# contrôles
ok = True
def t(n, c):
    global ok; ok &= bool(c); print(('OK       ' if c else 'ANOMALIE ') + n)
txt = open(os.path.join(ICI, 'versions_2.json'), encoding='utf-8').read() + open(os.path.join(ICI, 'versions_2.csv'), encoding='utf-8').read()
import re
t('trois versions 2, identifiants nouveaux, versions 1 existantes', len(V2) == 3 and all(v['id'] not in ids and v['version_1'] in ids for v in V2))
t('aucune estimation : ni champ en _pct, ni pourcentage suivi d’une fourchette', '_pct' not in txt and not re.search(r'\d+ % \(\d+ à \d+', txt) and all(v['estimation'] is None and v['prevision_active'] is False for v in V2))
t('état « proposé, non instruit » pour les trois', all(v['etat'] == 'proposé, non instruit' for v in V2))
t('chaque version a définition, population, dénominateur, seuil, horizon, critère unique, exclusions et quatre issues', all(all(v[k] for k in ('definition', 'population', 'denominateur', 'seuil', 'horizon', 'critere_de_constat', 'ne_compte_pas')) and set(v['issues']) == {'constaté', 'infirmé', 'indéterminé', 'non vérifiable'} for v in V2))
t('les versions 1 sont lues telles quelles : 216 événements, estimations présentes et inchangées', len(E) == 216 and [E[v['version_1']]['estimation_actuelle']['centrale_pct'] for v in V2] == [65, 30, 55])
print('BILAN :', 'conforme' if ok else 'ANOMALIE'); sys.exit(0 if ok else 1)
