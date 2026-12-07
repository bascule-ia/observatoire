"""6/12/2026 : preuve d'OpenAI que l'exposant de la multiplication de matrices vaut 9/4, et borne inférieure de circuits
booléens qu'elle contient. Point de départ : une capture r/technology partagée par Clément (article New Scientist du 4/12/2026,
« OpenAI solved a huge problem in computer science and didn't even notice »). Le résumé Reddit n'est pas versé, ni l'article
New Scientist (non lisible depuis l'observatoire) : seuls les faits lus à la source le sont. Trois documents : la prépublication
d'OpenAI (24/11/2026), l'article de Scientific American (1/12/2026, réactions de chercheurs) et la note de Daniel Weis
(25/11/2026, conséquence booléenne et vérification Lean). Chaque passage est contrôlé mot pour mot dans le texte lu ; seule
l'empreinte SHA-256 du texte extrait est gardée dans CONTROLE.json. Idempotent. Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine du dépôt :
  python3 -I echanges/entrants/veille-2026-12-06-preuve-openai/integrer_preuve_openai.py --oai <paper.txt> --sciam <sciam.html> --weis <README.md> [--debut 394] [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-06'
FAM = 'SCIENCE-2026-12-06'
OAI = 'https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf'
SCIAM = 'https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/'
WEIS = 'https://github.com/danielweis/list-distinctness-circuits'

DOCS = [
    dict(cle='oai', url=OAI, titre="The matrix multiplication exponent is nine fourths (OpenAI Math Release, édition du 24 novembre 2026)",
         auteurs='OpenAI (aucun auteur humain nommé)', institutions='OpenAI', date_publication='2026-11-24',
         type="prépublication mathématique (non relue par des pairs)", langue='anglais', perimetre_geographique='mondial (résultat théorique)',
         methodologie="Démonstration mathématique ; partie de la preuve formalisée dans l'assistant de preuve Lean (circuits sans division).",
         conclusions="[affirmé par l'auteur, non relu par des pairs] L'exposant de la multiplication de matrices carrées vaut exactement 9/4 (2,25) sur tout corps : la borne haute était déjà acquise (OpenAI, octobre 2026, puis reprise indépendante par d'autres équipes), la prépublication démontre la borne basse. Elle passe par un résultat intermédiaire : tester si les éléments de listes sont tous distincts a un coût minimal. La conjecture ω = 2, ouverte depuis 1969, serait donc fausse. Le document ne dit pas quelle part du travail a été faite par un modèle d'IA ; la presse parle d'un modèle non publié.",
         limites="Prépublication de l'émetteur, non relue. La formalisation Lean couvre les circuits sans division, pas tout l'énoncé. Aucun effet pratique : les algorithmes concernés ne battent les méthodes usuelles que pour des matrices de taille astronomique.",
         acteurs='ACT-LAB-OPENAI | ACT-SCI-CHERCHEURS', statut='acquis (texte intégral de la prépublication lu)',
         quanti=[
            dict(grandeur="Exposant de la multiplication de matrices carrées (ω) selon la prépublication d'OpenAI", valeur='9/4 (2,25)', unite='exposant', periode='2026-11-24',
                 territoire='mondial', nature="affirmé par l'auteur (démonstration non relue par des pairs)", passage='We prove that the exponent of square matrix multiplication is 9/4 over every field.'),
         ],
         passages_conclusions=['The upper bound was known.', 'The conjecture ω = 2 asks whether'],
         scenarios=[('SC-004', 'renforce', "Un modèle d'IA produit une démonstration qui tranche une question ouverte depuis 1969 en informatique théorique.")]),
    dict(cle='sciam', url=SCIAM, titre="OpenAI's new math breakthrough might yield better AI—someday",
         auteurs='Scientific American (rédaction)', institutions='Scientific American', date_publication='2026-12-01',
         type="article de presse scientifique", langue='anglais', perimetre_geographique='mondial',
         methodologie="Article citant des chercheurs (Cornell, Princeton, MIT, Harvard).",
         conclusions="[rapporté] Les chercheurs interrogés sont surpris et prudents : la preuve « n'est pas encore entièrement comprise ni vérifiée par les mathématiciens ». Ryan Williams (MIT) juge le résultat intermédiaire sur les éléments distincts « une avancée majeure ». Nick Trefethen (Harvard) dit avoir perdu un pari de longue date « si la preuve est valide ». Aucun effet pratique attendu à court terme : les constantes sont « galactiques ».",
         limites="Article de presse ; aucune vérification indépendante complète décrite.",
         acteurs='ACT-LAB-OPENAI | ACT-SCI-CHERCHEURS', statut='acquis (article lu)',
         quanti=[],
         passages_conclusions=['which is yet to be fully understood and verified by mathematicians',
                               "It's really a major advance,\" says Ryan Williams",
                               'these theoretical results are unlikely to have an immediate practical impact',
                               'assuming that the proof is valid, because I have comprehensively lost it'],
         scenarios=[('SC-004', 'nuance', "Résultat majeur mais sans usage pratique et pas encore compris ni vérifié par les mathématiciens : l'IA produit plus vite que la communauté ne relit.")]),
    dict(cle='weis', url=WEIS, titre="The list-distinctness theorem behind ω = 9/4 implies superlinear Boolean circuit lower bounds",
         auteurs='Daniel Weis', institutions='non documenté', date_publication='2026-11-25',
         type="note de recherche (dépôt GitHub, non relue par des pairs)", langue='anglais', perimetre_geographique='mondial (résultat théorique)',
         methodologie="Déduction mathématique à partir du théorème 2.2 d'OpenAI ; vérification dans Lean avec des définitions de bibliothèques indépendantes d'OpenAI.",
         conclusions="[affirmé par l'auteur, non relu par des pairs] Le résultat intermédiaire d'OpenAI implique que tout circuit booléen testant si N bits forment des éléments distincts demande un peu plus de N portes (N fois une puissance de log N). Ce serait la première borne inférieure plus que linéaire pour une fonction de NP sur les circuits booléens généraux, question bloquée depuis les années 1970 (relevée aussi par Or Zamir et Ryan Williams, selon New Scientist). L'auteur dit avoir rejoué la preuve Lean d'OpenAI et formalisé sa propre déduction. Ce n'est pas une preuve de P ≠ NP, qui demanderait une borne bien plus forte (plus que polynomiale).",
         limites="Note d'un auteur seul, sans affiliation indiquée, non relue ; la constante de la borne n'est pas explicite ; elle hérite de la solidité du théorème 2.2 d'OpenAI.",
         acteurs='ACT-SCI-CHERCHEURS', statut='acquis (page du dépôt lue)',
         quanti=[],
         passages_conclusions=['no superlinear lower bound against general Boolean circuits was previously known for any function in NP',
                               'Theorem 2.2 has not been refereed'],
         scenarios=[('SC-004', 'documente', "Un résultat produit par IA est repris, prolongé et vérifié par ordinateur par un tiers en un jour.")]),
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
    for k in ('oai', 'sciam', 'weis'):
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
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet':
        "Preuve d'OpenAI que l'exposant de la multiplication de matrices vaut 9/4 (prépublication du 24/11/2026), réactions de chercheurs (Scientific American) et borne inférieure de circuits booléens qui en découle (note de Daniel Weis) ; non relu par des pairs.",
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
