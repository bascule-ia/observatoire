"""6/12/2026 : OpenAI annonce avoir réfuté la conjecture de Poincaré lisse en dimension 4 (sphères exotiques de dimension 4).
Point de départ : une capture r/tech_x partagée par Clément (« OpenAI claims an internal model just disproved the smooth 4D
Poincaré conjecture, the last open case of the Millennium Prize problem Perelman solved in 3D »). Le titre Reddit n'est pas
versé : il présente la dimension 4 lisse comme un cas du problème du Millénaire, ce qui est faux (le prix portait sur la
dimension 3, version topologique, résolue par Perelman). Trois documents lus à la source : la prépublication principale
d'OpenAI (4/12/2026), la fiche Lean de la famille 381 du dépôt openai/math et l'article de Nature (5/12/2026, réactions de
chercheurs). Chaque passage est contrôlé mot pour mot dans le texte lu ; seule l'empreinte SHA-256 du texte extrait est gardée
dans CONTROLE.json. Idempotent. Aucune probabilité, aucun rang ni verdict modifié. Script repris de
veille-2026-12-06-preuve-openai (même mécanique), numérotation à partir de 397 car 394-396 sont pris par la preuve ω = 9/4.
Usage, depuis la racine du dépôt :
  python3 -I echanges/entrants/veille-2026-12-06-poincare-4d/integrer_poincare_4d.py --oai <paper.txt> --lean <381.md> --nature <article.html> [--debut 397] [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-06'
FAM = 'SCIENCE-2026-12-06'
OAI = 'https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf'
LEAN = 'https://github.com/openai/math/blob/main/lean/docs/381.md'
NATURE = 'https://www.nature.com/articles/d41586-026-03994-0'

DOCS = [
    dict(cle='oai', url=OAI, titre="Exotic four-spheres detected by Khovanov homology (OpenAI Math Release, édition du 4 décembre 2026)",
         auteurs='OpenAI (aucun auteur humain nommé)', institutions='OpenAI', date_publication='2026-12-04',
         type="prépublication mathématique (non relue par des pairs)", langue='anglais', perimetre_geographique='mondial (résultat théorique)',
         methodologie="Démonstration mathématique de 177 pages, produite par un modèle interne d'OpenAI non publié ; papier principal d'une famille de six manuscrits (famille 381 du dépôt openai/math). Outil : modules « skein lasagna » tirés de l'homologie de Khovanov (Ren et Willis, 2024 ; Morrison, Walker, Wedrich).",
         conclusions="[affirmé par l'auteur, non relu par des pairs] La conjecture de Poincaré lisse en dimension 4 serait fausse : il existerait des sphères de dimension 4 « exotiques », identiques à la sphère ordinaire pour la topologie mais pas pour le calcul différentiel (pas de correspondance lisse). Un invariant tiré de l'homologie de Khovanov les distingue de la sphère standard. Le papier dit répondre par l'affirmative à une question posée par Ciprian Manolescu (Stanford). Une seconde construction, indépendante, passe par les monopôles non abéliens et donnerait une infinité de telles sphères. Précision : ce n'est pas un problème du Millénaire ; le prix portait sur la dimension 3 (version topologique), résolue par Perelman en 2003.",
         limites="Prépublication de l'émetteur, non relue. Le dépôt prévient que certains résultats non formalisés « pourraient comporter des erreurs » et présente les manuscrits comme des « données de recherche brutes ». Précédent : le 7 octobre 2026, OpenAI a retiré trois manuscrits de ce dépôt après une erreur de signe (fichier history.md). Aucune application pratique : résultat de mathématiques pures.",
         acteurs='ACT-LAB-OPENAI | ACT-SCI-CHERCHEURS', statut='acquis (texte intégral de la prépublication lu)',
         quanti=[],
         passages_conclusions=['We disprove the smooth four-dimensional Poincaré conjecture.',
                               'Manolescu asks whether the modules can detect exotic smooth structures on closed four-manifolds',
                               'answers this question affirmatively'],
         scenarios=[('SC-004', 'renforce', "Un modèle d'IA produit une réfutation d'une des questions ouvertes les plus connues de la topologie, quelques jours après la preuve ω = 9/4.")]),
    dict(cle='lean', url=LEAN, titre="Exotic four-spheres and the smooth Poincaré conjecture : portée de la formalisation Lean (dépôt openai/math, famille 381)",
         auteurs='OpenAI', institutions='OpenAI', date_publication='2026-12-04',
         type="fiche de formalisation (assistant de preuve Lean 4)", langue='anglais', perimetre_geographique='mondial (résultat théorique)',
         methodologie="Preuve vérifiable par ordinateur dans l'assistant de preuve Lean 4 (bibliothèque Mathlib), énoncé repris de la formalisation de la conjecture dans Mathlib (Junyan Xu) et du projet Formal Conjectures ; contrôle par l'outil Comparator.",
         conclusions="[affirmé par l'auteur] Le théorème formel unique dit que la conjecture de Poincaré lisse en dimension 4 est fausse : il existe une variété lisse de dimension 4 homéomorphe mais pas difféomorphe à la sphère standard. La preuve formelle suit un autre chemin que les papiers (remplissages de tores et comptage de monopôles non abéliens), pas l'argument par l'homologie de Khovanov.",
         limites="Contrôle de l'observatoire le 6/12/2026 sur le dépôt : aucun « sorry » ni « axiom » dans les quelque 1 900 fichiers du module OAI/Yamabe (environ 326 000 lignes) ; la configuration Comparator n'autorise que les trois axiomes standard de Lean. La compilation n'a pas été rejouée par l'observatoire et aucune vérification indépendante publiée n'a été trouvée au 6/12. Le Lean ne couvre ni l'argument de Khovanov, ni l'infinité de sphères, ni l'invariant de Yamabe exact. Si la compilation passe, reste à confirmer que l'énoncé formel correspond bien à la question des topologues.",
         acteurs='ACT-LAB-OPENAI', statut='acquis (fiche et code source du dépôt lus)',
         quanti=[],
         passages_conclusions=['The smooth four-dimensional Poincaré conjecture is false. The formalized proof differs from the arguments in the accompanying papers.',
                               'It rules out a diffeomorphism to the standard sphere directly, without computing the Yamabe invariant.'],
         scenarios=[('SC-004', 'documente', "La vérification par ordinateur (Lean) accompagne désormais les annonces : elle peut aller plus vite que la relecture humaine, sans la remplacer.")]),
    dict(cle='nature', url=NATURE, titre="OpenAI claims another maths breakthrough as Poincaré conjecture falls to AI",
         auteurs='Davide Castelvecchi', institutions='Nature', date_publication='2026-12-05',
         type="article de presse scientifique", langue='anglais', perimetre_geographique='mondial',
         methodologie="Article de la rubrique actualités de Nature citant des chercheurs (Université de Hambourg, Stanford).",
         conclusions="[rapporté] Les résultats « n'ont pas encore été vérifiés de façon indépendante ». Paul Wedrich (Hambourg), co-auteur de l'outil utilisé : « nous venons de commencer à regarder les détails » ; il comprend qu'il y a deux preuves proposées et qu'une des constructions semble vérifiée en Lean. Ciprian Manolescu (Stanford) se dit « enthousiaste ». Nature range ce résultat parmi les plus grands problèmes résolus par l'IA cette année, avec l'hypothèse de Riemann et Navier-Stokes, et apprend que Levent Alpöge (Anthropic) a obtenu des résultats similaires sans les publier.",
         limites="Article de presse écrit le lendemain de l'annonce ; aucune vérification complète décrite. Le titre et le texte parlent de conjecture de Poincaré « généralisée » ; le tableau de l'article situe bien la nouveauté en dimension 4, version lisse, avec un point d'interrogation (« False? »). La partie de l'article derrière la connexion n'a pas été lue.",
         acteurs='ACT-LAB-OPENAI | ACT-SCI-CHERCHEURS', statut="acquis (partie en accès libre de l'article lue)",
         quanti=[],
         passages_conclusions=['They are yet to be independently verified.',
                               '"We\'ve just started to look at the details," says Paul Wedrich',
                               'obtained similar results on the Poincaré conjecture, but opted not to post them online'],
         scenarios=[('SC-004', 'nuance', "Deux résultats majeurs en quelques jours, mais la communauté n'a « pas encore commencé » à les vérifier : la production par IA va plus vite que la relecture.")]),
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
    for k in ('oai', 'lean', 'nature'):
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
        "Réfutation annoncée par OpenAI de la conjecture de Poincaré lisse en dimension 4 (prépublication et formalisation Lean du 4/12/2026) et premières réactions de chercheurs (Nature, 5/12/2026) ; non relu par des pairs, non vérifié de façon indépendante.",
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
