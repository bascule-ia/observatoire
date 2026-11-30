# -*- coding: utf-8 -*-
"""Construit le paquet consolidé. Usage : python3 construire.py DOSSIER_TRAVAIL REGISTRE_V1.csv REGISTRE_BRANCHE_V1.csv DOSSIER_PAQUET"""
import sys, os, re, json, csv, collections, datetime, shutil, html, hashlib
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); sys.path.insert(0, os.path.join(ICI, '..', 'methode'))
import regles, decisions as D, tables as T
W, V1, B1, OUT = sys.argv[1:5]
for d in ('registres', 'decisifs', 'tables', 'donnees/fiches_relecture', 'donnees/extraits', 'donnees/textes_integraux', 'pieces/pages_txt', 'methode'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
norm = lambda s: re.sub(r'\s+', ' ', (s or '').replace('\xa0', ' ').replace('’', "'").replace('­', '')).strip()
def ecrire(p, rows, cols=None):
    with open(os.path.join(OUT, p), 'w', encoding='utf-8', newline='') as f:
        if cols: w = csv.DictWriter(f, fieldnames=cols, delimiter=';', extrasaction='ignore'); w.writeheader(); w.writerows(rows)
        else: csv.writer(f, delimiter=';').writerows(rows)
META = {}
for d in ('global', 'hebdo'):
    for l in open(os.path.join(W, d, 'meta.jsonl'), encoding='utf-8'):
        m = json.loads(l)
        if 'ID' in m: m['_d'] = d; META[m['ID']] = m
cle = lambda i: os.path.basename(META[i]['DOCUMENT_BUREAUTIQUE']); nomtxt = lambda i: re.sub(r'[^A-Za-z0-9_.-]', '_', cle(i)) + '.txt'
def chemin_texte(i):
    for d in ('passe2/textes', META[i]['_d'] + '/textes'):
        p = os.path.join(W, d, nomtxt(i))
        if os.path.exists(p): return p
def paragraphes(i): return [regles.lire_ligne(l)[2] for l in regles.nettoyer(open(chemin_texte(i), encoding='utf-8').read()).split('\n') if l.strip()]
EMP = {}
for r in csv.reader(open(os.path.join(W, 'passe2/docs2.csv'), encoding='utf-8'), delimiter=';'): EMP[r[1]] = (r[2], r[3], r[4])
# ---------------- registre d'entreprise
REG = list(csv.DictReader(open(V1, encoding='utf-8'), delimiter=';')); cols1 = list(REG[0].keys())
E_par_texte = collections.defaultdict(list)
for e in D.ENGAGEMENTS:
    for t in e['textes']: E_par_texte[t].append(e)
ORD = [T.SUB, T.DRO, T.PRO, T.FOR]; DEC_RX = re.compile(r"hors (?:de )?(?:leur |du )?temps de travail|d[ée]connexion|charge de travail|intensifi", re.I)
JOURNAL = []
for r in REG:
    i = r['identifiant']; r['origine_du_candidat'] = 'motif fixé'; r['statut_v1'] = r.pop('statut'); r['statut_v2'] = r['statut_v1']; r['categorie_v2'] = ''; r['engagement'] = ''; r['niveau_de_lecture'] = 'extrait' ; r['changement'] = ''
    r['empreinte_sha256_du_fichier_d_origine'] = EMP.get(cle(i), ('', '', ''))[1]; r['date_de_fin_selon_la_notice'] = META[i].get('DATE_FIN', ''); r['date_d_effet_selon_la_notice'] = META[i].get('DATE_EFFET', '')
    if r['le_motif_designe_l_ia'] == 'incertain':
        v, mot = D.RESOLUS[i]; r['le_motif_designe_l_ia'] = v; r['changement'] = 'sens résolu à la relecture : ' + mot
        if v == 'indéterminé': r['statut_v2'] = 'non classé : sens du sigle indéterminé'
        JOURNAL.append(dict(objet=i, entite=r['entite'], avant='le motif désigne l’IA : incertain', apres='le motif désigne l’IA : ' + v, motif=mot, lecture='passage relu par la session principale dans le texte'))
    if i in E_par_texte:
        L = sorted(E_par_texte[i], key=lambda e: ORD.index(e['categorie'])); e = L[0]
        r['statut_v2'] = e['statut']; r['categorie_v2'] = e['categorie']; r['engagement'] = ' | '.join(x['engagement'] for x in L); r['niveau_de_lecture'] = 'texte intégral' if 'texte intégral' in e['lecture'] or e['lecture'].startswith(('voir', 'les deux')) else 'passages'; r['changement'] = e['changement']
    elif i in D.EXCLUS:
        x = D.EXCLUS[i]; r['statut_v2'] = 'exclu : demande syndicale'; r['niveau_de_lecture'] = 'texte intégral'; r['changement'] = x['changement']; r['motif'] = x['motif']
    elif r['statut_v1'].startswith('hors périmètre') or (r['oblige_l_employeur'] == 'oui' and DEC_RX.search(r['clause_citee']) and r['statut_v1'].startswith('exclu : formule')):
        r['statut_v2'] = 'engagement ferme hors des trois familles (lu par extrait, non relu en texte intégral)'
        r['categorie_v2'] = T.CHA if DEC_RX.search(r['clause_citee']) else {'gouvernance': T.PRO, 'formation': T.FOR}.get(r['categorie_principale'], T.USA)
        if r['statut_v2'] != r['statut_v1'] and not r['statut_v1'].startswith('hors'): r['changement'] = 'reclassé par programme sur la citation : garantie ferme de déconnexion ou de charge de travail, étiquetée à tort « formule d’intention » dans le premier registre'
    if r['changement'] and i not in D.RESOLUS: JOURNAL.append(dict(objet=i, entite=r['entite'], avant=r['statut_v1'] + (' ; ' + r['famille_d_engagement'] if r['famille_d_engagement'] else ''), apres=r['statut_v2'] + (' ; ' + r['categorie_v2'] if r['categorie_v2'] else ''), motif=r['changement'], lecture=(E_par_texte[i][0]['lecture'] if i in E_par_texte else D.EXCLUS.get(i, {}).get('lecture', 'programme'))))
# ---------------- complément
def charge(p): return [f for k in range(6) if os.path.exists(os.path.join(W, f'lecture2/resultats_{p}{k}.json')) for f in json.load(open(os.path.join(W, f'lecture2/resultats_{p}{k}.json'), encoding='utf-8'))]
COMP = []; FC = {}
def classe_sens(s): s = (s or '').lower(); return 'intelligence artificielle' if s.startswith('intelligence') else 'indéterminé' if s.startswith('ind') else 'homonyme ou autre sens'
for ens, p in (('sigle seul', 'sigle'), ('outil ou IAG', 'outils'), ('algorithme', 'algo'), ('motif supplémentaire', 'supp')):
    for f in charge(p):
        i = f['id']; FC[i] = f; m = META[i]
        if p in ('sigle', 'supp'): cl = classe_sens(f.get('sens')); det = f.get('sens', '')
        elif p == 'outils': o = f.get('objet', ''); cl = 'intelligence artificielle' if o.startswith('IA') else 'automatisation sans IA avérée' if o.startswith('automatisation') else 'indéterminé' if o.startswith('ind') else 'homonyme ou autre sens'; det = o + ' — ' + f.get('usage_decrit', '')
        else: o = f.get('objet', ''); cl = o if o in ('intelligence artificielle', 'gestion algorithmique du travail') else 'automatisation sans IA avérée' if o.startswith('automatisation') else 'homonyme ou autre sens'; det = o
        dec = ''
        if i in D.COMPLEMENT_DECISIONS:
            v, mot = D.COMPLEMENT_DECISIONS[i]; cl2 = v if v in ('intelligence artificielle', 'indéterminé', 'automatisation sans IA avérée') else cl
            if cl2 != cl: JOURNAL.append(dict(objet=i, entite=m.get('RAISON_SOCIALE'), avant='complément : ' + cl, apres='complément : ' + cl2, motif=mot, lecture='passage relu par la session principale dans le texte'))
            cl = cl2; dec = mot
        c = f.get('clause') or {}; eng = ' | '.join(e['engagement'] for e in E_par_texte.get(i, []))
        COMP.append(dict(identifiant=i, ensemble=ens, titre=m.get('TITRE_TXT'), entite=m.get('RAISON_SOCIALE'), siret=m.get('SIRET'), nature=m.get('NATURE'), date_de_signature=m.get('DATE_TEXTE'), date_de_depot=m.get('DATE_DEPOT'), date_de_premiere_diffusion=m.get('DATE_DIFFUSION'), url='https://www.legifrance.gouv.fr/acco/id/' + i,
            classe=cl, detail_de_la_lecture=det, indice=f.get('indice', ''), contenu=(f.get('contenu') or '').replace("'", '’'), clause_relevee=c.get('citation', ''), repere=c.get('repere', ''), avis_de_la_lecture_deleguee=c.get('avis', ''), decision_de_la_session_principale=dec, engagement=eng, note=f.get('note', ''), empreinte_sha256_du_fichier_d_origine=EMP.get(cle(i), ('', '', ''))[1]))
COMP.sort(key=lambda r: (r['ensemble'], r['date_de_signature'] or ''))
# les textes du complément qui parlent d'IA entrent au registre d'entreprise
for c in COMP:
    if c['classe'] != 'intelligence artificielle': continue
    i = c['identifiant']; f = FC[i]; e = E_par_texte.get(i, []); m = META[i]
    cat = {'formation': 'formation', 'gouvernance': 'gouvernance', 'règle d’usage': 'règle d’usage'}.get(c['contenu'], 'simple mention')
    r = dict(identifiant=i, numero_de_depot=m.get('NUMERO'), titre=c['titre'], entite=c['entite'], siret=c['siret'], niveau='non déterminé', code_unite_signataire=m.get('CODE_UNITE_SIGNATAIRE'), date_de_signature=c['date_de_signature'], date_de_depot=c['date_de_depot'], date_de_premiere_diffusion=c['date_de_premiere_diffusion'], url=c['url'],
        accord_initial_ou_avenant=('avenant' if m.get('NATURE') == 'AVENANT' else 'accord initial'), accord_lie='', note_sur_le_lien='', publication=('intégrale' if m.get('CONFORME_VERSION_INTEGRALE') == 'true' else 'partielle (notice : non conforme à la version intégrale)'),
        emplacement_de_l_ia={'titre': 'titre', 'intitulé': 'intitulé d’un chapitre ou article'}.get(f.get('emplacement'), 'corps du texte seulement'), emplacement_selon_le_programme='', le_motif_designe_l_ia='oui', categorie_principale=cat, contenus_releves=c['contenu'], clause_citee=c['clause_relevee'], repere=c['repere'], controle_de_la_citation='',
        famille_d_engagement=(f.get('clause') or {}).get('famille', ''), oblige_l_employeur=(f.get('clause') or {}).get('oblige_l_employeur', ''), lien_explicite_avec_l_ia='', date_ou_chiffre=(f.get('clause') or {}).get('date_ou_chiffre', ''), motif=(c['decision_de_la_session_principale'] or (f.get('clause') or {}).get('motif', '')),
        organise_des_departs=('oui' if re.search(r"rupture[s]? conventionnelle[s]? collective|\bRCC\b|d[ée]parts? volontaires?|cong[ée]s? de mobilit[ée]", c['titre'] or '', re.I) else 'non'), nombre_de_clauses_relevees=(1 if f.get('clause') else 0), niveau_de_preuve='', effectif_couvert='', lecture='paragraphes de mention lus par une lecture déléguée', extrait_tronque='', resume=c['note'],
        origine_du_candidat='complément : ' + c['ensemble'], statut_v1='absent du premier registre', statut_v2=(e[0]['statut'] if e else ('exclu : ' + ('demande syndicale' if 'demande' in (c['decision_de_la_session_principale'] or '') else 'sans date ni chiffre, ou constat') if f.get('clause') else 'sans clause relevée')), categorie_v2=(e[0]['categorie'] if e else ''), engagement=c['engagement'], niveau_de_lecture=('passages' if e else 'extrait'), changement=(e[0]['changement'] if e else 'nouveau texte pertinent'),
        empreinte_sha256_du_fichier_d_origine=c['empreinte_sha256_du_fichier_d_origine'], date_de_fin_selon_la_notice=m.get('DATE_FIN', ''), date_d_effet_selon_la_notice=m.get('DATE_EFFET', ''))
    if e: r['niveau_de_preuve'] = 'engagement écrit ; mise en œuvre non constatée ; résultat non mesuré'; JOURNAL.append(dict(objet=i, entite=c['entite'], avant='absent du premier registre', apres=e[0]['statut'] + ' ; ' + e[0]['categorie'], motif=e[0]['changement'], lecture=e[0]['lecture']))
    REG.append(r)
for r in REG:
    if r['engagement']: r['niveau_de_preuve'] = 'engagement écrit ; mise en œuvre non constatée ; résultat observé non mesuré ; effet attribuable à l’IA non établi'
colsR = [c for c in cols1 if c != 'statut'] + ['origine_du_candidat', 'statut_v1', 'statut_v2', 'categorie_v2', 'engagement', 'niveau_de_lecture', 'changement', 'date_d_effet_selon_la_notice', 'date_de_fin_selon_la_notice', 'empreinte_sha256_du_fichier_d_origine']
REG.sort(key=lambda r: (0 if r['engagement'] else 1, r['date_de_signature'] or ''))
ecrire('registres/REGISTRE-ACCORDS-ENTREPRISE.csv', REG, colsR)
colsC = list(COMP[0].keys()); ecrire('registres/REGISTRE-CANDIDATS-COMPLEMENTAIRES.csv', COMP, colsC)
shutil.copy(B1, os.path.join(OUT, 'registres/REGISTRE-ACCORDS-DE-BRANCHE.csv'))
# ---------------- cas décisifs
R = {r['identifiant']: r for r in REG}; ENG = []
for e in D.ENGAGEMENTS:
    x = dict(e); x['textes'] = ' | '.join(e['textes']); x['dates_de_signature'] = ' | '.join(R[t]['date_de_signature'] for t in e['textes']); x['emplacement_de_l_ia'] = ' | '.join(R[t]['emplacement_de_l_ia'] for t in e['textes']); x['adresses'] = ' | '.join(R[t]['url'] for t in e['textes'])
    x['niveau_de_preuve'] = 'engagement écrit seulement : ni mise en œuvre, ni résultat observé, ni effet attribuable à l’IA ne sont établis par le texte'; ENG.append(x)
colsE = ['engagement', 'entite', 'textes', 'dates_de_signature', 'adresses', 'emplacement_de_l_ia', 'categorie', 'famille', 'statut', 'reperes', 'qui', 'envers', 'a_quoi', 'conditions', 'duree', 'perimetre', 'type', 'lien_ia', 'limites', 'validite', 'niveau_de_preuve', 'lecture', 'changement']
ecrire('decisifs/CAS-DECISIFS.csv', ENG, colsE)
for i, x in D.EXCLUS.items(): pass
CIT = []; ncit = nok = 0
DECISIFS = sorted({t for e in D.ENGAGEMENTS for t in e['textes']} | set(D.EXCLUS))
for i in DECISIFS:
    P = paragraphes(i); tout = norm(' '.join(P)); m = META[i]
    ent = [f"IDENTIFIANT : {i}", f"NUMÉRO DE DÉPÔT : {m.get('NUMERO')}", f"TITRE DE LA NOTICE : {m.get('TITRE_TXT')}", f"ENTITÉ : {m.get('RAISON_SOCIALE')} (SIRET {m.get('SIRET')})", f"NATURE : {m.get('NATURE')}", f"SIGNATURE : {m.get('DATE_TEXTE')} ; DÉPÔT : {m.get('DATE_DEPOT')} ; PREMIÈRE DIFFUSION : {m.get('DATE_DIFFUSION')} ; EFFET (notice) : {m.get('DATE_EFFET')} ; FIN (notice) : {m.get('DATE_FIN')}",
           f"ADRESSE : https://www.legifrance.gouv.fr/acco/id/{i}", f"SOURCE : DILA, base ACCO, archive Freemium_acco_global_20261108-140000.tar.gz, fichier {m.get('DOCUMENT_BUREAUTIQUE')} ; licence ouverte 2.0 ; consulté le 28 novembre 2026", f"EMPREINTE SHA-256 DU FICHIER D’ORIGINE : {EMP.get(cle(i), ('', '', ''))[1] or 'non relevée'}", 'TEXTE : extrait par programme, un paragraphe par ligne ; les mentions automatiques des traitements de texte sont retirées ; la mise en forme et les tableaux sont aplatis.', '']
    open(os.path.join(OUT, 'donnees/textes_integraux', i + '.txt'), 'w', encoding='utf-8').write('\n'.join(ent + [f'§{k}: {t}' for k, t in enumerate(P)]))
    fp = os.path.join(W, 'relecture', f'fiche_{i}.json')
    if not os.path.exists(fp): continue
    shutil.copy(fp, os.path.join(OUT, 'donnees/fiches_relecture', f'fiche_{i}.json')); f = json.load(open(fp, encoding='utf-8'))
    def ajoute(role, rep, cit, extra=''):
        global ncit, nok
        if not cit: return
        mm = re.search(r'\d+', rep or ''); dans = bool(mm) and int(mm.group()) < len(P) and norm(cit) in norm(P[int(mm.group())]); ok = dans or norm(cit) in tout; ncit += 1; nok += ok
        CIT.append(dict(identifiant=i, entite=m.get('RAISON_SOCIALE'), role=role, repere=rep, citation=cit, precision=extra, controle=('retrouvée dans le paragraphe cité' if dans else 'retrouvée dans le texte, autre paragraphe' if ok else 'NON RETROUVÉE')))
    for c in f.get('clauses_ia') or []: ajoute('clause rattachée à l’IA', c.get('repere'), c.get('citation'), f"{c.get('categorie', '')} ; {c.get('type', '')} ; date ou chiffre : {c.get('date_ou_chiffre', '')}")
    for c in f.get('passages_limitant_la_portee') or []: ajoute('passage limitant la portée', c.get('repere'), c.get('citation'), c.get('effet', ''))
    ch = f.get('champ_d_application') or {}
    if isinstance(ch, dict): ajoute('champ d’application', ch.get('repere'), ch.get('citation'), ch.get('texte', ''))
    du = f.get('duree_et_dates') or {}
    for rep, c in zip(du.get('reperes') or [], du.get('citations') or []): ajoute('durée et dates', rep, c)
ecrire('decisifs/CITATIONS-DES-CAS-DECISIFS.csv', CIT, ['identifiant', 'entite', 'role', 'repere', 'citation', 'precision', 'controle'])
ecrire('decisifs/JOURNAL-AVANT-APRES.csv', JOURNAL, ['objet', 'entite', 'avant', 'apres', 'motif', 'lecture'])
# ---------------- données intermédiaires
F1 = json.load(open(os.path.join(W, 'lecture/fiches.json'), encoding='utf-8')); json.dump(F1, open(os.path.join(OUT, 'donnees/fiches_registre_premier_decompte.json'), 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(FC, open(os.path.join(OUT, 'donnees/fiches_complement.json'), 'w', encoding='utf-8'), ensure_ascii=False)
FB = [f for k in (0, 1) for f in json.load(open(os.path.join(W, f'lecture/resultats_branche{k}.json'), encoding='utf-8'))]; json.dump(FB, open(os.path.join(OUT, 'donnees/fiches_branche.json'), 'w', encoding='utf-8'), ensure_ascii=False)
for d, pats in (('lecture', ('corps_lot', 'branche_lot')), ('lecture2', ('sigle_lot', 'outils_lot', 'algo_lot', 'supp_lot'))):
    for fn in sorted(os.listdir(os.path.join(W, d))):
        if fn.endswith('.txt') and fn.startswith(pats): shutil.copy(os.path.join(W, d, fn), os.path.join(OUT, 'donnees/extraits', fn))
with open(os.path.join(OUT, 'donnees/extraits/titres_et_intitules.txt'), 'w', encoding='utf-8') as fo:
    for fn in sorted(os.listdir(os.path.join(W, 'lecture'))):
        if fn.startswith('ACCOTEXT') and fn.endswith('.txt'): fo.write(open(os.path.join(W, 'lecture', fn), encoding='utf-8').read() + '\n\n=====\n\n')
shutil.copy(os.path.join(ICI, 'decisions.py'), os.path.join(OUT, 'donnees/decisions.py'))
ecrire('donnees/EMPREINTES.csv', [['identifiant', 'fichier_dans_l_archive', 'taille_en_octets', 'sha256_du_fichier_d_origine', 'sha256_du_texte_extrait']] + [[r['identifiant'], META[r['identifiant']]['DOCUMENT_BUREAUTIQUE']] + list(EMP.get(cle(r['identifiant']), ('', '', ''))) for r in REG] + [[c['identifiant'], META[c['identifiant']]['DOCUMENT_BUREAUTIQUE']] + list(EMP.get(cle(c['identifiant']), ('', '', ''))) for c in COMP if c['ensemble'] == 'algorithme'])
# ---------------- comptages de recherche
ENS = json.load(open(os.path.join(W, 'ensembles_v2.json'))); SUPP = json.load(open(os.path.join(W, 'ensemble_supp.json'))); COUV = json.load(open(os.path.join(W, 'dep/couverture.json')))
DOCS = collections.Counter(); REG1 = {r['identifiant'] for r in REG if r['origine_du_candidat'] == 'motif fixé'}; K = collections.defaultdict(set)
for d in ('global', 'hebdo'):
    idx = {os.path.basename(m['DOCUMENT_BUREAUTIQUE']): i for i, m in META.items() if m['_d'] == d}
    for r in csv.reader(open(os.path.join(W, d, 'docs.csv'), encoding='utf-8'), delimiter=';'):
        if len(r) < 7 or not r[6]: continue
        i = idx.get(os.path.basename(r[1])); c = json.loads(r[6])
        if i is None: continue
        for k in ('ia_sigle', 'iag', 'outils', 'algorithme'):
            if c.get(k): K[k].add(i)
        if any(c.get(k) for k in ('ia_long', 'ia_generative', 'l_ia', 'ia_parentheses')): K['fixe'].add(i)
tot = collections.Counter()
for c in COUV['couverture'].values(): tot.update(c)
supp_tous = set().union(*[set(v) for v in SUPP['par_motif'].values()]) - {None}
sg, ou, al, su = set(ENS['sigle']), set(ENS['outils']) | set(ENS['iag']), set(ENS['algo']), set(SUPP['nouveaux'])
C = {'sigle seul': dict(documents=len(K['ia_sigle']), dans_le_registre=len(K['ia_sigle'] & REG1), uniques=len(sg), ecartes=len(sg) - sum(1 for c in COMP if c['ensemble'] == 'sigle seul')),
     'outil ou IAG': dict(documents=len(K['outils'] | K['iag']), dans_le_registre=len((K['outils'] | K['iag']) & REG1), uniques=len(ou)),
     'algorithme': dict(documents=len(K['algorithme']), dans_le_registre=len(K['algorithme'] & REG1), uniques=len(al)),
     'motif supplémentaire': dict(documents=len(supp_tous), dans_le_registre=len(supp_tous & REG1), uniques=len(su), ecartes=0, deja_dans_un_autre_ensemble=len(supp_tous - REG1 - su)),
     'recouvrements': len(sg & ou) + len(sg & al) + len(ou & al) + len(su & (sg | ou | al)), 'sans_texte': tot['texte_non_lu'], 'notices': COUV['notices'], 'texte_lu': tot['texte_lu'], 'motif_fixe_brut': len(K['fixe']), 'motif_fixe_apres_retrait_des_mentions_automatiques': len(REG1), 'publication_partielle': tot['publication_partielle']}
json.dump(C, open(os.path.join(OUT, 'donnees/comptages_de_recherche.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---------------- tables
ecrire('tables/COMPARAISON-DES-REGLES.csv', T.comparaison(ENG, REG)); ecrire('tables/UNITES-DE-COMPTE.csv', T.unites(ENG, REG)); ecrire('tables/RESULTATS-PAR-PERIMETRE.csv', T.perimetres(REG)); ecrire('tables/COUVERTURE-ET-DEDOUBLONNAGE.csv', T.couverture(COMP, C))
# avenants
AV = []; bys = collections.defaultdict(list)
for i, m in META.items(): bys[(m.get('SIRET') or '')[:9]].append(i)
for r in REG:
    if r['accord_initial_ou_avenant'] != 'avenant': continue
    AV.append(dict(identifiant=r['identifiant'], entite=r['entite'], titre=r['titre'], date_de_signature=r['date_de_signature'], accord_lie=r['accord_lie'], note=r['note_sur_le_lien'], statut_v2=r['statut_v2'], engagement=r['engagement'], autres_textes_de_la_meme_entite_dans_la_base=len(bys[r['siret'][:9]]) - 1,
        cas=('avenant signé depuis 2026 à un accord antérieur à 2026' if r['date_de_signature'] >= '2026-01-01' and (re.search(r'(19|20[01]\d|202[0-5])\b', r['titre'] or '') or (r['accord_lie'] and META.get(r['accord_lie'], {}).get('DATE_TEXTE', '9') < '2026')) else '')))
ecrire('tables/AVENANTS.csv', AV, list(AV[0].keys()))
# délais
q = lambda v, p: sorted(v)[min(len(v) - 1, int(len(v) * p))]; co = collections.defaultdict(list); sg_ = collections.defaultdict(list)
for m in META.values():
    try: s, dp, df = (datetime.date.fromisoformat(m[k]) for k in ('DATE_TEXTE', 'DATE_DEPOT', 'DATE_DIFFUSION'))
    except Exception: continue
    if m['DATE_DIFFUSION'] >= '2026-01': co[m['DATE_DIFFUSION'][:7]].append(((dp - s).days, (df - dp).days, (df - s).days))
    if m['DATE_TEXTE'] >= '2025-01': sg_[m['DATE_TEXTE'][:7]].append((df - s).days)
DL = [['cohorte', 'mois', 'accords', 'signature → dépôt : médiane (jours)', 'dépôt → diffusion : médiane', 'dépôt → diffusion : neuvième décile', 'signature → diffusion : médiane', 'signature → diffusion : neuvième décile', 'part diffusée plus d’un an après la signature']]
for k in sorted(co): v = co[k]; DL.append(['par mois de diffusion', k, len(v), q([x[0] for x in v], .5), q([x[1] for x in v], .5), q([x[1] for x in v], .9), q([x[2] for x in v], .5), q([x[2] for x in v], .9), f"{sum(x[2] > 365 for x in v)} sur {len(v)}"])
for k in sorted(sg_): v = sg_[k]; DL.append(['par mois de signature (accords déjà diffusés seulement)', k, len(v), '', '', '', q(v, .5), q(v, .9), ''])
ecrire('tables/DELAIS-DE-PUBLICATION.csv', DL)
PF = collections.Counter(); TH = collections.Counter()
for m in META.values():
    t = m.get('TITRE_TXT') or ''; lib = m.get('LIBELLE'); lib = lib if isinstance(lib, list) else [lib]
    for nom, rx in (('titre mentionnant une prime de partage de la valeur', r'partage de la valeur|\bPPV\b'), ('titre mentionnant l’intéressement', r'int[ée]ressement'), ('titre mentionnant la participation', r'\bparticipation\b'), ('titre mentionnant une rupture conventionnelle collective', r'rupture conventionnelle collective|\bRCC\b'), ('titre mentionnant un plan de sauvegarde de l’emploi', r"plan de sauvegarde de l[’']emploi|\bPSE\b"), ('titre mentionnant la performance collective', r'performance collective'), ('titre mentionnant une charte', r'\bcharte\b'), ('titre mentionnant une décision unilatérale', r'd[ée]cision unilat[ée]rale'), ('titre mentionnant un désaccord', r'd[ée]saccord')):
        if re.search(rx, t, re.I): PF[nom] += 1
    for x in lib:
        if x in ('Intéressement', 'Participation', 'PEE ou PEG', 'PERCO et PERCOI', 'Prime de partage des profits', 'Rupture conventionnelle collective', 'Performance collective (accord de compétitivité)', 'Accords de méthode (PSE)', "Supplément d'intéressement"): TH['thème de la notice : ' + x] += 1
ecrire('tables/PRESENCE-DE-FAIT-DANS-LA-BASE.csv', [['mesure', 'notices']] + sorted(PF.items()) + sorted(TH.items()) + [['nature de la notice : ' + k, v] for k, v in collections.Counter(m.get('NATURE') for m in META.values()).items()])
# ---------------- sources officielles
SRC = list(csv.DictReader(open(os.path.join(ICI, '..', 'pieces', 'SOURCES-OFFICIELLES.csv'), encoding='utf-8'), delimiter=';'))
def txt_page(src, fi):
    p = os.path.join(W, src, fi)
    if fi.endswith('.pdf'): import subprocess; return subprocess.run(['pdftotext', p, '-'], capture_output=True).stdout.decode('utf-8', 'ignore')
    return html.unescape(re.sub(r'<[^>]+>', ' ', open(p, encoding='utf-8', errors='ignore').read())) if fi.endswith('.html') else open(p, encoding='utf-8', errors='ignore').read()
S2 = []
for s in SRC:
    fi = s['page_enregistree']; dest = ''
    if fi:
        dest = 'lot1_' + fi.rsplit('.', 1)[0] + '.txt'; t = re.sub(r'[ \t]+', ' ', txt_page('officiel', fi)); open(os.path.join(OUT, 'pieces/pages_txt', dest), 'w', encoding='utf-8').write(t); ok = norm(s['passage']).lower() in norm(t).lower()
    S2.append(dict(repere=s['repere'], objet=s['objet'], source=s['source'], url=s['url'], date_de_consultation=s['date_de_consultation'], passage=s['passage'], page_txt=dest, controle=('retrouvé par programme dans la page enregistrée' if fi and ok else s['controle'])))
for k, c in enumerate(json.load(open(os.path.join(W, 'officiel2/citations.json'), encoding='utf-8'))):
    fi = c['fichier']; t = open(os.path.join(W, 'officiel2', fi), encoding='utf-8', errors='ignore').read(); dest = 'lot2_' + fi; open(os.path.join(OUT, 'pieces/pages_txt', dest), 'w', encoding='utf-8').write(t)
    S2.append(dict(repere=f'T{k + 1:02d}', objet=f"question {c.get('q')}", source=fi.rsplit('.', 1)[0], url=c.get('url', ''), date_de_consultation='2026-11-28', passage=c['citation'], page_txt=dest, controle=('retrouvé par programme dans la page enregistrée' if norm(c['citation']) in norm(t) else 'NON RETROUVÉ')))
ecrire('pieces/SOURCES-OFFICIELLES.csv', S2, list(S2[0].keys()))
json.dump(dict(citations_decisives=ncit, citations_decisives_retrouvees=nok, registre=len(REG), complement=len(COMP), journal=len(JOURNAL), sources=len(S2), sources_ok=sum(s['controle'].startswith('retrouvé') for s in S2)), open(os.path.join(OUT, 'donnees/bilan_de_construction.json'), 'w'), ensure_ascii=False)
print('registre', len(REG), collections.Counter(r['origine_du_candidat'] for r in REG)); print('sens', collections.Counter(r['le_motif_designe_l_ia'][:12] for r in REG)); print('statuts v2', collections.Counter(r['statut_v2'] for r in REG).most_common(12)); print('catégories', collections.Counter(r['categorie_v2'] for r in REG))
print('complément', len(COMP), collections.Counter((c['ensemble'], c['classe']) for c in COMP)); print('citations décisives', ncit, nok, '| journal', len(JOURNAL), '| sources', len(S2), sum(s['controle'].startswith('retrouvé') for s in S2))
for f in ('COMPARAISON-DES-REGLES', 'UNITES-DE-COMPTE', 'RESULTATS-PAR-PERIMETRE', 'COUVERTURE-ET-DEDOUBLONNAGE'):
    print('\n' + f); [print('  ', l) for l in csv.reader(open(os.path.join(OUT, 'tables', f + '.csv'), encoding='utf-8'), delimiter=';')]
print(json.dumps(C, ensure_ascii=False))
