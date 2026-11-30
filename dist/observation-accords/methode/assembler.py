# -*- coding: utf-8 -*-
"""Assemble le registre et les résultats comparés à partir du dépouillement, des fiches de lecture et des décisions de relecture.
Usage : python3 assembler.py DOSSIER_TRAVAIL DOSSIER_LIVRAISON"""
import sys, os, re, json, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import regles
W, OUT = sys.argv[1], sys.argv[2]
R = {r['id']: r for r in json.load(open(os.path.join(W, 'dep/accords_ia.json'), encoding='utf-8')) if r.get('emplacement_final')}
F = json.load(open(os.path.join(W, 'lecture/fiches.json'), encoding='utf-8'))
COUV = json.load(open(os.path.join(W, 'dep/couverture.json'), encoding='utf-8'))
FAM3 = ('emploi', 'temps de travail', 'partage des gains')
# Décisions de la relecture principale (toutes les clauses « retenu » ou « douteux » des trois familles ont été relues dans le texte).
RETENU = {'ACCOTEXT000052178951': ('§46', 'emploi', 'Réunit les trois conditions : la direction s’oblige, le texte vise les outils d’IA du projet, la durée est fixée (2 ans à compter du 26 juin 2025). Portée restreinte par « motivé exclusivement ».')}
DOUTEUX = {
 'ACCOTEXT000054863191': ('§84', 'emploi', 'Le texte parle d’un « engagement de maintien dans un emploi » pour les métiers rendus sensibles par l’IA générative, mais s’engage à « l’employabilité » et renvoie le contenu à une négociation à ouvrir au second semestre 2026. Ni effectif, ni durée.'),
 'ACCOTEXT000055090461': ('§459', 'emploi', 'Seuil chiffré (50 % des tâches) et lien explicite avec l’IA, mais l’obligation est de constituer un groupe de travail paritaire, non de maintenir l’emploi.'),
 'ACCOTEXT000054653105': ('§134', 'emploi', 'Engagement ferme et daté (premier semestre 2027), lié à l’IA, mais il porte sur une analyse d’impact présentée aux élus ; l’employabilité est une finalité.'),
 'ACCOTEXT000055090391': ('§84', 'emploi', 'Obligation annuelle d’intégrer l’IA au diagnostic emploi : obligation d’étude, pas garantie d’effectif.'),
 'ACCOTEXT000054835583': ('§28', 'emploi', 'Engagement daté d’ouvrir une négociation donnant priorité aux emplois menacés par l’IA : obligation de négocier, pas de résultat.'),
 'ACCOTEXT000054835270': ('§31', 'temps de travail', 'Mesure datée (année scolaire 2026/2027) décidée « dans l’attente » de l’IA et d’une revue de ses effets sur le temps de préparation : des heures sont ajoutées, aucune réduction n’est promise.'),
 'ACCOTEXT000054736595': ('§195', 'partage des gains', 'Gratification reconduite à date fixe pour des formations « intelligence artificielle » de nuit : prime rattachée à l’IA, mais qui paraît compenser une sujétion plutôt que partager un gain.'),
 'ACCOTEXT000054963141': ('§89', 'partage des gains', 'Rémunération forfaitaire chiffrée et datée pour des réutilisations d’œuvres qui incluent la génération de contenus par IA : droits d’auteur de journalistes ; est-ce un « partage des gains » ?'),
 'ACCOTEXT000051172544': ('§22', 'partage des gains', 'Les accords conclus sur l’IA entrent dans la définition des recettes de droits voisins reversées aux journalistes ; taux et part non lus dans l’extrait.'),
 'ACCOTEXT000051109348': ('§22', 'partage des gains', 'Même mécanisme de droits voisins incluant un service d’IA générative ; part reversée non lue dans l’extrait.'),
 'ACCOTEXT000053387180': ('§361', 'emploi', 'Formule de préservation de l’emploi liée à l’IA dans une liste dont on ne sait pas si elle émane des syndicats ou de la direction.'),
 'ACCOTEXT000042000733': ('§80', 'emploi', 'Accord mixte : il ouvre un congé de mobilité et s’engage sur 14 recrutements, dont des experts en IA parmi d’autres métiers ; l’IA est un métier recruté, non la cause visée.'),
}
RELIE = {'ACCOTEXT000043271402': ('ACCOTEXT000042000733', 'Avenant n° 2 : porte de 14 à 18 le nombre de recrutements de l’accord initial ; même engagement, compté une seule fois avec l’accord initial.')}
DEPARTS_TITRE = re.compile(r"rupture[s]? conventionnelle[s]? collective|\bRCC\b|plan de sauvegarde|\bPSE\b|d[ée]parts? volontaires?|cong[ée]s? de mobilit[ée]", re.I)
MIXTE_TEXTE = {'ACCOTEXT000042000733', 'ACCOTEXT000043271402', 'ACCOTEXT000055090657'}   # congé de mobilité dans le texte, non dans le titre (relevé à la lecture)
# notices de la base, pour relier les avenants
META = collections.defaultdict(list)
for d in ('global', 'hebdo'):
    for l in open(os.path.join(W, d, 'meta.jsonl'), encoding='utf-8'):
        m = json.loads(l)
        if m.get('SIRET'): META[m['SIRET']].append((m.get('DATE_TEXTE') or '', m.get('ID'), m.get('NATURE'), m.get('TITRE_TXT') or ''))
MOIS = dict(janvier=1, février=2, fevrier=2, mars=3, avril=4, mai=5, juin=6, juillet=7, août=8, aout=8, septembre=9, octobre=10, novembre=11, décembre=12, decembre=12)
def dates_citees(t):
    D = set()
    for j, m, a in re.findall(r"(\d{1,2})(?:er)?\s+(janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[ûu]t|septembre|octobre|novembre|d[ée]cembre)\s+(\d{4})", t, re.I): D.add(f"{a}-{MOIS[m.lower()]:02d}-{int(j):02d}")
    for j, m, a in re.findall(r"\b(\d{1,2})[/.](\d{1,2})[/.](\d{2,4})\b", t): D.add(f"{a if len(a) == 4 else '20' + a}-{int(m):02d}-{int(j):02d}")
    return D
def relier(r):
    if r['nature'] != 'AVENANT' and not re.search(r'avenant', r['titre'] or '', re.I): return ('accord initial', '', '')
    if r['id'] in RELIE: return ('avenant', RELIE[r['id']][0], RELIE[r['id']][1])
    D = dates_citees(r['titre'] or ''); c = [x for x in META.get(r.get('siret') or '', []) if x[0] in D and x[1] != r['id'] and x[0] < (r['date_signature'] or '9')]
    if len(c) == 1:
        return ('avenant', c[0][1], f"Accord initial retrouvé par la date citée dans le titre ({c[0][0]}) ; " + ('il contient lui aussi un motif IA' if c[0][1] in R else 'aucun motif IA n’y a été relevé : la mention de l’IA apparaît avec l’avenant'))
    return ('avenant', '', 'Accord initial non identifié dans la base' + (' (plusieurs textes à la date citée)' if len(c) > 1 else (' (aucun texte du même établissement à la date citée)' if D else ' (aucune date dans le titre)')))
def niveau(r):
    t = (r['titre'] or '') + ' ' + (r['raison_sociale'] or '')
    if re.search(r"\bgroupe\b", r['titre'] or '', re.I): return 'groupe (mot du titre)'
    if re.search(r"\bUES\b|unit[ée] [ée]conomique et sociale", t, re.I): return 'unité économique et sociale (mot du titre)'
    if re.search(r"[ée]tablissement", r['titre'] or '', re.I): return 'établissement (mot du titre)'
    return 'entreprise (par défaut ; non vérifié)'
ORDRE = ['engagement retenu', 'engagement douteux', 'gouvernance', 'règle d’usage', 'formation', 'simple mention']
rows = []; n_cit = 0
for i, r in R.items():
    f = F[i]; A = f['_serie'] == 'A'
    ia = f.get('ia_est_bien_l_intelligence_artificielle') if A else f.get('ia'); ia = ia or ''
    homonyme = ia.lower().startswith(('non', 'homonyme')); incertain = ia.lower().startswith('incertain')
    empl = (f.get('emplacement_confirme') or r['emplacement_final']) if A else 'corps'
    empl = {'titre': 'titre', 'intitulé': 'intitulé d’un chapitre ou article', 'corps': 'corps du texte seulement'}.get(empl, empl)
    cont = set(f.get('contenu') if isinstance(f.get('contenu'), list) else [f.get('contenu')] + list(f.get('autres') or [])); cont = {str(c).replace("'", '’') for c in cont if c}
    cl = f.get('clauses') or []; n_cit += len(cl)
    c3 = [c for c in cl if c.get('famille') in FAM3]; autres_fermes = [c for c in cl if c.get('famille') == 'autre garantie' and c.get('avis') in ('retenu', 'douteux')]
    statut, motif, famille, clause = 'sans clause relevée', '', '', None
    if homonyme: statut, motif = 'exclu : homonyme', ia
    elif i in RETENU: statut = 'retenu'; rep, famille, motif = RETENU[i]
    elif i in DOUTEUX: statut = 'douteux'; rep, famille, motif = DOUTEUX[i]
    elif i in RELIE: statut = 'relié à l’accord initial (non compté à part)'; rep, famille, motif = '§24', 'emploi', RELIE[i][1]
    elif c3:
        clause = sorted(c3, key=lambda c: (c.get('avis') != 'douteux', c.get('avis') != 'retenu'))[0]; famille = clause['famille']
        nat = clause.get('nature') or ''
        statut = 'exclu : ' + ('demande syndicale' if 'syndical' in nat else 'thème de négociation à venir' if 'négociation' in nat else 'constat ou contexte' if nat in ('autre', 'rappel de la loi') else 'formule d’intention ou principe, sans date ni chiffre')
        motif = clause.get('motif') or ''
    elif autres_fermes:
        clause = autres_fermes[0]; famille = 'hors des trois familles'; statut = 'hors périmètre : garantie de gouvernance, de formation ou d’usage'; motif = clause.get('motif') or ''
    if statut in ('retenu', 'douteux') or i in RELIE:
        clause = next((c for c in cl if (c.get('repere') or '').replace(' ', '') == rep), None) or (c3[0] if c3 else None)
    cat = 'homonyme' if homonyme else ('engagement retenu' if statut == 'retenu' else 'engagement douteux' if statut == 'douteux' else 'gouvernance' if 'gouvernance' in cont else 'règle d’usage' if 'règle d’usage' in cont else 'formation' if 'formation' in cont else 'simple mention')
    dep = bool(DEPARTS_TITRE.search(r['titre'] or '')) or f.get('organise_des_departs') == 'oui' or i in MIXTE_TEXTE
    typ, lie, note_av = relier(r)
    rows.append(dict(identifiant=i, numero_de_depot=r.get('numero'), titre=r['titre'], entite=r['raison_sociale'], siret=r.get('siret'), niveau=niveau(r), code_unite_signataire=r.get('unite'),
        date_de_signature=r['date_signature'], date_de_depot=r['date_depot'], date_de_premiere_diffusion=r['date_diffusion'], url='https://www.legifrance.gouv.fr/acco/id/' + i,
        accord_initial_ou_avenant=typ, accord_lie=lie, note_sur_le_lien=note_av, publication=('intégrale' if r.get('version_integrale') == 'true' else 'partielle (notice : non conforme à la version intégrale)'),
        emplacement_de_l_ia=empl, emplacement_selon_le_programme=r['emplacement_final'], le_motif_designe_l_ia=('non : ' + ia if homonyme else 'incertain' if incertain else 'oui'),
        categorie_principale=cat, contenus_releves=' | '.join(sorted(cont)), clause_citee=(clause or {}).get('citation', ''), repere=(clause or {}).get('repere', ''), controle_de_la_citation=(clause or {}).get('_controle', ''),
        famille_d_engagement=famille, oblige_l_employeur=(clause or {}).get('oblige_l_employeur', ''), lien_explicite_avec_l_ia=(clause or {}).get('lien_explicite_avec_l_ia', ''), date_ou_chiffre=(clause or {}).get('date_ou_chiffre', ''),
        statut=statut, motif=motif, organise_des_departs=('oui' if dep else 'non'), nombre_de_clauses_relevees=len(cl),
        niveau_de_preuve=('engagement écrit ; mise en œuvre non constatée ; résultat non mesuré' if statut in ('retenu', 'douteux') else ''), effectif_couvert=('' if str(f.get('effectif_couvert') or '').lower().startswith('non') else (f.get('effectif_couvert') or '')),
        lecture=('extrait de la section lu par une lecture déléguée' if A else 'paragraphes de mention lus par une lecture déléguée') + ' ; citations contrôlées par programme' + (' ; clause relue par la session principale' if statut in ('retenu', 'douteux') or i in RELIE else ''),
        extrait_tronque=f.get('extrait_tronque', ''), resume=(f.get('resume') or f.get('note') or '')))
rows.sort(key=lambda x: (['retenu', 'douteux'].index(x['statut']) if x['statut'] in ('retenu', 'douteux') else 9, x['date_de_signature'] or ''))
with open(os.path.join(OUT, 'REGISTRE-ACCORDS-ENTREPRISE.csv'), 'w', encoding='utf-8', newline='') as fo:
    w = csv.DictWriter(fo, fieldnames=list(rows[0].keys()), delimiter=';'); w.writeheader(); w.writerows(rows)
# résultats comparés
vrais = [x for x in rows if x['categorie_principale'] != 'homonyme']; EM = ['titre', 'intitulé d’un chapitre ou article', 'corps du texte seulement']
T = [['périmètre', 'accords avec motif fixé', 'dont homonymes écartés', 'accords où le motif désigne l’IA'] + ORDRE]
for e in EM:
    a = [x for x in rows if x['emplacement_de_l_ia'] == e]; v = [x for x in a if x['categorie_principale'] != 'homonyme']
    T.append([e, len(a), len(a) - len(v), len(v)] + [sum(1 for x in v if x['categorie_principale'] == c) for c in ORDRE])
T.append(['ensemble', len(rows), len(rows) - len(vrais), len(vrais)] + [sum(1 for x in vrais if x['categorie_principale'] == c) for c in ORDRE])
csv.writer(open(os.path.join(OUT, 'RESULTATS-PAR-PERIMETRE.csv'), 'w', encoding='utf-8', newline=''), delimiter=';').writerows(T)
def compte(cond): 
    s = [x for x in rows if cond(x)]; return sum(1 for x in s if x['statut'] == 'retenu'), sum(1 for x in s if x['statut'] == 'douteux')
P = lambda *e: (lambda x: x['emplacement_de_l_ia'] in e)
REG = [['règle appliquée', 'cas certains', 'cas douteux', 'certains + douteux', 'lecture']]
def ligne(nom, cond, lec=''): a, b = compte(cond); REG.append([nom, a, b, a + b, lec])
ligne('Aucune restriction de périmètre ni de date (tous les accords où le motif figure)', lambda x: True, 'périmètre « toute mention »')
ligne('Périmètre de la proposition V2 : titre ou intitulé', P(EM[0], EM[1]), 'périmètre proposé')
ligne('Titre seulement', P(EM[0]))
ligne('Toute mention, signés à compter du 1er janvier 2026 (date de début proposée)', lambda x: (x['date_de_signature'] or '') >= '2026-01-01')
ligne('Titre ou intitulé, signés à compter du 1er janvier 2026 (proposition V2 complète)', lambda x: P(EM[0], EM[1])(x) and (x['date_de_signature'] or '') >= '2026-01-01', 'définition proposée')
ligne('Proposition V2 complète, en excluant les accords qui organisent des départs', lambda x: P(EM[0], EM[1])(x) and (x['date_de_signature'] or '') >= '2026-01-01' and x['organise_des_departs'] == 'non')
ligne('Toute mention, toutes dates, en excluant les accords qui organisent des départs', lambda x: x['organise_des_departs'] == 'non')
ligne('Toute mention, toutes dates, accords qui organisent des départs seulement (catégorie mixte)', lambda x: x['organise_des_departs'] == 'oui', 'catégorie séparée')
csv.writer(open(os.path.join(OUT, 'RESULTATS-SELON-LES-REGLES.csv'), 'w', encoding='utf-8', newline=''), delimiter=';').writerows(REG)
AN = [['année de signature', 'notices dans la base', 'texte lu', 'texte non lu', 'publication partielle', 'avenants', 'accords où le motif désigne l’IA', 'dont titre', 'dont intitulé', 'dont corps seulement']]
for a, c in sorted(COUV['couverture'].items()):
    v = [x for x in vrais if (x['date_de_signature'] or '')[:4] == a]
    AN.append([a, c['notices'], c.get('texte_lu', 0), c.get('texte_non_lu', 0), c.get('publication_partielle', 0), c.get('avenants', 0), len(v)] + [sum(1 for x in v if x['emplacement_de_l_ia'] == e) for e in EM])
csv.writer(open(os.path.join(OUT, 'COUVERTURE-PAR-ANNEE.csv'), 'w', encoding='utf-8', newline=''), delimiter=';').writerows(AN)
S = collections.Counter(x['statut'] for x in rows)
json.dump(dict(accords=len(rows), citations_controlees=n_cit, statuts=S, departs=sum(x['organise_des_departs'] == 'oui' for x in rows), avenants=collections.Counter((x['accord_initial_ou_avenant'], bool(x['accord_lie'])) for x in rows).most_common(), partielle=sum(x['publication'].startswith('partielle') for x in rows), perimetres=T, regles=REG), open(os.path.join(W, 'assemblage.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
for l in T: print(l)
print(); [print(l) for l in REG]; print(); print(S.most_common()); print('départs', sum(x['organise_des_departs'] == 'oui' for x in rows), '| avenants', collections.Counter((x['accord_initial_ou_avenant'], bool(x['accord_lie'])) for x in rows))
