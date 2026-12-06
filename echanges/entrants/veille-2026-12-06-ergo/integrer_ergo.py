"""6/12/2026 : Amazon Ergo, premier modèle à poids ouverts d'Amazon (1 100 milliards de paramètres, publié le 1er décembre 2026).
Lu en source primaire : fiche Hugging Face (README) et licence. Ajoute le document DOC-VEI-0389, cinq grandeurs contrôlées mot pour mot
dans ces deux pièces, trois liens à des scénarios (SC-027, SC-061, SC-146) et les signaux correspondants (pages FR et EN).
Le relevé des dérivés « non censurés » est une observation de la liste publique Hugging Face le 6/12 (noms de dépôts), pas une mesure d'effet.
Aucune probabilité, aucun rang ni verdict modifié. Idempotent.
Usage, depuis la racine du dépôt : python3 -I echanges/entrants/veille-2026-12-06-ergo/integrer_ergo.py --readme <README.md> --licence <LICENSE.md> [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os

DOC = 'DOC-VEI-0389'
D = '2026-12-06'
FAM = 'ERGO-2026-12-06'
PAR = "Claude (Anthropic), vérification demandée par Clément le 06/12/2026, par PR"
URL = 'https://huggingface.co/Amazon-FMR/Ergo'
SOURCE = "Amazon Ergo — model card (README) et Amazon Ergo Open-Weights License (Amazon Frontier Model Research, 2026-12-01 ; DOC-VEI-0389)"

FICHE = {
    'document': DOC,
    'titre': 'Amazon Ergo — model card (README) et Amazon Ergo Open-Weights License',
    'auteurs': 'Amazon Frontier Model Research (FMR)',
    'institutions': 'Amazon (États-Unis)',
    'date_publication': '2026-12-01',
    'url': URL,
    'doi': '',
    'type': "fiche technique d'entreprise (modèle à poids ouverts)",
    'langue': 'en',
    'perimetre_geographique': 'États-Unis (laboratoire) / mondial',
    'methodologie': "Scores auto-évalués par Amazon (« our runs »), certains repris de classements publics indépendants (marqués †) ; trois bancs internes (FMR-Bench) ; comparaison avec des modèles à poids ouverts seulement (Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Nemotron 3 Ultra…), aucun modèle fermé.",
    'population_etudiee': "Modèles d'IA à poids ouverts",
    'conclusions_principales': "[déclaré par une entreprise] Amazon publie le 1er décembre 2026 son premier modèle à poids ouverts : 1 100 milliards de paramètres (55 milliards actifs par jeton), spécialisé code et agents, gratuit, utilisable commercialement, modifiable et redistribuable ; Jeff Bezos l'a présenté lui-même. | [déclaré] Dans le tableau d'Amazon lui-même, le chinois Kimi K3.1 Pro reste devant sur 8 des 9 bancs publics ; Ergo n'est premier que sur FrontierSWE v2 et sur les trois bancs internes d'Amazon. Amazon reconnaît qu'il reste derrière les meilleurs modèles fermés au premier essai. | [constat] La licence n'est pas une licence libre classique : au-delà de 20 millions de dollars de chiffre d'affaires, revendre l'accès au modèle (modèle en service) exige un contrat avec Amazon ; contourner les garde-fous est interdit. | [constaté sur Hugging Face le 6/12] Cinq jours après la sortie, au moins 17 dépôts publics portent un nom de version « non censurée » ou « abliterated » d'Ergo, malgré l'interdiction de la licence ; effet réel non mesuré.",
    'limites_methodologiques': "Déclaré par l'entreprise ; bancs choisis par Amazon, harnais non publiés dans la fiche ; pas de comparaison avec Claude ni GPT. Mesure indépendante d'Artificial Analysis rapportée par la presse (heise, 02/12/2026, lecture secondaire) : 277 jetons par seconde contre plus de 400 annoncés, 2e sur 35 modèles ouverts de taille comparable. Le relevé des dépôts « non censurés » repose sur leurs noms, pas sur un test de leur contenu.",
    'incertitudes': "Le rapport de sécurité (« Ergo Frontier Model Safety Report ») est annoncé mais pas encore publié au 6/12/2026.",
    'sources_contradictoires': "Une partie de la presse parle de modèle « open source » ; Amazon et la licence disent « poids ouverts », sans données ni procédé d'entraînement complets.",
    'acteurs_associes': '',
    'scenarios_associes': 'SC-027 | SC-061 | SC-146',
    'statut_acces': 'acquis (fiche et licence lues en entier)',
    'transcription': '',
    'conditions_reutilisation': '',
    'date_derniere_verification': D,
    'familles_de_veille': FAM,
    'sha256_piece': '',
}
BASE = dict(document=DOC, territoire='mondial (poids publiés)', nature='déclaré par une entreprise', passage_verifie='oui')
QUANTI = [
    dict(grandeur="Taille d'Amazon Ergo (paramètres totaux, puis actifs par jeton)", valeur='1 100 milliards ; 55 milliards', unite='paramètres', periode='1er décembre 2026',
         passage='Ergo is a 1.1 trillion parameter mixture-of-experts model with 55 billion active parameters', piece='readme'),
    dict(grandeur="Score d'Amazon Ergo sur DeepSWE (code agentique)", valeur='74,2', unite='% (pass@1)', periode='décembre 2026',
         passage='74.2% on DeepSWE', piece='readme'),
    dict(grandeur="Prix d'Amazon Ergo sur Amazon Bedrock", valeur='1 ; 3', unite='dollars par million de jetons (entrée ; sortie)', periode='décembre 2026',
         passage='at $1 per million input tokens, $0.03 per million cached input tokens, and $3 per million output tokens', piece='readme'),
    dict(grandeur="Taille de téléchargement des poids d'Amazon Ergo (MXFP4, puis BF16)", valeur='626 ; 2 220', unite='Go', periode='décembre 2026',
         passage='| 626 GB |', piece='readme'),
    dict(grandeur="Seuil de chiffre d'affaires au-delà duquel revendre l'accès à Ergo exige un contrat avec Amazon", valeur='20', unite='millions de dollars sur 12 mois', periode='licence du 1er décembre 2026',
         passage='aggregate gross revenue of Licensee and its affiliates exceeds US$20,000,000', piece='licence'),
]
CONTROLES_SUPPL = [('readme', '| 2.22 TB |'), ('readme', 'Trails the strongest closed models'), ('readme', '<tr><td><b>Release date</b></td><td>December 1, 2026</td></tr>'),
                   ('licence', 'to intentionally circumvent safety measures or model alignment')]
LIENS = [
    dict(scenario='SC-027', lien='renforce', explication="Amazon publie en poids ouverts, gratuitement et pour un usage commercial, un modèle de code de 1 100 milliards de paramètres qui déclare 74,2 sur DeepSWE ; licence propre, contrat exigé au-delà de 20 M$ de chiffre d'affaires pour revendre l'accès."),
    dict(scenario='SC-061', lien='nuance', explication="Premier grand modèle ouvert américain présenté comme réponse aux modèles chinois, mais le tableau d'Amazon lui-même place Kimi K3.1 Pro devant sur 8 des 9 bancs publics."),
    dict(scenario='SC-146', lien='renforce', explication="Un agent de code ouvert proche du niveau des meilleurs modèles est proposé à 1 $ / 3 $ par million de jetons et plus de 400 jetons par seconde (annoncé ; 277 mesurés par Artificial Analysis selon heise)."),
]
SIGNAUX = {
    'SC-027': ["2026-12-06 · États-Unis, déclaré : Amazon publie Ergo (1er décembre 2026), 1 100 milliards de paramètres en poids ouverts, gratuit et utilisable commercialement ; licence propre (contrat exigé au-delà de 20 M$ de chiffre d'affaires pour revendre l'accès, contournement des garde-fous interdit). Cinq jours après, au moins 17 dépôts Hugging Face se présentent comme des versions « non censurées » (relevé des noms le 6/12, effet non mesuré). — " + SOURCE],
    'SC-061': ["2026-12-06 · États-Unis face à la Chine, déclaré : Amazon Ergo est présenté comme le meilleur modèle ouvert américain pour le code, mais dans le tableau d'Amazon lui-même Kimi K3.1 Pro (Moonshot) reste devant sur 8 des 9 bancs publics (DeepSWE 77,9 contre 74,2). — " + SOURCE],
    'SC-146': ["2026-12-06 · Déclaré : Amazon Ergo, agent de code ouvert, annonce 74,2 sur DeepSWE (le score que la fiche de Kimi attribue à Claude Opus 5.5, harnais différents) pour 1 $ / 3 $ par million de jetons ; Amazon reconnaît qu'il reste derrière les meilleurs modèles fermés au premier essai. — " + SOURCE],
}
TITRES = ('Signaux à surveiller', 'Signals to watch')


def lire_csv(f):
    src = open(f, encoding='utf-8', newline='').read()
    return next(csv.reader(io.StringIO(src), delimiter=';')), list(csv.DictReader(io.StringIO(src), delimiter=';'))


def ecrire_csv(f, champs, lignes):
    with open(f, 'w', encoding='utf-8', newline='') as h:
        w = csv.DictWriter(h, fieldnames=champs, delimiter=';', lineterminator='\r\n'); w.writeheader(); w.writerows(lignes)


def page(f, ajouts):
    h = open(f, encoding='utf-8').read(); h0 = h
    for t in TITRES:
        tag = '<h3>%s</h3>' % t
        if tag not in h:
            continue
        bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in ajouts if html.escape(v, quote=True) not in h)
        if bloc:
            i = h.find(tag) + len(tag)
            fin = min(x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0)
            h = h[:fin] + bloc + h[fin:]
    if h != h0:
        open(f, 'w', encoding='utf-8').write(h)
    return h != h0


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--readme', required=True); ap.add_argument('--licence', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    pieces = {'readme': open(a.readme, encoding='utf-8').read(), 'licence': open(a.licence, encoding='utf-8').read()}
    for p, s in [(q['piece'], q['passage']) for q in QUANTI] + CONTROLES_SUPPL:
        assert s in pieces[p], s
    print('passages retrouvés :', len(QUANTI) + len(CONTROLES_SUPPL))
    if not a.ecrire:
        return
    K = R + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    if any(d['document'] == DOC for d in k['documents']):
        print('déjà intégré'); return
    assert all(d['document'] < DOC for d in k['documents'] if d['document'].startswith('DOC-VEI-')), 'identifiant déjà pris : choisir le suivant'
    # exports CSV
    E = R + 'dist/exports-v13/'
    c, l = lire_csv(E + 'documents.csv'); l.append({x: FICHE.get(x, '') for x in c}); ecrire_csv(E + 'documents.csv', c, l)
    qs = [dict(BASE, **{x: v for x, v in q.items() if x != 'piece'}) for q in QUANTI]
    c, l = lire_csv(E + 'donnees_quantitatives.csv'); l += [{x: q.get(x, '') for x in c} for q in qs]; ecrire_csv(E + 'donnees_quantitatives.csv', c, l)
    ls = [dict(document=DOC, **x) for x in LIENS]
    c, l = lire_csv(E + 'documents_scenarios.csv'); l += [{x: r.get(x, '') for x in c} for r in ls]; ecrire_csv(E + 'documents_scenarios.csv', c, l)
    # nombres de lignes (même méthode que integrer_calcul_spacex.py)
    fichiers = json.load(open(E + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(E + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t in ('documents', 'donnees_quantitatives', 'documents_scenarios'):
        n = len(lire_csv(E + t + '.csv')[1])
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = n
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(n)
    json.dump(fichiers, open(E + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(E + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    # base de connaissances
    k['documents'].append(FICHE); k['donnees_quantitatives'] += qs; k['documents_scenarios'] += ls
    if FAM not in k['meta'].get('familles', [FAM]):
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': D, 'famille': FAM, 'objet':
        "Amazon Ergo (DOC-VEI-0389), premier modèle à poids ouverts d'Amazon, 1 100 milliards de paramètres, lu en source primaire (fiche et licence).",
        'controle_des_passages': {'passage retrouvé': len(QUANTI) + len(CONTROLES_SUPPL)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # scénarios : signaux et source secondaire, sans toucher rang, probabilité ni suivi
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8')); S = {e['id']: e for e in data['entries']}
    avant = {i: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for i, e in S.items()}
    for sid, sig in SIGNAUX.items():
        e = S[sid]
        e['signals'] += sig
        e['secondary_sources'].append({'url': URL, 'author': 'Amazon Frontier Model Research', 'title': FICHE['titre'], 'date': '2026-12-01',
                                       'reading': 'primaire', 'consulted': D, 'note': 'Vérification du 6 décembre 2026, lu en source primaire (DOC-VEI-0389) : %s le scénario. Fiche : exports-v13/documents.csv.' % next(x['lien'] for x in LIENS if x['scenario'] == sid)})
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, secondary_sources (Amazon Ergo)'})
    data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                              'summary': 'SC-027, SC-061 et SC-146 : Amazon Ergo (poids ouverts, 1 100 milliards de paramètres, 1er décembre 2026) relié. Aucune probabilité changée.'})
    assert avant == {i: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for i, e in S.items()}
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, sig in SIGNAUX.items() for rel in ('scenarios/', 'en/scenarios/') if page(R + 'dist/' + rel + sid.lower() + '.html', sig)]
    json.dump({'pieces': {'readme': URL + '/blob/main/README.md', 'licence': URL + '/blob/main/LICENSE.md'}, 'lues_le': D,
               'sha256': {p: hashlib.sha256(t.encode('utf-8')).hexdigest() for p, t in pieces.items()},
               'passages_retrouves': [q['passage'] for q in QUANTI] + [s for _, s in CONTROLES_SUPPL]},
              open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('écrit ; pages :', pages)


if __name__ == '__main__':
    main()
