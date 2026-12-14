"""13/12/2026 : projection « AECI 300 fin 2028 » (Anthropic Institute, document de travail 2026-04 du 10/12/2026) et lectures comparables.
Point de départ : une capture (graphique « Future paths of AI capabilities ») partagée par Clément ; la source citée est le document
primaire, pas la capture. Projection d'un modèle, pas une mesure : versée comme scénario externe, avec ses limites et trois lectures
d'autres auteurs (Garicano et Imas ; Cunningham et al. ; Pachocki, OpenAI). Passages contrôlés mot pour mot, empreintes dans CONTROLE.json.
Réutilise les fonctions de veille-2026-12-12-gout-recherche (relier, completer_pages) en remplaçant ses constantes. Idempotent.
Aucune probabilité, aucun rang ni verdict modifié (assertion).
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-13-aeci-300/integrer_aeci_300.py --dossier <textes> [--ecrire]
  <textes> : paper.txt (PDF converti), imas.html.txt, cunningham.html.txt, pachocki.html.txt (texte extrait des pages).
Puis : python3 -I echanges/entrants/veille-2026-12-13-aeci-300/pages_en.py
"""
import argparse, csv, hashlib, importlib.util, io, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', ICI + '/../veille-2026-12-12-gout-recherche/integrer_gout_recherche.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

DATE = '2026-12-13'
UA = 'https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf'
UB = 'https://aleximas.substack.com/p/are-we-approaching-an-intelligence'
UC = 'https://arxiv.org/abs/2609.15802'
UD = 'https://openai.com/index/perplexity-and-intelligence/'

DOCS = [
    dict(fichier='paper.txt', url=UA, titre='Recursive Self-Improvement and the Pace of AI Progress (The Anthropic Institute Working Paper 2026-04)',
         auteurs='Charles I. Jones | Johannes Hermle | Benjamin F. Jones | Anton Korinek | Christopher Tonetti | Peter McCrory',
         institutions='The Anthropic Institute (Anthropic) | Stanford GSB', date_publication='2026-12-10',
         type="document de travail d'économistes d'un laboratoire d'IA (non relu par des pairs ; avis des auteurs, pas d'Anthropic)", langue='anglais',
         perimetre_geographique='mondial (modèles de pointe, données Anthropic)',
         methodologie=("Modèle économique de croissance par la R&D (moyens de recherche, idées de plus en plus difficiles à trouver, automatisation, "
                       "maillons faibles) calibré sur l'accélération de l'indice AECI, version Anthropic de l'Epoch Capabilities Index d'Epoch AI. "
                       "216 cas (108 à part du calcul constante, 108 à part croissante) plus 3 exemples de progrès inégal, obtenus en faisant varier "
                       "des paramètres mal connus ; robustesse testée sur 1 000 rééchantillonnages des évaluations."),
         conclusions=("[mesuré par le laboratoire] AECI d'environ 186 ; pente de 32 points par an depuis octobre 2025 contre 15 avant. "
                      "[projection, pas une probabilité] L'AECI dépasse 300 fin 2028 dans 69 % des 216 cas (44 % à part du calcul constante, "
                      "94 % à part croissante ; 1 exemple sur 3 en progrès inégal) ; 39 % à 96 % selon l'incertitude de mesure. "
                      "[projection] Un gel des moyens de recherche dès janvier 2027 décale le seuil d'environ un an en médiane ; attendre 1 à 3 mois "
                      "avant d'utiliser un nouveau modèle pour la recherche le décale de 3 à 9 mois. [avis subjectif des auteurs] Plus d'une chance "
                      "sur deux que, sans freinage, l'IA dépasse largement les meilleurs humains sur la plupart des tâches cognitives fin 2028."),
         limites=("Indice construit par le laboratoire sur des évaluations non tirées au hasard, plus faciles à faire progresser en code, "
                  "mathématiques et énigmes ; fonction de production des idées supposée stable et extrapolée ; « l'intelligence n'est pas le PIB » "
                  "(expériences réelles, autorisations) ; aucun freinage supposé ; parts de cas issues d'une grille de paramètres, pas des probabilités ; "
                  "auteurs salariés du laboratoire mesuré."),
         acteurs='ACT-LAB-ANTHROPIC', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Part des cas modélisés où l'indice AECI dépasse 300 fin 2028, sans freinage (grille de paramètres, pas une probabilité)",
                      valeur='69 (39 à 96 selon l\'incertitude de mesure)', unite='%', territoire='mondial (modèles de pointe)', periode='2026-2028',
                      nature='projection (modèle)', passage='around 186 today, exceeds 300 by the end of 2028 in 69 percent of the cases we examine'),
                 dict(grandeur="Pente de l'indice AECI de la frontière depuis octobre 2025 (environ 15 points par an avant)",
                      valeur='32', unite='points par an', territoire='mondial (modèles Anthropic)', periode='octobre 2025 - décembre 2026',
                      nature='mesuré (indice du laboratoire)', passage='Since then, the slope has more than doubled, to 32 points per year'),
                 dict(grandeur="Report médian du seuil AECI 300 par un gel des moyens de recherche à partir de janvier 2027",
                      valeur='environ 12 (3 dans les cas explosifs)', unite='mois', territoire='mondial (modèles de pointe)', periode='2027-2030',
                      nature='projection (modèle)', passage='a freeze of inputs postpones an AECI of 300 by a median of about one year, but by only about 3 months in the explosive cases')],
         passages=['The AECI exceeds 300 by the end of 2028 in 39 percent of the 216 cases at the lower end and in 96 percent at the upper end',
                   'reflect our grid of parameter values and are not probabilities',
                   'there is a better than even chance that by the end of 2028, AI will be vastly more capable than the best humans at most cognitive tasks',
                   'Third, intelligence is not GDP', 'Progress may be much easier in verifiable domains like coding, math, and puzzles than elsewhere',
                   'This number is obviously so far outside the range of current benchmarks as to be almost meaningless',
                   'waits of 1, 2, and 3 months postpone an AECI of 300 by a median of about 3, 6, and 9 months'],
         scenarios=[('SC-001', 'renforce', "Projection d'un modèle calibré sur l'accélération mesurée : AECI 300 fin 2028 dans 69 % des cas étudiés, sans freinage (pas une probabilité)."),
                    ('SC-005', 'renforce', "Modèle de l'auto-amélioration récursive : la boucle IA → recherche en IA peut emballer les capacités avant une automatisation complète.")]),
    dict(fichier='imas.html.txt', url=UB, titre='Are We Approaching an Intelligence Explosion?', auteurs='Luis Garicano | Alex Imas',
         institutions='Ghosts of Electricity (Substack, à titre personnel)', date_publication='2026-11-13',
         type='analyse économique publiée en ligne (non relue par des pairs)', langue='anglais', perimetre_geographique='mondial (données publiques d\'Anthropic)',
         methodologie=("Exercice à la Bloom et al. (« les idées deviennent-elles plus difficiles à trouver ? ») sur les dépenses de R&D et les effectifs "
                       "techniques d'Anthropic tirés de ses documents publics, rapportés à l'accélération de son indice de capacités."),
         conclusions=("[calcul comptable] Capacités 1,91 fois plus rapides après octobre 2025, mais R&D multipliée par 6,19 et effectifs techniques "
                      "par 3,10 : gain de capacité par dollar en baisse d'environ 69 %, par employé-année de 38 %. [conclusion des auteurs] Pas au milieu "
                      "d'une explosion d'intelligence, sans exclure qu'elle approche."),
         limites="Calcul comptable, sans causalité (dit par les auteurs) ; données d'un seul laboratoire ; ne dit presque rien du moment où l'IA ferait l'essentiel de la recherche.",
         acteurs='ACT-LAB-ANTHROPIC', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Variation du gain de capacité par dollar de R&D chez Anthropic après octobre 2025",
                      valeur='-69', unite='%', territoire='mondial (Anthropic)', periode='2025-2026', nature='calcul comptable',
                      passage='So measured capability gains per dollar fell by approximately 69%, and measured gains per technical employee-year decreased by 38%')],
         passages=['our analysis does not rule out that we are approaching an intelligence explosion; it suggests that we are not in the middle of one',
                   'These figures are accounting; nothing causal can be inferred'],
         scenarios=[('SC-001', 'nuance', "Sur les mêmes données, l'accélération coûte de plus en plus cher : pas d'explosion en cours selon ce calcul."),
                    ('SC-005', 'nuance', "Les idées deviennent plus difficiles à trouver : l'accélération vient surtout de l'argent investi, pas d'une boucle auto-entretenue.")]),
    dict(fichier='cunningham.html.txt', url=UC, titre='The Economics of Recursive Self-Improvement',
         auteurs='Tom Cunningham | Lukas Althoff | Basil Halperin | Brian Jabarian | Andrew Koh | Arjun Ramani | Phil Trammell | Parker Whitfill | Cheryl Wu',
         institutions='', date_publication='2026-09-14', type='prépublication arXiv (econ.GN, non relue par des pairs)', langue='anglais', perimetre_geographique='mondial',
         methodologie="Modèles en graphes de rétroaction de la R&D en IA ; distinction capacités « étroites » et « larges » ; calibrage approximatif sur les données existantes.",
         conclusions="[calcul approximatif] Les boucles de rétroaction ne sont pas encore assez fortes pour une accélération auto-entretenue, mais semblent se renforcer.",
         limites="Résumé lu seulement ; calibrage approximatif selon les auteurs.", acteurs='', statut='acquis (résumé lu)', quanti=[],
         passages=['feedback loops are not currently strong enough to generate a self-sustaining acceleration, though they appear to be strengthening'],
         scenarios=[('SC-005', 'nuance', "Les boucles IA → recherche se renforcent mais ne sont pas encore auto-entretenues.")]),
    dict(fichier='pachocki.html.txt', url=UD, titre='Perplexity and Intelligence', auteurs='Jakub Pachocki', institutions='OpenAI', date_publication='2026-11-22',
         type="billet du directeur scientifique d'un laboratoire d'IA", langue='anglais', perimetre_geographique='mondial (modèles OpenAI)',
         methodologie="Lecture de l'évolution de la perplexité (erreur de prédiction de texte) des modèles internes d'OpenAI.",
         conclusions=("[mesuré par le laboratoire] Forte accélération en 2026, attribuée surtout à la recherche et au calcul investis de longue date, "
                      "en plus petite part à l'automatisation. [avis] « Dès 2027 », une avalanche d'avancées fondamentales en préentraînement est "
                      "envisageable. [proposition] Des limites communes entre laboratoires, fondées sur la perplexité."),
         limites="Données internes non publiées en détail ; lien entre perplexité et tâches concrètes encore faible (dit par l'auteur).",
         acteurs='ACT-LAB-OPENAI', statut='acquis (texte intégral lu)', quanti=[],
         passages=['We attribute it mostly to the outcomes of long term research and compute investments, and only in a smaller part to automation',
                   'as soon as 2027 we could conceivably see a similar avalanche of fundamental pretraining advancements',
                   'I further propose common limits , based on perplexity and other measurements'],
         scenarios=[('SC-001', 'documente', "Un autre laboratoire voit aussi une forte accélération en 2026 et juge possible une avalanche d'avancées dès 2027."),
                    ('SC-005', 'nuance', "Chez OpenAI, l'accélération de 2026 viendrait surtout des investissements, l'automatisation n'en expliquant qu'une plus petite part.")]),
]

SRC = "Jones, Hermle, Jones, Korinek, Tonetti, McCrory, Anthropic Institute, document de travail 2026-04 (10/12/2026)"
S1A = ("2026-12-13 · Projection, pas une mesure : dans un modèle économique publié par des économistes d'Anthropic, l'indice de capacités AECI "
       "(version Anthropic de l'indice d'Epoch AI : environ 186 aujourd'hui, +32 points par an depuis octobre 2025 contre +15 avant) dépasse 300 "
       "fin 2028 dans 69 % des 216 cas étudiés (44 % si le poids du calcul reste stable, 94 % s'il augmente). Ces parts reflètent la grille de "
       "paramètres et ne sont pas des probabilités ; avis des auteurs : plus d'une chance sur deux que, sans freinage, l'IA dépasse largement "
       "les meilleurs humains sur la plupart des tâches cognitives fin 2028. — " + SRC)
S1D = ("2026-12-13 · Chez OpenAI aussi, forte accélération en 2026 ; son directeur scientifique juge qu'« dès 2027 » une avalanche d'avancées "
       "fondamentales en préentraînement est envisageable, et propose des limites communes entre laboratoires. — Jakub Pachocki, OpenAI (22/11/2026)")
S5A = ("2026-12-13 · Projection d'économistes d'Anthropic (modèle de l'auto-amélioration récursive) : sans freinage, l'indice AECI passe de 186 "
       "à plus de 300 fin 2028 dans 69 % des 216 cas de leur grille (pas des probabilités). À 300, l'horizon des tâches logicielles réussies une "
       "fois sur deux passerait d'environ une semaine de travail humain à plus de 100 000 ans, chiffre que les auteurs jugent eux-mêmes presque "
       "dénué de sens. Attendre 1 à 3 mois avant d'utiliser un nouveau modèle pour la recherche décale ce seuil de 3 à 9 mois en médiane. — " + SRC)
CA = ("2026-12-13 · Limites de la projection AECI 300 : indice construit par le laboratoire sur des évaluations non tirées au hasard, plus "
      "faciles à faire progresser en code et en mathématiques ; selon l'incertitude de mesure, la part des cas à 300 fin 2028 va de 39 % à 96 % ; "
      "un gel des moyens de recherche dès janvier 2027 la décale d'environ un an en médiane ; « l'intelligence n'est pas le PIB » : expériences "
      "réelles et autorisations restent des goulots. — " + SRC)
CB = ("2026-12-13 · Lecture contraire sur les mêmes données d'Anthropic : progrès 1,91 fois plus rapide après octobre 2025, mais dépenses de "
      "R&D multipliées par 6,19 et effectifs techniques par 3,10, donc gain de capacité par dollar en baisse d'environ 69 % ; les auteurs "
      "concluent que nous ne sommes pas au milieu d'une explosion d'intelligence, sans exclure qu'elle approche. — Luis Garicano et Alex Imas (13/11/2026)")
CC = ("2026-12-13 · Selon un calcul approximatif de neuf économistes, les boucles de rétroaction de l'IA sur sa propre recherche ne sont pas "
      "encore assez fortes pour une accélération auto-entretenue, mais semblent se renforcer. — Cunningham et al., arXiv 2609.15802 (14/09/2026)")
CD = ("2026-12-13 · Chez OpenAI, la forte accélération de 2026 est attribuée surtout à la recherche et au calcul investis de longue date, et "
      "en plus petite part à l'automatisation. — Jakub Pachocki, OpenAI (22/11/2026)")

src = lambda u, a, t, d, n: {'url': u, 'author': a, 'title': t, 'date': d, 'reading': 'primaire', 'consulted': DATE, 'note': n}
SA = src(UA, 'Jones, Hermle, Jones, Korinek, Tonetti, McCrory (Anthropic Institute)', 'Recursive Self-Improvement and the Pace of AI Progress', '2026-12-10',
         'Lu en entier (PDF). Projection d\'un modèle : les parts de cas ne sont pas des probabilités.')
SB = src(UB, 'Luis Garicano, Alex Imas', 'Are We Approaching an Intelligence Explosion?', '2026-11-13', 'Lu en entier.')
SC = src(UC, 'Cunningham et al.', 'The Economics of Recursive Self-Improvement', '2026-09-14', 'Résumé lu.')
SD = src(UD, 'Jakub Pachocki (OpenAI)', 'Perplexity and Intelligence', '2026-11-22', 'Lu en entier.')

AJOUTS = {
    'SC-001': {'signals': [S1A, S1D], 'counterevidence': [CA, CB], 'sources': [SA, SB, SD]},
    'SC-005': {'signals': [S5A], 'counterevidence': [CA, CB, CC, CD], 'sources': [SA, SB, SC, SD]},
}
g.DATE = DATE
g.DATE_LONG = ('13 décembre 2026', '13 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-13'
g.PAR = "Claude (Anthropic), vérification demandée par Clément le 13/12/2026, par PR"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (projection AECI 300 fin 2028 et lectures contraires)'
g.RESUME = ("SC-001, SC-005 : projection d'économistes d'Anthropic (AECI 300 fin 2028 dans 69 % des cas, pas une probabilité), avec ses limites "
            "et trois lectures d'autres auteurs (Garicano et Imas, Cunningham et al., Pachocki d'OpenAI). Aucune probabilité changée.")
g.OBJET = ("Projection « AECI 300 fin 2028 » (Anthropic Institute, 10/12/2026 : 69 % des cas, pas une probabilité) et lectures contraires "
           "(Garicano et Imas : gain par dollar en baisse de 69 % ; Cunningham et al. ; Pachocki, OpenAI).")


def verser(dossier, racine, ecrire):
    EXP = racine + 'dist/exports-v13/'
    T = {t: g.lire(EXP + t + '.csv') for t in ('documents', 'donnees_quantitatives', 'documents_scenarios')}
    sc_ids = {s['id'] for s in json.load(open(racine + 'referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
    urls = {r['url'] for r in T['documents'][2]}
    n = max(int(r['document'].split('-')[-1]) for r in T['documents'][2])
    ajout = {t: [] for t in T}; controle = []
    for d in DOCS:
        t = open(os.path.join(dossier, d['fichier']), encoding='utf-8').read()
        ps = [q['passage'] for q in d['quanti']] + d['passages']
        for p in ps:
            assert p in t, (d['fichier'], p)
        controle.append({'url': d['url'], 'lue_le': DATE, 'sha256_texte_extrait': hashlib.sha256(t.encode('utf-8')).hexdigest(), 'passages_retrouves': ps})
        if d['url'] in urls:
            print('déjà présent :', d['url']); continue
        n += 1; did = 'DOC-VEI-%04d' % n
        for s, lien, ex in d['scenarios']:
            assert s in sc_ids, s
            ajout['documents_scenarios'].append(dict(document=did, scenario=s, lien=lien, explication=ex))
        for q in d['quanti']:
            ajout['donnees_quantitatives'].append(dict(document=did, territoire=q['territoire'], passage_verifie='oui',
                **{k: q[k] for k in ('grandeur', 'valeur', 'unite', 'periode', 'nature', 'passage')}))
        ajout['documents'].append(dict(document=did, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'], date_publication=d['date_publication'],
            url=d['url'], type=d['type'], langue=d['langue'], perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'],
            conclusions_principales=d['conclusions'], limites_methodologiques=d['limites'], acteurs_associes=d['acteurs'],
            scenarios_associes=' | '.join(sorted({s for s, _, _ in d['scenarios']})), statut_acces=d['statut'],
            date_derniere_verification=DATE, familles_de_veille=g.FAM))
        print(did, d['titre'][:60])
    print(json.dumps({k: len(v) for k, v in ajout.items()}, ensure_ascii=False))
    if not ecrire or not ajout['documents']:
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t, rows in ajout.items():
        src_, champs, anciens = T[t]
        tout = anciens + [{c: r.get(c, '') for c in champs} for r in rows]
        with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src_ else '\n'); w.writeheader(); w.writerows(tout)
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
        k[t] = k.get(t, []) + [{c: r.get(c, '') for c in T[t][1]} for r in rows]
    if g.FAM not in k['meta']['familles']:
        k['meta']['familles'].append(g.FAM)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': g.FAM, 'objet': g.OBJET,
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(ICI + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


class A: pass


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
