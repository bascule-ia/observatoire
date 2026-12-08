"""8/12/2026 : vitesse à laquelle une capacité d'IA de pointe devient dix fois moins chère (« deci-life », Habibi Code, 5/12/2026).
Point de départ : une capture Reddit (r/Anthropic) partagée par Clément, graphique « Price decay of Anthropic's frontier models ».
Les facteurs par modèle (×190, ×130, ×20) ne sont lisibles que sur le graphique et ne sont pas versés ; seuls les chiffres du
texte le sont. Passages contrôlés mot pour mot ; empreinte SHA-256 dans CONTROLE.json. Idempotent. Aucune probabilité, aucun
rang ni verdict modifié. Script repris de veille-2026-12-08-droit-us-lean.
Usage : python3 -I echanges/entrants/veille-2026-12-08-prix-capacite/integrer_prix_capacite.py --article <pioneers-settlers.html> [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-08'
FAM = 'ECONOMIE-IA-2026-12-08'
URL = 'https://www.habibicode.org/articles/pioneers-settlers'

DOCS = [
    dict(cle='article', url=URL, titre="Pioneers and settlers (deci-life des modèles d'IA de pointe)",
         auteurs='Nicolas (Habibi Code)', institutions='Habibi Code (site indépendant)', date_publication='2026-12-05',
         type="analyse de données publiée en ligne (non relue par des pairs)", langue='anglais', perimetre_geographique='mondial (marché des modèles)',
         methodologie="34 modèles de pointe. Pour chacun, nombre de mois avant qu'un modèle plus récent atteigne le même score pour un dixième du coût par question (« deci-life »). Trois tests : questions de science (GPQA Diamond), tâches de code (SWE-bench Verified), mathématiques de recherche. Données Epoch AI jusqu'en juin 2026, puis Vals AI jusqu'au 1/9/2026 (coûts Vals divisés par 1,8 pour les rendre comparables). Prix publics ; part de marché lue sur OpenRouter.",
         conclusions="[mesuré par l'auteur] Un modèle de pointe est égalé pour un dixième du coût en 5 à 7 mois (médiane, modèles déjà égalés) ; 25 des 34 modèles l'ont été. Sur le code, les modèles de pointe sortis jusqu'à fin 2025 ont mis 4 à 17 mois à être égalés à un dixième du coût, ceux de 2026 un à trois mois. Sur les questions de science, pas de tendance : sept modèles de pointe pas encore égalés. Point de comparaison : Epoch AI mesure une baisse d'environ 13 fois par an du prix d'une capacité fixe, a16z environ 10 fois par an. Sur OpenRouter (30 jours au 4/12/2026), OpenAI, Anthropic et Google portent 17 % des jetons et 67 % de la dépense.",
         limites="Un score de test n'est pas une tâche réelle : le même score ne garantit pas la même qualité en production. Coût par question du test, pas coût total d'un projet (intégration, contrôle, erreurs). Deux sources raccordées par un coefficient (1,8). Une partie de l'effet tient à la mesure : un dixième d'un prix élevé est plus facile à atteindre, ce que l'auteur reconnaît. Site indépendant, sans relecture externe. Les facteurs par modèle Anthropic (×20 à ×190) se lisent seulement sur un graphique et ne sont pas repris ici ; le modèle de pointe le plus récent (Opus 5) n'était pas encore égalé.",
         acteurs='ACT-LAB-ANTHROPIC | ACT-LAB-OPENAI | ACT-LAB-GDM', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Délai médian pour qu'un modèle de pointe soit égalé à un dixième de son coût (deci-life)", valeur='5 à 7', unite='mois', territoire='mondial',
                      periode='2023 à septembre 2026', nature="mesuré par l'auteur (analyse non relue)",
                      passage='Matching it at a tenth of the cost takes 5 to 7 months for the models that have been matched.'),
                 dict(grandeur="Délai pour égaler à un dixième du coût les modèles de pointe en code sortis en 2026", valeur='1 à 3', unite='mois', territoire='mondial',
                      periode='2026', nature="mesuré par l'auteur (analyse non relue)", passage='Those released in 2026 took between one and three.')],
         passages_conclusions=['Out of 34 models studied, 25 have been matched and 9 not yet.',
                               'The frontier models released up to the end of 2025 took between 4 and 17 months to be matched at a tenth of their cost.',
                               'Its costs are divided by 1.8 here',
                               'OpenAI, Anthropic and Google carried 17% of the tokens and took 67% of the spend.',
                               'Part of this is built into the measure'],
         scenarios=[('SC-146', 'renforce', "Le coût d'une capacité de code donnée est divisé par dix en un à trois mois pour les modèles de 2026 : acheter aujourd'hui la capacité de pointe, c'est payer une avance qui fond vite."),
                    ('SC-111', 'documente', "La capacité baisse vite de prix, mais la dépense se concentre sur les trois grands laboratoires (67 % de la dépense pour 17 % des jetons) : le paiement à l'usage peut coûter plus cher que prévu si l'on reste sur le modèle de pointe.")]),
]


def texte(p):
    t = open(p, encoding='utf-8', errors='ignore').read().replace('\\/', '/')
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t.replace('’', "'").replace('“', '"').replace('”', '"'))


def lire(path):
    src = open(path, encoding='utf-8', newline='').read()
    return src, next(csv.reader(io.StringIO(src), delimiter=';')), list(csv.DictReader(io.StringIO(src), delimiter=';'))


def main():
    ap = argparse.ArgumentParser()
    for k in ('article',):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--debut', type=int, default=0, help='premier numéro DOC-VEI à utiliser (évite une collision avec une PR ouverte)')
    ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    EXP = racine + 'dist/exports-v13/'
    T = {t: lire(EXP + t + '.csv') for t in ('documents', 'donnees_quantitatives', 'documents_scenarios')}
    sc_ids = {s['id'] for s in json.load(open(racine + 'referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
    urls = {r['url'] for r in T['documents'][2]}
    n = max([int(r['document'].split('-')[-1]) for r in T['documents'][2]] + [a.debut - 1])
    ajout = {t: [] for t in T}; controle = []
    for d in DOCS:
        t = texte(getattr(a, d['cle']))
        for p in [q['passage'] for q in d['quanti']] + d.get('passages_conclusions', []):
            assert p in t, (d['cle'], p)
        controle.append({'url': d['url'], 'lue_le': DATE, 'sha256_texte_extrait': hashlib.sha256(t.encode('utf-8')).hexdigest(),
                         'passages_retrouves': [q['passage'] for q in d['quanti']] + d.get('passages_conclusions', [])})
        if d['url'] in urls:
            print('déjà présent :', d['url']); continue
        n += 1; did = 'DOC-VEI-%04d' % n
        for s, lien, ex in d['scenarios']:
            assert s in sc_ids, s
            ajout['documents_scenarios'].append(dict(document=did, scenario=s, lien=lien, explication=ex))
        for q in d['quanti']:
            ajout['donnees_quantitatives'].append(dict(document=did, territoire=q.get('territoire', 'États-Unis'), passage_verifie='oui',
                **{k: q[k] for k in ('grandeur', 'valeur', 'unite', 'periode', 'nature', 'passage')}))
        ajout['documents'].append(dict(document=did, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'], date_publication=d['date_publication'],
            url=d['url'], type=d['type'], langue=d['langue'], perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'],
            conclusions_principales=d['conclusions'], limites_methodologiques=d['limites'], acteurs_associes=d['acteurs'],
            scenarios_associes=' | '.join(sorted({s for s, _, _ in d['scenarios']})), statut_acces=d['statut'],
            date_derniere_verification=DATE, familles_de_veille=FAM))
    print(json.dumps({k: len(v) for k, v in ajout.items()}, ensure_ascii=False))
    if not a.ecrire or not ajout['documents']:
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t, rows in ajout.items():
        src, champs, anciens = T[t]
        tout = anciens + [{c: r.get(c, '') for c in champs} for r in rows]
        with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n'); w.writeheader(); w.writerows(tout)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    K = racine + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items():
        champs = T[t][1]
        k[t] = k.get(t, []) + [{c: r.get(c, '') for c in champs} for r in rows]
    if FAM not in k['meta']['familles']:
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': "Deci-life des modèles d'IA de pointe (Habibi Code, 5/12/2026) : capacité égalée à un dixième du coût en 5 à 7 mois en médiane, 1 à 3 mois pour le code en 2026 ; mesure sur tests standard, non relue.",
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
