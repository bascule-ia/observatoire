"""6/12/2026 : location de calcul par SpaceX (ex-xAI) à Anthropic et Google, et demande de location de GB300 par Musk.
Point de départ : un fil r/singularity partagé par Clément (article IBTimes UK du 6/12/2026). Le commentaire Reddit
(« Musk revend du calcul à prime à Anthropic et Alphabet ») n'est pas versé : seuls les faits lus à la source le sont.
Trois documents : prospectus S-1/A de SpaceX du 3 juin 2026 (contrat Anthropic), prospectus complémentaire (FWP) du
5 juin 2026 (contrat Google), échange public de Musk et SemiAnalysis des 4-5 décembre 2026 (relayé par IBTimes UK,
tweets non lus directement). Chaque passage est contrôlé mot pour mot dans la page lue ; seule l'empreinte SHA-256 du
texte extrait est gardée dans CONTROLE.json. Idempotent. Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine du dépôt :
  python3 -I echanges/entrants/veille-2026-12-06-calcul-spacex/integrer_calcul_spacex.py --s1a <s1a.htm> --fwp <fwp.htm> --ibt <ibtimes.html> [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-06'
FAM = 'CALCUL-2026-12-06'
S1A = 'https://www.sec.gov/Archives/edgar/data/1181412/000162828026040364/spaceexplorationtechnologib.htm'
FWP = 'https://www.sec.gov/Archives/edgar/data/1181412/000162828026041150/spacexagreementfwp.htm'
IBT = 'https://www.ibtimes.co.uk/elon-musk-rent-online-nvidia-gb300-grok-inference-1836914'
LIM_INT = "Source intéressée : document d'émetteur rédigé pour une introduction en Bourse. Anthropic est aussi l'éditeur du modèle qui mène cette veille."

DOCS = [
    dict(cle='s1a', url=S1A, titre="Space Exploration Technologies Corp. — Form S-1/A (Amendment No. 2), section sur les contrats de calcul (Cloud Services Agreements avec Anthropic)",
         auteurs='SpaceX', institutions='Space Exploration Technologies Corp. (SEC, dossier 333-296070)', date_publication='2026-06-03',
         type="prospectus d'introduction en Bourse (dépôt SEC)", langue='anglais', perimetre_geographique='États-Unis (centres de données Colossus et Colossus II, Memphis)',
         methodologie="Déclaration contractuelle de l'émetteur dans son prospectus.",
         conclusions="[déclaré par l'émetteur] SpaceX loue à Anthropic environ 325 000 GPU Nvidia de Colossus et Colossus II pour 1,25 milliard de dollars par mois jusqu'en mai 2029, résiliable par chacune des parties avec 90 jours de préavis après trois mois, pour « monétiser » une capacité de calcul qu'il peut réaffecter à ses propres modèles. [calcul de l'observatoire, non audité] Soit environ 3 850 $ par GPU et par mois (≈ 5,3 $ de l'heure), matériel annexe compris.",
         limites=LIM_INT + " Le prix par GPU est un calcul de l'observatoire : le contrat couvre aussi processeurs, stockage et réseau.",
         acteurs='ACT-ENT-X | ACT-FIN-LABOS | ACT-LAB-ANTHROPIC', statut='acquis (texte intégral du dépôt SEC lu)',
         quanti=[
            dict(grandeur='GPU Nvidia loués à Anthropic par SpaceX (Colossus et Colossus II)', valeur='325 000 (environ)', unite='GPU', periode='depuis mai 2026',
                 nature="déclaré (contrat, émetteur)", passage='Compute capacity provided includes approximately 325,000 NVIDIA GPUs'),
            dict(grandeur="Loyer mensuel du calcul loué par Anthropic à SpaceX", valeur='1,25', unite='milliard de dollars par mois', periode='mai 2026 - mai 2029',
                 nature="déclaré (contrat, émetteur)", passage='the customer has agreed to pay us $1.25 billion per month through May 2029'),
            dict(grandeur="Préavis de résiliation du contrat de calcul Anthropic-SpaceX", valeur='90', unite='jours (après les trois premiers mois)', periode='2026-2029',
                 nature="déclaré (contrat, émetteur)", passage="the agreements may be terminated by either party upon 90 days' notice"),
         ],
         scenarios=[('SC-068', 'renforce', "Deux laboratoires concurrents (Anthropic, Google) dépendent du calcul d'un troisième acteur, qui peut le réaffecter à ses propres modèles."),
                    ('SC-016', 'documente', "Le calcul devient un actif loué à prix fort : 15 milliards de dollars par an pour un seul client."),
                    ('SC-115', 'nuance', "Engagement affiché sur trois ans mais résiliable à 90 jours : le revenu annoncé est moins verrouillé qu'il n'y paraît.")]),
    dict(cle='fwp', url=FWP, titre="Space Exploration Technologies Corp. — Free Writing Prospectus du 5 juin 2026 (Cloud Service Agreement avec Google)",
         auteurs='SpaceX', institutions='Space Exploration Technologies Corp. (SEC, dossier 333-296070)', date_publication='2026-06-05',
         type="prospectus complémentaire (dépôt SEC)", langue='anglais', perimetre_geographique='États-Unis',
         methodologie="Déclaration contractuelle de l'émetteur.",
         conclusions="[déclaré par l'émetteur] SpaceX loue à Google environ 110 000 GPU Nvidia pour 920 millions de dollars par mois d'octobre 2026 à juin 2029 ; Google peut résilier ou payer au prorata si les GPU ne sont pas livrés au 30 septembre 2026. [calcul de l'observatoire, non audité] Soit environ 8 360 $ par GPU et par mois, matériel annexe compris : plus du double du contrat Anthropic, sans que le type de GPU soit précisé.",
         limites=LIM_INT + " Type de GPU et centre de données non précisés : les deux prix unitaires ne sont pas directement comparables.",
         acteurs='ACT-ENT-GOOGLE | ACT-ENT-X', statut='acquis (texte intégral du dépôt SEC lu)',
         quanti=[
            dict(grandeur='GPU Nvidia loués à Google par SpaceX', valeur='110 000 (environ)', unite='GPU', periode='octobre 2026 - juin 2029',
                 nature="déclaré (contrat, émetteur)", passage='The compute capacity provided includes approximately 110,000 NVIDIA GPUs'),
            dict(grandeur='Loyer mensuel du calcul loué par Google à SpaceX', valeur='920', unite='millions de dollars par mois', periode='octobre 2026 - juin 2029',
                 nature="déclaré (contrat, émetteur)", passage='the customer has agreed to pay us $920 million per month from October 2026 through June 2029'),
         ],
         scenarios=[('SC-068', 'renforce', "Google, lui-même grand fournisseur de calcul, loue aussi chez SpaceX : le calcul disponible tout de suite est un goulet entre quelques mains."),
                    ('SC-066', 'documente', "Le calcul se loue entre rivaux américains ; aucun acteur européen n'apparaît dans ces contrats.")]),
    dict(cle='ibt', url=IBT, titre="'Actually Online Right Now': Elon Musk Rejects Future Hardware Promises in NVIDIA GB300 Rental Plea",
         auteurs='Nica Marie Virtudazo', institutions='International Business Times UK', date_publication='2026-12-06',
         type="article de presse (relais de publications sur X)", langue='anglais', perimetre_geographique='États-Unis / mondial',
         methodologie="Article citant mot pour mot des publications de SemiAnalysis (4/12/2026) et d'Elon Musk (5/12/2026) sur X ; publications non lues directement.",
         conclusions="[déclaré] SpaceX cherche à louer des GPU GB300 déjà en service pour faire tourner Grok, afin de réserver la part non louée de Colossus 2 à l'entraînement. [déclaré] Selon SemiAnalysis, les prix des contrats de location B300 et GB300 ont baissé de 10 % sur un mois en novembre 2026 ; selon Musk, ils montent pour les grands blocs bien reliés et baissent pour les blocs de moins de 5 000 GPU.",
         limites="Publications sur X relayées par la presse ; aucun prix, volume ni durée donnés par Musk ; le chiffre de SemiAnalysis n'est pas accompagné de sa méthode.",
         acteurs='ACT-ENT-X | ACT-FOURN-CALCUL', statut='acquis (article lu ; publications X citées par l\'article)',
         quanti=[
            dict(grandeur='Évolution des prix des contrats de location de GPU B300 et GB300', valeur='-10', unite='% sur un mois', periode='novembre 2026',
                 territoire='mondial', nature='déclaré (source tierce : SemiAnalysis via IBTimes UK)', passage='GPU rental contract prices for B300s and GB300s eased 10% MoM in November'),
         ],
         passages_conclusions=['desperately want to rent AI/SI compute for Grok inference, so that we can focus all unrented Colossus 2 on training',
                               'SpaceX is seeing GPU rental prices increase significantly for large blocks of GPUs with high-quality networking',
                               'Prices are decreasing for small blocks of GPUs below ~5000',
                               "it only matters if you have GB300s that are actually online right now"],
         scenarios=[('SC-068', 'nuance', "Le loueur de calcul cherche lui-même à louer : la rareté porte sur le calcul déjà en service, pas sur le matériel promis."),
                    ('SC-115', 'nuance', "Premier recul mensuel des prix de location relevé par SemiAnalysis, mais pas pour les grands blocs selon Musk : signal ambigu.")]),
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
    for k in ('s1a', 'fwp', 'ibt'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    EXP = racine + 'dist/exports-v13/'
    T = {t: lire(EXP + t + '.csv') for t in ('documents', 'donnees_quantitatives', 'documents_scenarios')}
    sc_ids = {s['id'] for s in json.load(open(racine + 'referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
    urls = {r['url'] for r in T['documents'][2]}
    n = max(int(r['document'].split('-')[-1]) for r in T['documents'][2])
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
        "Location de calcul : contrats SpaceX-Anthropic (1,25 Md$/mois) et SpaceX-Google (920 M$/mois) lus dans les dépôts SEC ; demande de GB300 de Musk et prix de location (SemiAnalysis) via IBTimes UK.",
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
