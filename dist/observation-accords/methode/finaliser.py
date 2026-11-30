# -*- coding: utf-8 -*-
"""Registre de branche, notes, contrôles. Usage : python3 finaliser.py DOSSIER_TRAVAIL DOSSIER_LIVRAISON"""
import sys, os, re, json, csv, collections, datetime
W, OUT = sys.argv[1], sys.argv[2]
A = json.load(open(os.path.join(W, 'assemblage.json'), encoding='utf-8')); COUV = json.load(open(os.path.join(W, 'dep/couverture.json'), encoding='utf-8'))
REG = list(csv.DictReader(open(os.path.join(OUT, 'REGISTRE-ACCORDS-ENTREPRISE.csv'), encoding='utf-8'), delimiter=';'))
# ---- branche
T = json.load(open(os.path.join(W, 'kali/kali_textes.json'), encoding='utf-8')); KC = T['compte']; T = T['textes']
KR = json.load(open(os.path.join(W, 'kali/kali_relevés.json'), encoding='utf-8')); arts = collections.defaultdict(list)
for a in KR['articles']: arts[a['texte']].append(a)
norm = lambda s: re.sub(r'\s+', ' ', (s or '').replace('\xa0', ' ').replace('’', "'")).strip()
B = []; kcit = kok = 0
for k in (0, 1):
    for f in json.load(open(os.path.join(W, f'lecture/resultats_branche{k}.json'), encoding='utf-8')):
        t = T.get(f['id'], {}); c = f.get('clause') or {}; ctrl = ''
        if c:
            kcit += 1; v = norm(c.get('citation')) in norm(' '.join(a['contenu'] for a in arts[f['id']])); kok += v; ctrl = 'retrouvée dans le texte' if v else 'NON RETROUVÉE'
        hom = str(f.get('ia', '')).lower().startswith('homonyme')
        B.append(dict(identifiant=f['id'], titre=t.get('titre', ''), niveau='branche', convention_ou_conteneur=(arts[f['id']][0]['titre_conteneur'] if arts[f['id']] else ''), nature=t.get('nature', ''), date_de_signature=t.get('date_texte', ''), etat=t.get('etat', ''), extension=t.get('extension', ''),
            url='https://www.legifrance.gouv.fr/conv_coll/id/' + f['id'], emplacement_de_l_ia=('intitulé de section' if f.get('emplacement') == 'intitulé' else 'corps du texte seulement'), le_motif_designe_l_ia=('non : ' + f['ia'] if hom else f.get('ia', '')),
            categorie_principale=('homonyme' if hom else f.get('contenu', '')), autres_contenus=' | '.join(f.get('autres') or []), clause_citee=c.get('citation', ''), repere=c.get('repere', ''), controle_de_la_citation=ctrl, famille_d_engagement=c.get('famille', ''),
            statut=('exclu : homonyme' if hom else ('exclu : ' + (c.get('nature') or 'sans obligation') if c else 'sans clause relevée')), motif=c.get('motif', ''), note=f.get('note', ''), lecture='passages d’articles contenant le motif, lus par une lecture déléguée ; texte complet non lu'))
B.sort(key=lambda x: x['date_de_signature'])
with open(os.path.join(OUT, 'REGISTRE-ACCORDS-DE-BRANCHE.csv'), 'w', encoding='utf-8', newline='') as fo:
    w = csv.DictWriter(fo, fieldnames=list(B[0].keys()), delimiter=';'); w.writeheader(); w.writerows(B)
bv = [b for b in B if b['categorie_principale'] != 'homonyme']; b2017 = [b for b in bv if b['date_de_signature'] >= '2017']
# ---- mesures tirées de la base
tot = collections.Counter()
for c in COUV['couverture'].values(): tot.update(c)
delais = []; n26 = collections.Counter()
for d in ('global', 'hebdo'):
    for l in open(os.path.join(W, d, 'meta.jsonl'), encoding='utf-8'):
        m = json.loads(l)
        try:
            s, q, p = (datetime.date.fromisoformat(m[k]) for k in ('DATE_TEXTE', 'DATE_DEPOT', 'DATE_DIFFUSION'))
            if m['DATE_TEXTE'] >= '2025-01-01': delais.append(((q - s).days, (p - q).days))
            if m['DATE_TEXTE'] >= '2026-01-01': n26[m['DATE_TEXTE'][:7]] += 1
        except Exception: pass
qa = lambda v, p: sorted(v)[int(len(v) * p)]
D = dict(n=len(delais), sd50=qa([d[0] for d in delais], .5), sd90=qa([d[0] for d in delais], .9), dp50=qa([d[1] for d in delais], .5), dp90=qa([d[1] for d in delais], .9))
vrais = [x for x in REG if x['categorie_principale'] != 'homonyme']; ret = [x for x in REG if x['statut'] == 'retenu']; dou = [x for x in REG if x['statut'] == 'douteux']
part = sum(x['publication'].startswith('partielle') for x in vrais); dep = [x for x in vrais if x['organise_des_departs'] == 'oui']; av = [x for x in REG if x['accord_initial_ou_avenant'] == 'avenant']
P = {l[0]: l for l in A['perimetres'][1:]}; RG = {l[0]: l for l in A['regles'][1:]}
fr = lambda n: f"{n:,}".replace(',', ' ')
EM = ['titre', 'intitulé d’un chapitre ou article', 'corps du texte seulement']
def tab(rows): return ['| ' + ' | '.join(str(c) for c in rows[0]) + ' |', '|' + '---|' * len(rows[0])] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows[1:]]
court = lambda x: f"`{x['identifiant']}` — {x['entite']}, {x['titre'][:70].strip()}{'…' if len(x['titre']) > 70 else ''}, signé le {x['date_de_signature']}"
L = ['# Décompte exploratoire pour `EVT-EMP-B3-V2` — 28 novembre 2026', '',
 '**Nature de ce document.** Exploration destinée à éprouver les règles de comptage de la proposition `EVT-EMP-B3-V2`. La proposition n’est ni adoptée ni estimée ; aucune probabilité nouvelle. Le seuil de 20, la date de début et les exclusions restent des choix proposés. Les 216 événements, `EVT-EMP-B3`, ses estimations et son historique ne sont pas modifiés. Aucun contact, aucune inscription, aucun achat, aucun changement du site ou du dépôt.', '',
 '## Ce qui a été fait', '',
 f"- **Base** : fichiers ouverts de la base des accords d’entreprise (DILA, jeu « ACCO »), archive globale du 8 novembre 2026 et trois archives hebdomadaires des 9, 16 et 23 novembre 2026. Consultation le 28 novembre 2026. {fr(COUV['notices'])} notices distinctes, signées de 2017 à 2026.",
 f"- **Lecture** : le texte a été lu par programme pour {fr(tot['texte_lu'])} notices ; {fr(tot['texte_non_lu'])} documents n’ont livré aucun texte (voir les blocages).",
 f"- **Recherche** : quatre motifs fixés avant la lecture (« intelligence artificielle », « IA générative », « l’IA », « (IA) »). {len(REG)} accords en contiennent au moins un ; après lecture des passages, {len(REG) - len(vrais)} sont des homonymes et {len(vrais)} parlent bien d’intelligence artificielle.",
 f"- **Lecture des passages** : pour ces {len(REG)} accords, les passages ont été lus par des lectures déléguées au même modèle, avec une grille ; {A['citations_controlees']} citations ont été contrôlées par programme dans les textes ; toutes les clauses classées « retenu » ou « douteux » sur l’emploi, le temps de travail ou les gains ont été relues par la session principale dans le texte de l’accord.",
 f"- **Branche, à part** : {fr(KC['textes'])} textes de la base des conventions et accords de branche (jeu « KALI », archive du 8 novembre 2026) ; {len(bv)} mentionnent l’IA, dont {len(b2017)} signés depuis 2017.", '',
 '## Résultat par périmètre', '', 'Un même ensemble d’accords, classé selon l’endroit où l’IA apparaît, puis selon ce que le texte en fait (une seule catégorie par accord, la plus forte).', ''] + tab(A['perimetres']) + ['',
 f"Le périmètre proposé par la V2 (titre ou intitulé) retient {P[EM[0]][3] + P[EM[1]][3]} accords sur {len(vrais)}. La plupart des accords où l’IA figure dans le titre sont des accords de méthode ou de dialogue social.", '',
 '## Cas certains et cas douteux, selon les règles', ''] + tab(A['regles']) + ['',
 '**Cas certain (1).** ' + court(ret[0]) + f". Clause {ret[0]['repere']} : « {ret[0]['clause_citee']} » {ret[0]['motif']}", '',
 '**Cas douteux (12).** L’ambiguïté est exposée, non tranchée :', ''] + [f"- {court(x)}. {x['famille_d_engagement'].capitalize()}, {x['repere']}. {x['motif']}" for x in dou] + ['',
 '## Ce que ce résultat permet de dire, et ce qu’il ne permet pas', '',
 '| Constat | Statut | Pourquoi |', '|---|---|---|',
 '| Un engagement daté sur l’emploi, rattaché à l’IA, existe dans un accord publié | **trouvé** (1 cas) | Clause relue dans le texte. Il date de juin 2025 : la date de début proposée par la V2 l’écarte. |',
 '| 20 accords répondant à la V2 parmi les accords publiés à ce jour | **non trouvé** | Recherche couvrant toute la base publiée, mais avec quatre motifs seulement et une lecture par extraits. |',
 '| Le seuil de 20 de la V2 | **non évalué** | La fenêtre proposée court jusqu’au 31 décembre 2030 ; elle a onze mois. Aucun échec ne peut être conclu. |',
 '| Les accords signés depuis l’été 2026 | **décompte incomplet** | Délais de dépôt et de diffusion : voir la méthode. Un accord cité par un autre texte manque à la base. |',
 '| Les accords non publiés, les parties occultées, les documents sans texte | **non évalué** | Hors d’atteinte de cette recherche. |',
 '| La mise en œuvre de l’engagement trouvé, et ses effets | **non évalué** | Un accord est un engagement écrit ; rien ici ne constate son application ni ne mesure un résultat. |', '',
 '## Fichiers', '',
 '- `REGISTRE-ACCORDS-ENTREPRISE.csv` : les ' + str(len(REG)) + ' accords examinés, une ligne chacun.', '- `REGISTRE-ACCORDS-DE-BRANCHE.csv` : les ' + str(len(B)) + ' textes de branche, suivis à part.',
 '- `RESULTATS-PAR-PERIMETRE.csv`, `RESULTATS-SELON-LES-REGLES.csv`, `COUVERTURE-PAR-ANNEE.csv`.', '- `METHODE.md`, `BLOCAGES.md`, `AJUSTEMENTS-PROPOSES-V2.md`.', '- `pieces/SOURCES-OFFICIELLES.csv` : passages officiels sur la publication, contrôlés par programme.', '- `methode/` : les programmes.', '',
 '## Limites', '', '- Les lectures ont été faites par le même modèle que la proposition : ce n’est ni une double lecture humaine ni une qualification juridique.',
 '- La lecture a porté sur des extraits (la section où l’IA figure, ou les paragraphes de mention) ; un engagement placé ailleurs dans l’accord, sans le mot, n’a pas été vu.', '- Aucun effectif de salariés couverts n’est donné : aucun n’est documenté dans les notices ni dans les extraits.', '']
open(os.path.join(OUT, 'LIRE-EN-PREMIER.md'), 'w', encoding='utf-8').write('\n'.join(L))
fm = dict(COUV['formats'] and [(tuple(k), v) for k, v in COUV['formats']])
M = ['# Méthode du décompte exploratoire — 28 novembre 2026', '', '## 1. Base, dates et accès', '',
 '| Élément | Valeur |', '|---|---|',
 '| Base des accords d’entreprise | Jeu « ACCO » de la DILA, `https://echanges.dila.gouv.fr/OPENDATA/ACCO/` |',
 '| Fichiers lus | `Freemium_acco_global_20261108-140000.tar.gz` (63 321 767 717 octets) ; `ACCO_20261109-064222.tar.gz` ; `ACCO_20261116-064625.tar.gz` ; `ACCO_20261123-064732.tar.gz` |',
 '| Date de consultation | 28 novembre 2026 |', f"| Notices distinctes | {fr(COUV['notices'])}, dont {COUV['doublons_de_notices']} présentes dans deux fichiers (la plus récente est gardée) |",
 '| Période couverte | Accords conclus depuis le 1er septembre 2017 (fiche de la base, repère S15), diffusés jusqu’au 23 novembre 2026 |',
 f"| Base des accords de branche | Jeu « KALI », `Freemium_kali_global_20261108-140000.tar.gz` ; {fr(KC['textes'])} textes, {fr(KC['articles'])} articles, {fr(KC['sections'])} intitulés de section. Les mises à jour postérieures au 8 novembre n’ont pas été lues. |",
 '| Légifrance | Refuse les requêtes directes (code 403). Non contourné. Les adresses du registre sont construites sur le schéma public et n’ont pas été ouvertes. |', '',
 'L’archive globale n’a pas été stockée : elle a été lue en flux, par plages parallèles (20 connexions, le débit étant d’environ 1 Mo/s par connexion), puis décompressée et parcourue en mémoire. Huit plages ont été redemandées après une coupure. Le flux a été lu jusqu’au bout sans erreur de décompression ; la DILA ne publiant pas d’empreinte, l’intégrité n’a pas pu être comparée à une référence.', '',
 '## 2. Trois dates, à ne pas confondre', '', '| Date | Champ de la notice | Sens |', '|---|---|---|', '| Signature | `DATE_TEXTE` | date de l’accord ; c’est elle qui sert aux fenêtres de ce décompte |', '| Dépôt | `DATE_DEPOT` | dépôt auprès de l’administration |', '| Publication | `DATE_DIFFUSION` | première diffusion sur Légifrance, selon la fiche de la base |', '',
 f"Mesuré sur les {fr(D['n'])} accords signés depuis le 1er janvier 2025 et déjà diffusés : de la signature au dépôt, {D['sd50']} jours en médiane et {D['sd90']} jours pour le neuvième décile ; du dépôt à la diffusion, {D['dp50']} jours en médiane et {D['dp90']} jours pour le neuvième décile. Ces délais sont sous-estimés : les accords les plus lents ne sont pas encore dans la base. Notices par mois de signature en 2026 : " + ', '.join(f"{k[5:]} : {fr(v)}" for k, v in sorted(n26.items())) + '. La chute des derniers mois tient au délai, pas à l’activité.', '',
 '## 3. Requêtes exactes', '', 'Expressions régulières appliquées au texte de chaque accord, fixées avant la lecture de l’archive globale (fichier `methode/regles.py`) :', '',
 '```', "motifs fixés (proposition V2) : intelligences?\\s+artificielles?  |  \\bIA\\s+g[ée]n[ée]rative  |  \\bl[’']IA\\b  |  \\(IA\\)      (insensible à la casse)", 'motifs élargis, comptés à part : \\bIA\\b (sensible à la casse)  |  \\bIAG\\b  |  ChatGPT|Copilot|chatbot|agents? conversationnels?  |  algorithm\\w+', '```', '',
 'Deux mentions automatiques sont retirées avant le comptage : « Le contenu généré par l’IA peut être incorrect » (texte de remplacement d’image inséré par un traitement de texte) et « Ce document a été anonymisé par une IA ».', '',
 '## 4. Possibilités de recherche et limites', '',
 '- **Fichiers ouverts** : texte intégral au format docx ou odt, notice en XML. Toute expression peut être cherchée ; c’est la voie suivie. Elle demande de lire 63 Go.', '- **Légifrance** : propose une recherche par titre, par contenu, par dates de signature ou de publication, par SIRET, par thème (repère S24, relayé par un outil de lecture). Aucune notice officielle ne décrit ses limites ; elle n’a pas été utilisée.',
 '- **Titre** : celui de la notice est saisi par le déposant ; il peut différer du titre du document. Le périmètre « titre » repose sur la notice.', '- **Intitulé** : reconnu par programme (style de titre, ligne commençant par « Article », numérotation, paragraphe court en gras), puis confirmé ou corrigé à la lecture. Sur 131 accords classés « intitulé » par le programme, la lecture en a reclassé une partie en « corps » (cellule de tableau, élément de liste).',
 '- **Thèmes de la notice** : aucun thème « intelligence artificielle » n’a été utilisé ; les thèmes n’ont pas servi au décompte.', '',
 '## 5. Chaîne de lecture', '', f"1. Programme : {len(REG)} accords contiennent un motif fixé.", '2. Lecture déléguée, avec grille : extrait de la section pour les accords à titre ou intitulé ; paragraphes de mention, avec le précédent et le suivant, pour les autres. Chaque fiche dit si le motif désigne l’IA, ce que le texte en fait, et relève toute clause touchant l’emploi, le temps de travail ou les gains.',
 f"3. Contrôle par programme : {A['citations_controlees']} citations retrouvées mot pour mot dans les textes, aucune manquante.", '4. Relecture principale : toutes les clauses « retenu » ou « douteux » des trois familles, dans le texte de l’accord ; le statut final du registre est celui de cette relecture.', '',
 'Règle de statut : **retenu** si la clause oblige l’employeur, est rattachée à l’IA par le texte et porte une date ou un chiffre, dans l’une des trois familles ; **douteux** si l’une de ces conditions prête à deux lectures ; **exclu** pour une formule d’intention, un constat, une demande syndicale, un thème de négociation à venir ; **hors périmètre** pour une garantie ferme d’un autre ordre (gouvernance, formation, usage).', '',
 '## 6. Ce qui peut être reproduit', '', '- Le téléchargement, la recherche des motifs, le classement par emplacement, les tableaux : programmes fournis, résultats identiques sur les mêmes fichiers.', '- Le contrôle des citations.', '- Pas les lectures : une autre lecture, humaine ou non, peut classer autrement. Le registre donne la clause, son repère et le motif pour que chaque ligne puisse être recontrôlée.', '- L’archive globale est remplacée périodiquement par la DILA : le fichier du 8 novembre 2026 peut ne plus être disponible.', '',
 '## 7. Ce qu’un second lecteur devrait vérifier', '', '1. Les 13 clauses retenue ou douteuses, dans le texte complet de l’accord sur Légifrance.', '2. Un échantillon des exclusions « formule d’intention » (71 accords) et « constat ou contexte » (69) : la frontière avec « douteux » est un jugement.', '3. Les accords dont l’extrait était tronqué (colonne `extrait_tronque`).',
 '4. Les accords à titre ou intitulé, en entier : un engagement peut figurer hors de la section lue.', '5. Les 56 accords où seul le sigle apparaît dans un contexte évoquant l’IA, non lus.', '6. Le rattachement des avenants (colonne `accord_lie`).', '']
open(os.path.join(OUT, 'METHODE.md'), 'w', encoding='utf-8').write('\n'.join(M))
nonlu = [(k, v) for k, v in COUV['formats'] if not k[1].startswith('lu')]
BL = ['# Blocages et lacunes — 28 novembre 2026', '', '## Ce qui peut manquer', '',
 '| Lacune | Mesure | Source ou constat |', '|---|---|---|',
 '| Accords exclus de la publication par la loi | non mesurable ici | Intéressement, participation, épargne salariale, accords de performance collective, accords fixant un plan de sauvegarde de l’emploi (repères S05, S06, S07, S13). Un engagement de partage des gains logé dans un accord d’intéressement est donc invisible. |',
 f"| Publication partielle | {fr(tot['publication_partielle'])} notices sur {fr(COUV['notices'])} portent la marque « non conforme à la version intégrale » ; {part} des {len(vrais)} accords où l’IA figure | Les parties peuvent écarter une partie de l’accord ; l’employeur peut occulter des éléments (repères S03, S04, S09). Un accord examiné porte un article sur l’IA occulté. |",
 f"| Documents sans texte | {fr(tot['texte_non_lu'])} documents : " + ' ; '.join(f"{k[0]}, {k[1]} : {fr(v)}" for k, v in nonlu) + ' | Constat du programme. Leur contenu est inconnu. |',
 '| Délai de dépôt et de diffusion | voir `METHODE.md`, section 2 | Les derniers mois de 2026 sont incomplets. |',
 '| Accord déposé tard, non déposé ou non retrouvé | au moins un cas | Un accord du 15 juin 2026 cite « l’accord relatif au dialogue social dans le cadre du développement de l’IA à la MAIF du 7 mai 2026 » (`ACCOTEXT000054652345`, §682). Aucune notice de cette entité à cette date dans la base au 23 novembre 2026. La cause n’est pas établie. |',
 '| Rupture conventionnelle collective | publiée de fait | Absente de la liste d’exclusion (repère S08) ; plusieurs accords de ce type figurent dans la base et dans le registre. Aucune page officielle lue ne le dit expressément. |',
 '| Accords de branche non étendus | non lus | La base KALI couvre les conventions étendues et « certaines » non étendues (repère S21) ; les autres sont au bulletin officiel (repère S20), non dépouillé. |',
 '| Fonction publique | hors base | Publication par l’autorité signataire, régime distinct (repère S22, relayé par un outil). |', '',
 '## Ce que les quatre motifs laissent passer', '',
 '| Cas | Nombre d’accords | Traitement |', '|---|---|---|',
 '| Sigle « IA » seul, sans aucun des quatre motifs | 487 | Non lus. Un filtre de contexte en désigne 56 comme évoquant probablement l’intelligence artificielle ; le reste est surtout fait d’homonymes (intéressement annuel, insémination artificielle, noms de sociétés, échelons de grille). |',
 '| « ChatGPT », « Copilot », « chatbot » sans aucun des quatre motifs | 74 | Non lus. |', '| « algorithme » sans aucun des quatre motifs | 716 | Non lus ; le mot couvre bien d’autres choses. |',
 '| Engagement lié à l’IA mais placé loin du mot | inconnu | La lecture a porté sur des extraits. |', '',
 '## Homonymes', '', f"{len(REG) - len(vrais)} accords sur {len(REG)} contiennent « l’IA » ou « (IA) » pour autre chose : influenza aviaire, intéressement annuel, indemnité d’astreinte ou d’attente, insémination artificielle, indice d’ancienneté, niveau I-A d’une grille, industries agroalimentaires, ingénieur d’affaires, nom d’un centre de formation. Le registre les garde, avec le statut « exclu : homonyme ».", '',
 '## Blocages d’accès', '', '- Légifrance : code 403 sur requête directe ; non contourné. Les adresses du registre ne sont pas vérifiées.', '- Sites du ministère du travail et de la Dares : contrôle anti-robot ou refus ; non contournés. Un support de la Dares sur les limites de la base n’a donc pas été lu ; rien n’en est tiré.', '- Plateforme de dépôt : certificat expiré ; non contourné.', '- Débit plafonné sur le serveur de la DILA : lecture en flux par plages parallèles.', '',
 '## Ce qui n’a pas été fait', '', '- Aucune lecture humaine. Aucune vérification de l’application des accords.', '- Aucun effectif couvert : ni la notice ni les extraits n’en donnent. Aucun total de salariés n’est proposé.', '- Le niveau de l’accord (groupe, entreprise, établissement) est déduit d’un mot du titre ; la notice porte un code d’unité signataire dont la signification n’est pas documentée dans la fiche lue.',
 f"- Avenants : {len(av)} lignes du registre sont des avenants ; l’accord initial n’a été retrouvé par programme (date citée dans le titre, même établissement) que pour {sum(1 for x in av if x['accord_lie'])}. La base ne porte pas de lien entre un avenant et son accord.", '']
open(os.path.join(OUT, 'BLOCAGES.md'), 'w', encoding='utf-8').write('\n'.join(BL))
corps_d = [x for x in dou if x['emplacement_de_l_ia'] == EM[2]]
AJ = ['# Ajustements proposés à `EVT-EMP-B3-V2` — 28 novembre 2026', '', 'Propositions tirées du décompte. Aucune n’est adoptée ; aucune estimation. Chaque ligne dit ce que la règle change dans les nombres observés.', '',
 '| Règle de la V2 | Ce que le décompte montre | Ajustement proposé |', '|---|---|---|',
 f"| Date de début : 1er janvier 2026 | Le seul cas certain est signé le 26 juin 2025. Avec la date proposée : {RG['Titre ou intitulé, signés à compter du 1er janvier 2026 (proposition V2 complète)'][1]} cas certain et {RG['Titre ou intitulé, signés à compter du 1er janvier 2026 (proposition V2 complète)'][2]} douteux. | Dire si l’événement compte un flux (accords signés dans la fenêtre) ou un stock (accords en vigueur). Si c’est un flux, publier à part le stock antérieur. |",
 f"| « Porte sur l’IA » : titre ou intitulé | {P[EM[0]][3] + P[EM[1]][3]} accords sur {len(vrais)}. {len(corps_d)} des 12 cas douteux ont l’IA dans le seul corps du texte. Le titre seul ne retient presque que des accords de méthode. | Faire porter la règle sur la clause plutôt que sur l’accord : compter tout accord dont une clause d’engagement est rattachée à l’IA par le texte, où qu’elle soit. Garder titre et intitulé comme sous-décompte. |",
 '| Motifs de recherche | 58 homonymes sur 995 ; 487 accords au sigle seul non lus. | Garder les quatre motifs, exiger la lecture du passage pour « l’IA » et « (IA) », et ajouter un passage sur le sigle seul avec filtre de contexte. |',
 '| « Engagement daté ou chiffré » | 71 formules d’intention et 69 constats écartés sans difficulté ; l’ambiguïté se concentre ailleurs (lignes suivantes). | Garder la règle. |',
 '| Obligation de procédure datée ou chiffrée (étude d’impact, diagnostic annuel, groupe paritaire, ouverture d’une négociation) | 5 cas douteux. | Trancher : proposé, ne pas compter, et suivre à part comme « obligation de moyens ». |',
 '| Portée restreinte de l’engagement | Le cas certain ne vaut que pour les suppressions « motivé[es] exclusivement » par les outils du projet. | Décider si une telle restriction suffit à écarter la clause ; proposé : compter, en la signalant. |',
 '| Famille « partage des gains » | 4 cas douteux : droits d’auteur ou droits voisins de journalistes incluant l’IA (3), gratification pour formation de nuit (1). Aucune prime ni intéressement rattaché à des gains de productivité de l’IA. | Préciser : une rémunération due pour l’exploitation d’œuvres par une IA compte-t-elle ? Proposé : famille à part, « droits des auteurs ». Rappeler que les accords d’intéressement ne sont pas publiés. |',
 '| Famille « temps de travail » | 1 cas douteux ; plusieurs garanties fermes de non-sollicitation hors temps de travail ou de non-intensification de la charge, sans réduction. | Décider si « charge de travail et déconnexion » forme une quatrième famille. |',
 '| Garanties hors des trois familles | Engagements fermes, datés ou chiffrés, de gouvernance (commission, heures de délégation, expertise financée), de formation, d’usage (pas d’IA pour contrôler les télétravailleurs, contrôle humain en ressources humaines). | Les suivre dans un compteur distinct : c’est là que se trouve aujourd’hui l’essentiel du contenu négocié. |',
 '| Demandes syndicales annexées à un accord | 8 accords exclus à ce titre ; 1 douteux faute de savoir qui parle. | Écrire la règle : une demande reproduite dans l’accord ne compte pas sans acceptation écrite. |',
 f"| Exclusion des accords de départs | {len(dep)} accords où l’IA figure organisent des départs ; 1 seul porte un cas douteux. L’exclusion ne change pas le nombre de cas certains. | Garder une catégorie séparée « accords mixtes » plutôt qu’une exclusion. |",
 f"| Avenants | {len(av)} avenants ; lien retrouvé pour {sum(1 for x in av if x['accord_lie'])}. Un avenant reprend un engagement de l’accord initial en changeant un chiffre. | Règle : un engagement se compte une fois, à la date du texte où il apparaît ; le rattachement se fait à la main. |",
 f"| Accords de branche | {len(bv)} textes mentionnent l’IA ; aucune clause retenue ni douteuse. | Les suivre à part, comme proposé ; préciser que seuls les textes de la base KALI sont lus. |",
 '| Critère de constat : décompte par Bascule | Faisable et reproductible pour la recherche ; les lectures restent des jugements. | Ajouter au critère : liste publiée, clause citée, et relecture par une personne des cas retenus et douteux. |',
 '| Date d’arrêt : 30 juin 2031 | Un accord sur dix met plus de ' + str(D['dp90']) + ' jours entre dépôt et diffusion. | Six mois après la fin de la fenêtre couvrent la grande majorité des cas ; le dire comme une limite, pas comme une garantie. |',
 '| Seuil de 20 | Depuis 2017 : 1 cas certain, 12 douteux, toutes règles confondues. | Ne rien en conclure sur le seuil : la fenêtre n’est pas close. Ce décompte donne un point de départ, pas une tendance. |', '',
 '## Observation hors mandat', '', 'Plusieurs accords de rupture conventionnelle collective ou d’activité partielle de longue durée citent l’IA parmi leurs motifs économiques. Cela touche la définition de `EVT-EMP-A6` ; rien n’est instruit ici, et la colonne `resume` du registre permet de les retrouver.', '']
open(os.path.join(OUT, 'AJUSTEMENTS-PROPOSES-V2.md'), 'w', encoding='utf-8').write('\n'.join(AJ))
# ---- contrôles
ok = True
def t(n, c):
    global ok; ok &= bool(c); print(('OK       ' if c else 'ANOMALIE ') + n)
t(f"registre d’entreprise : {len(REG)} lignes, identifiants uniques", len({x['identifiant'] for x in REG}) == len(REG) == 995)
t('chaque ligne a un identifiant officiel, un titre, une date de signature, une adresse et un statut', all(x['identifiant'].startswith('ACCOTEXT') and x['titre'] and x['date_de_signature'] and x['url'] and x['statut'] for x in REG))
t(f"citations : {A['citations_controlees']} contrôlées dans les textes, aucune manquante dans le registre", all(x['controle_de_la_citation'] != 'NON RETROUVÉE' for x in REG) and kok == kcit)
t('cas retenus ou douteux : clause citée, repère, famille, motif et niveau de preuve présents', all(x['clause_citee'] and x['repere'] and x['famille_d_engagement'] and x['motif'] and x['niveau_de_preuve'] for x in ret + dou))
t('un seul cas certain, douze douteux, un avenant relié non compté à part', (len(ret), len(dou), sum(x['statut'].startswith('relié') for x in REG)) == (1, 12, 1))
t('périmètres : la somme des trois emplacements égale l’ensemble', sum(P[e][1] for e in EM) == len(REG) and sum(P[e][3] for e in EM) == len(vrais))
t(f"registre de branche : {len(B)} textes, suivis à part, aucun retenu ni douteux", len(B) == 137 and not any(b['statut'] in ('retenu', 'douteux') for b in B))
txt = ''.join(open(os.path.join(OUT, f), encoding='utf-8').read() for f in ('LIRE-EN-PREMIER.md', 'METHODE.md', 'BLOCAGES.md', 'AJUSTEMENTS-PROPOSES-V2.md'))
t('aucune probabilité : aucun pourcentage dans les quatre notes hors « 50 % des tâches » cité d’un accord', all(m in ('50',) for m in re.findall(r'(\d+)\s?%', txt)))
t('aucun effectif de salariés couverts renseigné', not any(x['effectif_couvert'].strip() for x in REG))
print('BILAN :', 'conforme' if ok else 'ANOMALIE'); sys.exit(0 if ok else 1)
