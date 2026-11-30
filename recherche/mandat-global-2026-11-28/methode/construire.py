# -*- coding: utf-8 -*-
"""Assemble le lot du mandat global. Demande le corpus et les sorties de lecture déléguée (_travail/approf)."""
import os, sys, csv, json, glob, shutil, collections, re
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
import audit_global as ag, donnees_audit177 as d, relecture_refs as rr, outils as o, chemins
RAC = os.path.abspath(os.path.join(ICI, '..', '..')); TRA = os.path.join(RAC, 'global-2026-11-28'); PAQ = os.path.join(TRA, 'paquet'); REL = os.path.join(TRA, 'relais')
INT = os.path.join(RAC, 'livrables-claude-2026-11-27-v13e', 'integration'); DON = os.path.join(RAC, 'livrables-claude-2026-11-27-v13e', 'donnees')
if os.path.isdir(PAQ): shutil.rmtree(PAQ)
for s in ('audit', 'fiches', 'chemins', 'tables', 'propositions', 'integration', 'sources', 'methode', 'lectures-deleguees', 'points-de-reprise'): os.makedirs(os.path.join(PAQ, s))
P = lambda *a: os.path.join(PAQ, *a)
inv, ref, lp = ag.charger(REL); EV = ref['evenements']; INVD = {e['id']: e for e in inv}
SRC = {}
for n in ('sources_references.csv', 'sources_precedents.csv', 'sources_probabilites_publiees.csv'):
    for r in csv.DictReader(open(os.path.join(INT, n), encoding='utf-8'), delimiter=';'): SRC[r[list(r)[0]]] = r
ACT = {r['acteur']: r for r in csv.DictReader(open(os.path.join(INT, 'acteurs.csv'), encoding='utf-8'), delimiter=';')}
ident = re.compile(r'\b(?:EV[TP]|REF|PREC|PUB|ACT|TH|BR|CSQ|TR)-[A-Z0-9]|\bE\d{3,}\b|\bV1[0-9]\b')
# ---------- lectures déléguées
idx = {}
for dp, _, fs in os.walk(RAC):
    if any(k in dp for k in ('consequences-2026', 'blocages-2026', 'final-2026', 'global-2026')): continue
    for f in fs:
        if f.endswith(('.txt', '.csv')): idx.setdefault(f, os.path.relpath(os.path.join(dp, f), RAC))
cache = {}
def present(rel, cit):
    if not os.path.exists(os.path.join(RAC, rel)): rel = idx.get(os.path.basename(rel), rel)
    if not os.path.exists(os.path.join(RAC, rel)): return rel, 'fichier introuvable', ''
    if rel not in cache: cache[rel] = open(os.path.join(RAC, rel), encoding='utf-8', errors='replace').read()
    return rel, ('oui' if o.serre(cit) in o.serre(cache[rel]) else 'non'), o.ligne(cache[rel], cit)
TH = [t['id'] for t in ref['lectures']['thematique']]; THT = {t['id']: t for t in ref['lectures']['thematique']}
AP = {}; anomalies = []
for fn in sorted(glob.glob(os.path.join(TRA, '_travail', 'approf', 'TH-*.json'))):
    try: j = json.load(open(fn, encoding='utf-8'))
    except Exception as ex: anomalies.append([os.path.basename(fn), 'JSON illisible', str(ex)[:120]]); continue
    AP[os.path.basename(fn)[:-5]] = j; shutil.copy(fn, P('lectures-deleguees', os.path.basename(fn)))
CSQ, AMP, HOR, ACL, ENO, PAS, LIE, SIG2, QC = [], [], [], [], [], [], [], [], []
def S(x): return ' ; '.join(str(v) for v in x) if isinstance(x, list) else str(x if x is not None else '')
# douze fiches existantes
PARC = {'PARCOURS-EMPLOI': 'TH-EMPLOI'}
for x in lp['audit']['consequences_prioritaires']:
    th = PARC.get(x['parcours']) or ' ; '.join(sorted({r['thematique'] for e in x['evenements'] if e in INVD for r in INVD[e]['rattachements']})) or x['parcours']
    CSQ.append([x['id'], th, S(x['evenements']), x.get('chemin', ''), x['consequence'], '', x['touches'], x['beneficiaires'], x['penalises'], x['pourquoi_prioritaire'], 'fiche prioritaire du lot consolidé (reprise, sources relues)', ''])
    AMP.append([x['id'], x['valeur'], x['nature'], x['comparaison'], x['formule'], x.get('part_ia', ''), x.get('limites', ''), x.get('inconnu', '')])
    HOR.append([x['id'], x.get('horizon', ''), x.get('debut', ''), x.get('duree', ''), x.get('reversibilite', '')])
    for a in x.get('acteurs', []): ACL.append([x['id'], a['acteur'], ACT.get(a['acteur'], {}).get('role', ''), 'non typé dans le lot consolidé', a['levier'], a['contraintes'], 'oui' if a['acteur'] in ACT else 'non'])
    for e in x.get('elements', []): ENO.append([x['id'], e['enonce'], e['statut']])
approf_ev = set()
for th, j in AP.items():
    for f in j.get('fiches', []):
        fid = f.get('id') or th + '-C?'; evs = [e for e in f.get('evenements', [])]
        for e in evs:
            if e not in EV: anomalies.append([fid, 'événement hors référence', e])
            else: approf_ev.add(e)
        lect = f.get('texte_pour_le_lecteur', '')
        if ident.search(lect): anomalies.append([fid, 'identifiant dans le texte pour le lecteur', lect[:80]]); lect = ident.sub('', lect)
        CSQ.append([fid, th, S(evs), f.get('chemin', ''), f.get('consequence', ''), f.get('mecanisme', ''), f.get('touches', ''), f.get('beneficiaires', ''), f.get('penalises', ''), f.get('pourquoi', ''), 'lecture déléguée du 28 novembre (autre modèle du même fournisseur ; non indépendante)', lect])
        AMP.append([fid, f.get('ampleur', ''), f.get('nature_du_chiffre', ''), f.get('comparaison', ''), f.get('formule_et_hypotheses', ''), f.get('part_ia', ''), f.get('limites', ''), f.get('inconnu', '')])
        HOR.append([fid, f.get('horizon_evenement', ''), f.get('debut_des_effets', ''), f.get('duree_des_effets', ''), f.get('reversibilite', '')])
        for a in f.get('acteurs', []):
            c = a.get('code', ''); ACL.append([fid, c, ACT.get(c, {}).get('role', ''), a.get('type', ''), a.get('levier', ''), a.get('contraintes', ''), 'oui' if c in ACT else 'non'])
            if c not in ACT: anomalies.append([fid, 'acteur hors registre', c])
        for e in f.get('enonces', []): ENO.append([fid, e.get('texte', ''), e.get('statut', '')])
        for p in f.get('passages', []):
            rel, ok, ln = present(p.get('fichier', ''), p.get('citation', '')); PAS.append([fid, rel, ln or p.get('ligne', ''), p.get('citation', ''), ok, p.get('ce_que_cela_etablit', '')])
    lh = j.get('lecture_horizontale', {})
    for l in lh.get('liens_avec_d_autres_thematiques', []): LIE.append([th, l.get('vers', ''), l.get('type', ''), l.get('appui', ''), l.get('incertitude', ''), l.get('risque_de_double_compte', ''), 'lecture déléguée'])
    for e in lh.get('evenements_et_reference', []):
        i = e.get('evenement'); r = (EV.get(i, {}).get('estimation_actuelle') or {}).get('centrale_pct')
        if i in EV and e.get('estimation_de_reference_pct') != r: anomalies.append([th, 'estimation recopiée différente de la référence : remplacée', '%s : %s au lieu de %s' % (i, e.get('estimation_de_reference_pct'), r)]); e['estimation_de_reference_pct'] = r
    for r in j.get('remarques_d_audit', []): SIG2.append([r.get('evenement', ''), (r.get('type', '') + ' (lecture déléguée)'), r.get('constat', '')])
    QC.append([th, j.get('quebec_canada', ''), S(j.get('pieces_manquantes', [])), S(j.get('recherches_infructueuses', [])), j.get('ce_qui_n_a_pas_ete_fait', '')])
for r in csv.DictReader(open(os.path.join(RAC, 'socle-v11', 'entrees', 'connexions_socle.csv'), encoding='utf-8'), delimiter=';'):
    LIE.append([r['domaine_a'], r['domaine_b'], 'chemin de liaison déjà examiné (%s)' % r['chemin'], r['sens'] + ' — ' + r['conditions'], r['incertitude'], 'populations : ' + r['populations'], 'cartographie du socle (reprise)'])
# ---------- étape 1
G = ag.grandeurs(inv, ref, lp); A = ag.evenements(inv, ref, lp, approf_ev); SG = ag.signalements(inv, ref); RF = rr.construire(RAC, inv, ref, SRC)
o.ecrire(P('audit', 'AUDIT-GRANDEURS.csv'), *G); o.ecrire(P('audit', 'AUDIT-EVENEMENTS.csv'), *A); o.ecrire(P('audit', 'SIGNALEMENTS.csv'), SG[0] + ['origine'], [s + ['relecture en liste'] for s in SG[1]] + [s + ['lecture déléguée'] for s in SIG2]); o.ecrire(P('audit', 'RELECTURE-REFERENCES.csv'), *RF)
COR = []
for (ev, k), (tr, motif) in sorted(d.TR.items()):
    g = EV[ev]['ampleur_si_l_evenement_survient']['combien'][k]
    COR.append([ev, k, 'mesure' if tr == d.M else 'libellé', g['grandeur'], g['valeur'], g['unite'], d.NL.get((ev, k), '') or '(retrait de l’affichage actif)', tr, motif, 'conserver l’ancien texte à l’historique', 'état d’intégration inconnu'])
for ev, c in sorted(d.TITRES.items()): COR.append([ev, '', 'titre', EV[ev]['titre'], '', '', '(aucun nouveau titre imposé : signalement à arbitrer)', 'signalement', c, '', 'choix éditorial'])
o.ecrire(P('audit', 'CORRECTIONS-PRESENTATION.csv'), ['evenement', 'rang', 'type', 'ancien_texte_exact', 'valeur', 'unite', 'nouveau_texte_exact', 'traitement', 'motif', 'historique', 'etat'], COR)
# ---------- tables reliées
o.ecrire(P('tables', 'CONSEQUENCES.csv'), ['fiche', 'thematique', 'evenements', 'chemin', 'consequence', 'mecanisme', 'personnes_touchees', 'beneficiaires', 'personnes_penalisees', 'pourquoi_ce_choix', 'origine_et_profondeur', 'texte_pour_le_lecteur'], CSQ)
o.ecrire(P('tables', 'AMPLEURS.csv'), ['fiche', 'ampleur_et_unite', 'nature_du_chiffre', 'comparaison', 'formule_et_hypotheses', 'part_attribuable_a_l_ia', 'limites', 'ce_qui_reste_inconnu'], AMP)
o.ecrire(P('tables', 'HORIZONS-DUREES.csv'), ['fiche', 'horizon_de_l_evenement', 'debut_des_effets', 'duree_des_effets', 'reversibilite'], HOR)
o.ecrire(P('tables', 'ACTEURS-LEVIERS.csv'), ['fiche', 'acteur', 'role_au_registre', 'type_de_pouvoir', 'levier', 'contraintes', 'acteur_au_registre'], ACL)
o.ecrire(P('tables', 'ENONCES.csv'), ['fiche', 'enonce', 'statut'], ENO)
o.ecrire(P('tables', 'PASSAGES.csv'), ['fiche', 'fichier_du_corpus', 'ligne', 'citation', 'citation_presente', 'ce_que_cela_etablit'], PAS)
o.ecrire(P('tables', 'LIENS-TYPES.csv'), ['de', 'vers', 'type_de_lien', 'appui', 'incertitude', 'risque_de_double_compte', 'origine'], LIE)
o.ecrire(P('tables', 'QUEBEC-CANADA-ET-MANQUES.csv'), ['thematique', 'quebec_canada', 'pieces_manquantes', 'recherches_infructueuses', 'ce_qui_n_a_pas_ete_fait'], QC)
o.ecrire(P('tables', 'ANOMALIES-DES-LECTURES-DELEGUEES.csv'), ['objet', 'anomalie', 'detail'], anomalies)
# ---------- pratiques
PD = list(csv.DictReader(open(os.path.join(DON, 'pratiques_donnees_par_dimension.csv'), encoding='utf-8'), delimiter=';')); cnt = collections.defaultdict(collections.Counter); tit = {}
for r in PD: cnt[r['pratique']][r['dimension']] += 1; tit[r['pratique']] = r['titre']
prat = [(f['id'], p['id'], p['titre']) for f in ref['lectures']['activite'] for p in f['pratiques']]
PR = []
for fo, pid, t in prat:
    c = cnt.get(pid, {}); b = [r for r in PD if r['pratique'] == pid and r['dimension'] == 'B']; fr = sum(1 for r in b if 'france' in r['territoire'].lower())
    PR.append([fo, pid, t, c.get('A', 0), c.get('B', 0), fr, c.get('C', 0), c.get('D', 0), c.get('E', 0), 'aucune mesure d’efficacité au registre' if not b else ('%d mesure(s), dont %d en France' % (len(b), fr)), 'Relier cette pratique à un scénario ne prouve pas son efficacité.'])
o.ecrire(P('tables', 'PRATIQUES-DIMENSIONS.csv'), ['fonction', 'pratique', 'titre', 'references_adoption', 'references_efficacite_reelle', 'dont_en_france', 'references_transformation_du_travail', 'references_consequences_et_repartition', 'references_choix_et_responsabilites', 'efficacite_documentee', 'avertissement'], PR)
def nat(r):
    t = (r['indicateur'] + ' ' + r['limite'] + ' ' + r['nature']).lower()
    if any(k in t for k in ('essai', 'expérience', 'randomis', 'contrôlé')): return 'effet sur une tâche, mesuré en essai'
    if any(k in t for k in ('déclar', 'perç', 'estiment', 'enquête')): return 'effet déclaré par les utilisateurs'
    if any(k in t for k in ('avant', 'après')): return 'comparaison avant-après, sans groupe témoin'
    return 'autre mesure : nature à relire'
o.ecrire(P('tables', 'PRATIQUES-EFFICACITE.csv'), ['pratique', 'titre', 'reference', 'indicateur', 'valeur', 'unite', 'territoire', 'nature_au_registre', 'classement_par_regle', 'beneficiaires_possibles', 'limite'], [[r['pratique'], r['titre'], r['code'], r['indicateur'], r['valeur'], r['unite'], r['territoire'], r['nature'], nat(r), 'personnes qui réalisent la tâche, si le gain leur est rendu ; non établi', r['limite']] for r in PD if r['dimension'] == 'B'])
# ---------- chemins par thématique
AE = {r[0]: r for r in A[1]}; fiches_th = collections.defaultdict(list)
for c in CSQ:
    for th in c[1].split(' ; '): fiches_th[th].append(c)
for th in TH:
    t = THT[th]; j = AP.get(th, {}); lh = j.get('lecture_horizontale', {})
    L = ['# %s' % t['titre'], '', 'Lecture horizontale préparée le 28 novembre 2026. Les estimations sont celles du référentiel, attachées à chaque événement : elles ne s’additionnent pas entre chemins et ne se multiplient pas.', '']
    L += ['## 1. Transformation liée à l’IA', '', lh.get('transformation') or '_Non rédigé dans ce lot : voir l’état d’avancement._', '', '## 2. Conditions et bifurcations', '']
    for c in t['chemins']: L.append('- **%s** — %s' % (c['titre'], c.get('resume', '')))
    for b in lh.get('conditions_et_bifurcations', []): L.append('- %s' % b)
    L += ['', '## 3. Événements définis et estimations de référence', '', '| Événement | Chemin | Estimation de référence | Présentation courte | Profondeur de lecture |', '|---|---|---|---|---|']
    for c in t['chemins']:
        for e in c['evenements']:
            if e not in EV: continue
            est = (EV[e].get('estimation_actuelle') or {}).get('centrale_pct'); a = AE[e]
            L.append('| %s (%s) | %s | %s | %s | %s |' % (EV[e]['titre'], e, c['id'], ('%s %%' % est) if est is not None else ('état : ' + EV[e]['etat']), a[15].replace('|', '/'), a[17].split(' ; ')[0]))
    L += ['', '## 4. Conséquences et ampleur', '', lh.get('consequences_et_ampleur', ''), '']
    for c in fiches_th.get(th, []):
        am = next(a for a in AMP if a[0] == c[0]); ho = next(h for h in HOR if h[0] == c[0])
        L += ['### %s — %s' % (c[0], c[4]), '', '- Événement(s) : %s' % c[2], '- Personnes touchées : %s' % c[6], '- Bénéficiaires : %s' % c[7], '- Personnes pénalisées : %s' % c[8], '- Ampleur : %s (%s)' % (am[1], am[2]), '- Part attribuable à l’IA : %s' % am[5], '- Début et durée des effets : %s ; %s' % (ho[2], ho[3]), '- Réversibilité : %s' % ho[4], '- Limites : %s' % am[6], '- Origine : %s' % c[10], '']
    L += ['## 5. Acteurs et leviers', '', lh.get('acteurs_et_leviers', ''), '']
    for c in t['chemins']:
        dc = ref['decisions_par_chemin'].get(c['id'])
        if dc: L += ['**%s**' % c['titre'], '', '- Nature de la décision : %s' % dc.get('nature_de_la_decision', ''), '- Qui décide : %s' % dc.get('qui_decide', ''), '- Contraintes : %s' % S(dc.get('contraintes', '')), '']
    L += ['## 6. Signaux observables et sources', '', lh.get('signaux_et_sources', ''), '', '## 7. Favorable ou défavorable, pour qui', '', lh.get('pour_qui_favorable_ou_defavorable') or '_Non rédigé dans ce lot._', '', '## 8. Liens avec d’autres thématiques', '']
    for l in LIE:
        if l[0] == th: L.append('- vers %s — %s : %s (incertitude : %s ; double compte : %s)' % (l[1], l[2], l[3], l[4], l[5]))
    open(P('chemins', th + '.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
# ---------- fiches lisibles
for c in CSQ:
    am = next(a for a in AMP if a[0] == c[0]); ho = next(h for h in HOR if h[0] == c[0])
    L = ['# %s' % c[4], '', '_%s — %s_' % (c[0], c[10]), '', '| Rubrique | Contenu |', '|---|---|']
    for k, v in (('Thématique', c[1]), ('Événement(s)', c[2]), ('Chemin', c[3]), ('Pourquoi ce choix', c[9]), ('Mécanisme', c[5]), ('Personnes touchées', c[6]), ('Bénéficiaires', c[7]), ('Personnes pénalisées', c[8]), ('Ampleur', am[1]), ('Nature du chiffre', am[2]), ('Comparaison', am[3]), ('Formule et hypothèses', am[4]), ('Part attribuable à l’IA', am[5]), ('Horizon de l’événement', ho[1]), ('Début des effets', ho[2]), ('Durée des effets', ho[3]), ('Réversibilité', ho[4]), ('Limites', am[6]), ('Ce qui reste inconnu', am[7])):
        if v: L.append('| %s | %s |' % (k, str(v).replace('|', '/').replace('\n', ' ')))
    L += ['', '## Statut de chaque énoncé', ''] + ['- *%s* — %s' % (e[2], e[1]) for e in ENO if e[0] == c[0]]
    L += ['', '## Acteurs et leviers', '', '| Acteur | Type | Levier | Contraintes |', '|---|---|---|---|'] + ['| %s (%s) | %s | %s | %s |' % (a[2] or 'rôle hors registre', a[1], a[3], a[4], a[5]) for a in ACL if a[0] == c[0]]
    ps = [p for p in PAS if p[0] == c[0]]
    if ps: L += ['', '## Passages (présence contrôlée par programme)', ''] + ['- « %s » — %s, ligne %s — présent : %s — %s' % (p[3], os.path.basename(p[1]), p[2], p[4], p[5]) for p in ps]
    if c[11]: L += ['', '## Pour le lecteur', '', c[11]]
    open(P('fiches', c[0] + '.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
# ---------- dépendances, intégration
dep = collections.Counter(p[1] for p in PAS); dep.update(r[5] for r in RF[1] if r[5])
o.ecrire(P('sources', 'PIECES-NON-INCLUSES.csv'), ['fichier_du_corpus', 'nombre_d_usages_dans_ce_lot', 'statut'], [[k, v, 'non incluse : pièce des archives antérieures'] for k, v in sorted(dep.items())])
def D(E, R): return [dict(zip(E, r)) for r in R]
J = {'meta': {'date': '2026-11-28', 'lot': 'MANDAT-GLOBAL', 'statut': 'proposition consultative ; aucune probabilité modifiée ; aucune définition adoptée'}, 'evenements': D(*A), 'grandeurs': D(*G), 'signalements': D(SG[0], SG[1]),
     'consequences': D(*o.lire(P('tables', 'CONSEQUENCES.csv'))), 'ampleurs': D(*o.lire(P('tables', 'AMPLEURS.csv'))), 'horizons_durees': D(*o.lire(P('tables', 'HORIZONS-DUREES.csv'))), 'acteurs_leviers': D(*o.lire(P('tables', 'ACTEURS-LEVIERS.csv'))), 'liens_types': D(*o.lire(P('tables', 'LIENS-TYPES.csv')))}
open(P('integration', 'mandat_global.json'), 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1))
for f in ('audit_global.py', 'donnees_audit177.py', 'relecture_refs.py', 'outils.py', 'construire.py', 'chemins.py', 'test_chemins.py'): shutil.copy(os.path.join(ICI, f), P('methode', f))
shutil.copy(os.path.join(ICI, 'rejouer.py'), P('rejouer.py')); shutil.copy(os.path.join(TRA, '_travail', 'BRIEF-APPROFONDISSEMENT.md'), P('lectures-deleguees', 'BRIEF-APPROFONDISSEMENT.md'))
for f in ('INVENTAIRE-AUDIT.json', 'REFERENCE-216-EVENEMENTS.json', 'LECTURE-PRESENTATION.json'): shutil.copy(os.path.join(REL, f), P('points-de-reprise', f))
for f in sorted(os.listdir(os.path.join(TRA, 'documents'))): shutil.copy(os.path.join(TRA, 'documents', f), P(f))
st = {'evenements': len(A[1]), 'grandeurs': len(G[1]), 'roles': dict(collections.Counter(g[9] for g in G[1])), 'traitements': dict(collections.Counter(g[10] for g in G[1])), 'non_etablie': sum(1 for a in A[1] if a[10] == ag.NE or 'non établie' in a[9]), 'types': dict(collections.Counter(a[4] for a in A[1])), 'lien_ia': dict(collections.Counter(a[11] for a in A[1])),
      'signalements': dict(collections.Counter(s[1] for s in SG[1] + SIG2)), 'references': dict(collections.Counter(r[9] for r in RF[1])), 'thematiques_avec_lecture_deleguee': sorted(AP), 'thematiques_sans': [t for t in TH if t not in AP and t != 'TH-EMPLOI'], 'fiches': len(CSQ), 'fiches_nouvelles': len(CSQ) - 12, 'passages': len(PAS), 'passages_presents': sum(1 for p in PAS if p[4] == 'oui'), 'anomalies': dict(collections.Counter(a[1] for a in anomalies)),
      'acteurs_lignes': len(ACL), 'acteurs_hors_registre': sum(1 for a in ACL if a[6] == 'non'), 'liens': len(LIE), 'evenements_approfondis': len(approf_ev), 'pratiques': len(PR), 'pratiques_sans_mesure_d_efficacite': sum(1 for p in PR if p[4] == 0), 'corrections': len(COR), 'durees': dict(collections.Counter('inconnue' if 'inconnu' in str(h[3]).lower() else 'renseignée' for h in HOR))}
open(P('integration', 'decompte.json'), 'w', encoding='utf-8').write(json.dumps(st, ensure_ascii=False, indent=1))
M = sorted(chemins.fichiers_presents(PAQ))
open(P('MANIFESTE-SHA256.txt'), 'w', encoding='utf-8', newline='\n').write(''.join('%s  %s\n' % (chemins.empreinte(chemins.chemin_local(PAQ, m)), m) for m in M))
print(json.dumps(st, ensure_ascii=False, indent=1)); print(len(M), 'fichiers')
