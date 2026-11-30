# -*- coding: utf-8 -*-
import os, sys, json, re, csv, shutil, copy, collections
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); import outils as o, chemins, donnees_cloture as d
B = '/home/user/bascule_paquet/'; OUT = os.path.join(ICI, '..', 'paquet'); RC = B + 'cloture-2026-11-29/recu/'; CG = RC + 'bascule-ia/echanges/retours/2026-11-29-controle-global/'
LECT = 'Fable, lecture directe (29 novembre 2026)'
shutil.rmtree(OUT, ignore_errors=True)
for s in ('fiches', 'corrections', 'passages', 'consequences-157', 'acteurs', 'estimations-216', 'scenarios-133', 'rendu', 'sources', 'methode'): os.makedirs(os.path.join(OUT, s))
W = lambda rel, ent, L: o.ecrire(os.path.join(OUT, rel), ent, L)
F0 = json.load(open(B + 'fiches39-2026-11-29/paquet/fiches/FICHES-CONSOLIDEES.json', encoding='utf-8')); F = copy.deepcopy(F0); FD = {f['id']: f for f in F}
EV = json.load(open(B + 'global-2026-11-28/relais/REFERENCE-216-EVENEMENTS.json', encoding='utf-8'))['evenements']
TX = {f['id']: f for f in json.load(open(CG + 'TEXTES-CALCULES-220.json', encoding='utf-8'))['fiches']}
FL = json.load(open(CG + 'FILE-DE-LECTURE-FABLE.json', encoding='utf-8'))['lignes']
# sources jointes
SRC = {'v2': ('arxiv_2503.17473_v2.txt', B + 'recherches-2026-11-29/sources/arxiv_2503.17473_v2.html', 'https://arxiv.org/html/2503.17473v2'), 'v1': ('arxiv_2503.17473_v1.txt', B + 'recherches-2026-11-29/sources/arxiv_2503.17473_v1.html', 'https://arxiv.org/html/2503.17473v1')}
import html as H
def txt(p):
    t = open(p, encoding='utf-8', errors='replace').read(); t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S); return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', t)))
for k, (nom, p, url) in SRC.items():
    t = txt(p); a = t.find('Abstract A'); 
    lim = t.find('Limitations and Future Work') if k == 'v2' else t.find('3.4 Limitations We acknowledge')
    open(os.path.join(OUT, 'sources', nom), 'w', encoding='utf-8').write('Source : %s\nConsultée le 29 novembre 2026. Extraits : auteurs et résumé, puis section des limites.\n\n%s\n\n[…]\n\n%s\n' % (url, t[max(0, a - 1300):a + 1700], t[lim:lim + 1500]))
shutil.copy(B + d.BARO, os.path.join(OUT, 'sources', 'barometre_numerique_2026.txt'))
for f in os.listdir(B + 'recherches-2026-11-29/paquet/sources'): shutil.copy(B + 'recherches-2026-11-29/paquet/sources/' + f, os.path.join(OUT, 'sources', f))
PIE = B + 'fiches39-2026-11-29/paquet/sources/pieces/'
def trouve(passage):
    s = o.serre(passage); r = []
    for f in sorted(os.listdir(os.path.join(OUT, 'sources'))):
        if s in o.serre(open(os.path.join(OUT, 'sources', f), encoding='utf-8', errors='replace').read()): r.append('sources/' + f)
    return r
def champ(f, ch):
    g = re.match(r'(\w+)\[(\d+)\]\.(\w+)$', ch); return f[g.group(1)][int(g.group(2))][g.group(3)] if g else f[ch]
def pose(f, ch, a, b):
    g = re.match(r'(\w+)\[(\d+)\]\.(\w+)$', ch)
    if g: f[g.group(1)][int(g.group(2))][g.group(3)] = f[g.group(1)][int(g.group(2))][g.group(3)].replace(a, b)
    else: f[ch] = f[ch].replace(a, b)
# pièces nécessaires aux corrections à passage issu des fiches
for fi in ('TH-POPULATION-C1', 'TH-POUVOIR-C3'):
    for p in FD[fi]['passages']:
        n = p['fichier'].replace('/sources/', '__').replace('/', '__')
        if 'steventon' in n or 'bdt_vsa_bilan' in n: shutil.copy(PIE + n, os.path.join(OUT, 'sources', n.split('__')[-1]))
C = []
for i, (fi, dim, ch, a, b, src, pas, portee, lim, st) in enumerate(d.COR, 1):
    assert a in champ(FD[fi], ch), (fi, ch, a[:40]); pose(FD[fi], ch, a, b)
    ou = trouve(pas) if pas else []; assert not pas or ou, (fi, pas)
    C.append(['CL-%03d' % i, fi, dim, ch, a, b, src or 'aucune : la correction nuance une affirmation sans preuve', ' ; '.join(ou), pas, portee, lim, 'oui' if ou else 'sans objet', 'sans objet', 'oui', LECT, st])
ENT = ['correction', 'fiche', 'dimension', 'champ', 'avant exact', 'après exact', 'source et version', 'repère (fichier joint)', 'passage', 'portée', 'limite', 'passage retrouvé', 'calcul refait', 'interprétation relue', 'lecteur', 'statut']
W('corrections/CORRECTIONS.csv', ENT, C); json.dump([dict(zip(ENT, c)) for c in C], open(os.path.join(OUT, 'corrections', 'CORRECTIONS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
W('corrections/JOURNAL-AVANT-APRES.csv', ['correction', 'fiche', 'champ', 'avant', 'après'], [[c[0], c[1], c[3], c[4], c[5]] for c in C])
AJ = []
for fi, quoi, src, pas in d.AJ:
    ou = trouve(pas); assert ou, pas; AJ.append([fi, quoi, src, ' ; '.join(ou), pas, LECT]); FD[fi].setdefault('passages_proposes', []).append(dict(ce_que_cela_etablit=quoi, source=src, citation=pas))
W('corrections/AJOUTS-DE-PASSAGES.csv', ['fiche', 'ce que le passage établit', 'source', 'fichier joint', 'passage', 'lecteur'], AJ)
for f in F:
    b, p = d.BP[f['id']]; f['statut_du_benefice'] = b; f['statut_du_prejudice'] = p
    f.setdefault('relecture_directe', {})['seconde_passe'] = dict(lecteur=LECT, champs='bénéficiaires, pénalisés, compléments, signaux (lus) ; 25 passages en contexte long', corrections=[c[0] for c in C if c[1] == f['id']])
json.dump(F, open(os.path.join(OUT, 'fiches', 'FICHES-CONSOLIDEES-2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
W('fiches/BENEFICES-ET-PREJUDICES-39.csv', ['fiche', 'bénéficiaires (texte)', 'statut du bénéfice', 'personnes pénalisées (texte)', 'statut du préjudice', 'signaux observables', 'lecteur'], [[f['id'], f['beneficiaires'], f['statut_du_benefice'], f['penalises'], f['statut_du_prejudice'], 'lus, non vérifiés un à un', LECT] for f in F])
PA = {(r[0], r[1]): r for r in o.lire(B + 'fiches39-2026-11-29/paquet/sources/PASSAGES.csv')[1]}
W('passages/RELECTURE-EN-CONTEXTE-LONG.csv', ['fiche', 'passage', 'pièce (lot du 29 novembre)', 'citation', 'verdict précédent', 'verdict après contexte long', 'constat', 'lecteur'], [[a, b, PA[(a, b)][2], PA[(a, b)][4], PA[(a, b)][8], v, c, LECT] for a, b, v, c in d.P25])
# 157 événements sans fiche
S157 = [l['objet_id'] for l in FL if l['dimension'] == 'consequence' and l['etat_realisation'] == 'a_evaluer']
BR = collections.defaultdict(list)
for f in json.load(open(B + 'global-2026-11-28/paquet/fiches/FICHES.json', encoding='utf-8')) if os.path.exists(B + 'global-2026-11-28/paquet/fiches/FICHES.json') else F:
    for e in f.get('evenements', []): BR[EV[e]['parent']].append(f['id'])
mes = re.compile(r'\d|E\d{3,}|PREC-|essai|expérience|Canada|États-Unis|américain|britannique')
L157 = []; LC = []
for e in S157:
    x = EV[e]; A = x.get('ampleur_si_l_evenement_survient') or {}; Cq = x.get('consequences') or []
    for c in Cq: LC.append([e, c['id'], c['sens'], c['texte'], c.get('population_concernee', ''), 'mesure citée dans le libellé (souvent ailleurs qu’en France)' if mes.search(c['texte']) else 'hypothétique : aucune mesure citée', 'libellé lu par ' + LECT + ' ; sources non relues'])
    L157.append([e, x['titre'], x['parent'], A.get('comment', ''), A.get('qui', ''), ' / '.join(c['texte'] for c in Cq if c['sens'].startswith('pos')) or 'aucun effet positif renseigné', ' / '.join(c['texte'] for c in Cq if not c['sens'].startswith('pos')) or 'aucun effet négatif renseigné', len(A.get('combien') or []), x.get('part_attribuable_a_l_ia', ''), A.get('quand', ''), x.get('duree_des_effets_etat') or 'non renseignée', 'non documentée', ' ; '.join(sorted(set(BR.get(x['parent'], [])))) or 'aucune', 'documenté par rapprochement de la référence ; libellés de conséquences lus ; mécanisme, ampleur et sources non relus dans cette session'])
W('consequences-157/CONSEQUENCES-157.csv', ['événement', 'titre', 'chemin', 'mécanisme (référence)', 'personnes concernées (référence)', 'effets positifs (référence)', 'effets négatifs (référence)', 'nombre de grandeurs d’ampleur', 'part attribuable à l’IA (référence)', 'délai (référence)', 'durée des effets', 'réversibilité', 'fiches de conséquence du même chemin', 'état de la documentation'], L157)
W('consequences-157/LIBELLES-DE-CONSEQUENCES.csv', ['événement', 'conséquence', 'sens', 'libellé', 'population', 'statut de preuve du libellé', 'lecture'], LC)
# acteurs : titulaires nommés
TI = collections.defaultdict(set)
for e, x in EV.items():
    for a in x['acteurs']: TI[(a['code'], a['role'], a['titulaire_affiche'], a['date_de_verification'])].add(e)
nom = lambda t: not re.search('non vérifié|multiples|sans titulaire|collecti|aucun|non nommé|^$', t, re.I)
LT = [[k[0], k[1], k[2], k[3], len(v), 'oui' if nom(k[2]) else 'non', 'aucune source officielle datée jointe aux fichiers reçus ; identité non vérifiée par moi' if nom(k[2]) else ''] for k, v in sorted(TI.items())]
W('acteurs/TITULAIRES-AFFICHES.csv', ['acteur', 'rôle', 'titulaire affiché (référence)', 'date de vérification déclarée', 'événements', 'personne nommée', 'constat'], LT)
# 216 estimations
AU = {r[0]: r for r in o.lire(B + 'audit-estimations-2026-11-27/TABLE-AUDIT.csv')[1]}
FA = {r[0]: r[5] for r in o.lire(B + 'fiches39-2026-11-29/paquet/definitions-216/FAITS-ANTERIEURS.csv')[1]}
LE = []
for e, x in EV.items():
    D = x['definition']; a = x.get('estimation_actuelle') or {}; R = x.get('raisonnement') or {}; S = x.get('estimations_par_seuil') or []
    pub = [s.get('code') for s in x.get('sources') or [] if isinstance(s, dict) and str(s.get('code', '')).startswith('PUB')]
    manq = [k for k in ('population', 'territoire', 'seuil', 'echeance', 'critere_de_constat') if not str(D.get(k) or '').strip()]
    t = TX[e]['probabilite_calculee']
    LE.append([e, x['etat'], '' if a.get('centrale_pct') is None else a['centrale_pct'], ' à '.join(map(str, a.get('fourchette_de_jugement_pct') or [])), a.get('confiance', ''), ' ; '.join(manq) or 'aucun', len(R.get('pour') or []) if isinstance(R, dict) else '', len(R.get('contre') or []) if isinstance(R, dict) else '', len(pub), len(S), FA.get(e, ''), AU.get(e, [''] * 7)[6] if e in AU else 'non audité le 27 novembre', 'oui' if 'on calibré' in t else 'non', 'oui' if (not S or 'Ce pourcentage porte sur' in t) else 'NON', 'aucune : contrôle de forme et rapprochement, sans réestimation'])
W('estimations-216/CONTROLE-216.csv', ['événement', 'état', 'estimation centrale % (recopiée)', 'fourchette (recopiée)', 'confiance (recopiée)', 'champs de définition vides', 'arguments pour', 'arguments contre', 'probabilités publiées rattachées', 'issues ou seuils multiples', 'fait antérieur relevé', 'avis de l’audit du 27 novembre', 'texte calculé : « non calibré » affiché', 'texte calculé : issue de tête nommée', 'révision proposée'], LE)
# 133 scénarios
SC = json.load(open(RC + 'bascule-ia/dist/data/scenarios.json', encoding='utf-8'))['entries']; ABS = {r[0] for r in list(csv.reader(open(CG + 'SCENARIOS-A-AJOUTER.csv', encoding='utf-8')))[1:]}
LS = []
for s in SC:
    P = s.get('primary_sources') or []; rd = collections.Counter(p.get('reading') for p in P); pr = s.get('probability') or {}
    cl = 'non sourçable (conservé comme tel)' if s['status'] == 'unsourced_kept' else ('source primaire lue' if rd.get('primaire') else ('source d’origine identifiée, à relire' if rd.get('a_relire') else ('connu par la presse seulement' if rd.get('presse') else 'aucune source primaire renseignée')))
    lk = s.get('links') or {}; ratt = [k for k in ('functions', 'cap_indicators', 'blind_spots') if lk.get(k)]
    LS.append([s['id'], s['theme'], s.get('title_fr') or s['title'], s.get('reference_lead', ''), 'prévision publiée par un tiers' if s.get('author_type') == 'external_lead' else 'hypothèse de l’observatoire', cl, len(P), len(s.get('secondary_sources') or []), (pr.get('as_stated') or '') and ('%s (%s)' % (pr.get('as_stated'), pr.get('stated_by'))), 'probabilité d’auteur, jamais un jugement Bascule' if pr else 'aucune probabilité', (s.get('audit') or {}).get('level', ''), (s.get('audit') or {}).get('date', ''), 'oui' if s.get('attribution_check') else '', 'absent de la matrice' if s['id'] in ABS else 'suivi dans la matrice', ' ; '.join(ratt) or 'aucun rattachement renseigné', 'audit de premier passage du 24-25 novembre repris du référentiel ; non relu dans cette session'])
W('scenarios-133/SCENARIOS-133.csv', ['scénario', 'thème', 'titre', 'référence', 'nature', 'provenance', 'sources d’origine', 'sources secondaires', 'probabilité telle que publiée', 'statut de la probabilité', 'niveau d’audit au référentiel', 'date d’audit', 'attribution déjà contrôlée', 'matrice', 'rattachements renseignés', 'état de lecture'], LS)
# rendu calculé : préparation
RD = []
multi = [e for e, x in EV.items() if x.get('estimations_par_seuil')]
RD.append(['R-01', 'issues multiples', '%d événements sur %d nomment l’issue du pourcentage de tête' % (sum('Ce pourcentage porte sur' in TX[e]['probabilite_calculee'] for e in multi), len(multi)), 'conforme à la demande du lot de revue'])
RD.append(['R-02', 'mention « non calibré »', '%d textes calculés sur %d événements à estimation active' % (sum('on calibré' in TX[e]['probabilite_calculee'] for e in EV if EV[e].get('prevision_active')), sum(1 for e in EV if EV[e].get('prevision_active'))), ''])
RD.append(['R-03', 'titulaires nommés', '%d textes calculés sur %d affichent des personnes nommées avec la mention « Identité selon le dossier » ; %d couples acteur-personne dans la référence' % (sum('Identité selon' in t['acteurs_calcules'] for t in TX.values()), len(TX), sum(1 for l in LT if l[5] == 'oui')), 'écart à vérifier : aucune source officielle datée n’accompagne ces noms dans les fichiers reçus'])
for f0 in F0:
    for e in f0['evenements']:
        t = json.dumps(TX.get(e, {}), ensure_ascii=False); a = f0['texte_pour_le_lecteur'][:70]
        RD.append(['R-F', f0['id'] + ' / ' + e, 'texte pour le lecteur de la fiche %s dans le texte calculé de l’événement' % ('présent' if a in t else 'absent'), ''])
n_pres = sum(1 for r in RD if r[0] == 'R-F' and 'présent' in r[2]); RD = [r for r in RD if r[0] != 'R-F'] + [['R-04', 'fiches de conséquences', 'le texte pour le lecteur des 39 fiches apparaît dans %d textes calculés d’événements sur %d rattachements' % (n_pres, sum(len(f['evenements']) for f in F0)), 'les fiches ne semblent pas affichées telles quelles dans les pages d’événements : la confrontation devra porter sur l’écran où elles s’affichent']]
W('rendu/PREPARATION-CONFRONTATION.csv', ['contrôle', 'objet', 'constat sur les textes calculés (pas une capture du navigateur)', 'remarque'], RD)
os.makedirs(os.path.join(OUT, 'recu')); shutil.copy(B + 'fiches39-2026-11-29/paquet/fiches/FICHES-CONSOLIDEES.json', os.path.join(OUT, 'recu', 'FICHES-CONSOLIDEES-lot-du-29-novembre.json'))
json.dump({e: dict(centrale=(x.get('estimation_actuelle') or {}).get('centrale_pct'), etat=x['etat']) for e, x in EV.items()}, open(os.path.join(OUT, 'recu', 'ESTIMATIONS-DE-REFERENCE-extrait.json'), 'w', encoding='utf-8'), ensure_ascii=False)
for m in ('outils.py', 'chemins.py', 'donnees_cloture.py', 'construire.py', 'voir3.py'): shutil.copy(os.path.join(ICI, m), os.path.join(OUT, 'methode', m))
shutil.copy(os.path.join(ICI, 'rejouer.py'), os.path.join(OUT, 'rejouer.py'))

# instruction des 157 événements (seconde session)
import glob as _g, importlib.util as _iu
NT = {}
def _mod(f):
    sp = _iu.spec_from_file_location('m', f); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); return m
for f in sorted(_g.glob(os.path.join(ICI, '..', 'notes157', 'n0[1-7].py'))):
    for t in _mod(f).N: NT[t[0]] = t
for t in _mod(os.path.join(ICI, '..', 'notes157', 'n08.py')).notes([e for e in S157 if e.startswith('EVP')], EV): NT.setdefault(t[0], t)
assert sorted(NT) == sorted(S157), sorted(set(S157) ^ set(NT))
RV = {r[0]: r[2] for r in o.lire(B + 'livrables-claude-2026-11-27-v13e/integration/sources_references.csv')[1]}
def num(v):
    try: return float(str(v).replace(' ', '').replace(',', '.'))
    except Exception: return None
CA = []
for e in S157:
    for g in (EV[e].get('ampleur_si_l_evenement_survient') or {}).get('combien') or []:
        fo = str(g.get('formule') or ''); codes = re.findall(r"ref\('([^']+)'\)", fo); vals = {c: num(RV.get(c)) for c in codes}
        if any(v is None for v in vals.values()) or not re.fullmatch(r"[0-9eE\.\+\-\*/\(\) ,a-z_'A-Z0-9\-]*", fo): st, res = 'non recalculable par programme', ''
        else:
            try:
                res = eval(fo, {'__builtins__': {}}, {'ref': lambda c: vals[c], 'abs': abs}); va = num(g.get('valeur'))
                st = 'recalcul concordant' if va is not None and abs(res - va) <= max(0.006 * abs(va), 0.006) else ('écart d’arrondi' if va is not None and abs(res - va) <= 0.02 * abs(va) + 0.5 else 'ÉCART')
            except Exception: st, res = 'non recalculable par programme', ''
        CA.append([e, g.get('grandeur'), g.get('valeur'), g.get('unite'), g.get('nature'), fo, res if res == '' else round(res, 4), st])
W('consequences-157/CALCULS-REFAITS.csv', ['événement', 'grandeur', 'valeur affichée', 'unité', 'nature déclarée', 'formule', 'résultat recalculé', 'verdict du calcul'], CA)
ca = collections.Counter(c[7] for c in CA)
IN = []
for e in S157:
    t = NT[e]; x = EV[e]; A = x.get('ampleur_si_l_evenement_survient') or {}; nc = [c[7] for c in CA if c[0] == e]
    IN.append([e, x['titre'], x['parent'], t[1], ' / '.join(c['texte'] for c in x.get('consequences') or []) or 'aucune conséquence renseignée', A.get('qui', ''), t[2], t[3], t[4], t[5], A.get('quand', ''), 'inconnue : non renseignée dans la référence', 'inconnue : absente de la référence', t[6], 'aucune grandeur' if not nc else ('tous concordants' if all(v == 'recalcul concordant' for v in nc) else ' ; '.join(sorted(set(nc)))), 'oui : dossier de l’événement lu en entier', 'non', t[7], LECT])
W('consequences-157/INSTRUCTION-157.csv', ['événement', 'titre', 'chemin', 'nature du lien entre l’événement et ses conséquences', 'conséquences (référence)', 'personnes touchées (référence)', 'statut du bénéfice', 'statut du préjudice', 'nature des grandeurs', 'attribution à l’IA', 'horizon (référence)', 'durée', 'réversibilité', 'passages : état de la relecture', 'calculs refaits', 'interprétation relue', 'rendu contrôlé', 'constat', 'lecteur'], IN)
PM = [[e, 'consequence', 'passage_retrouve', 'partiel' if 'non relues' not in NT[e][6] else 'non_evalue', 'calcul_refait', 'oui' if any(c[0] == e for c in CA) else 'sans_objet', 'interpretation_relue', 'oui', 'rendu_controle', 'non_evalue', 'consequences-157/INSTRUCTION-157.csv', LECT, 'proposition : la matrice du dépôt reste seule source d’état'] for e in S157]
W('PROPOSITIONS-DE-MISE-A-JOUR-DE-LA-MATRICE.csv', ['objet', 'dimension', 'cellule', 'valeur proposée', 'cellule ', 'valeur proposée ', 'cellule  ', 'valeur proposée  ', 'cellule   ', 'valeur proposée   ', 'preuve', 'vérificateur', 'nature'], PM)
dec2 = dict(instruits=len(IN), relus_ligne=sum(1 for e in S157 if 'non relues' not in NT[e][6]), calculs=dict(ca), liens=dict(collections.Counter(i[3].split(' :')[0].split(' ;')[0] for i in IN)), ben=dict(collections.Counter(i[6].split(' ')[0] for i in IN)), pre=dict(collections.Counter(i[7].split(' ')[0] for i in IN)), constats=sum(1 for i in IN if i[17]), jugements=sum(1 for i in IN if 'jugement de Bascule' in i[9]))
json.dump(dec2, open(os.path.join(ICI, 'decompte2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(dec2, ensure_ascii=False))
os.makedirs(os.path.join(OUT, 'methode', 'notes157'), exist_ok=True)
for f in _g.glob(os.path.join(ICI, '..', 'notes157', 'n*.py')): shutil.copy(f, os.path.join(OUT, 'methode', 'notes157'))

for m in ('SYNTHESE.md', 'REPRISE.md', 'INVENTAIRE-DES-FICHIERS-RECUS.md', 'DIFFERENCES-DEPUIS-LE-LOT-PRECEDENT.md', 'PIECES-DEMANDEES.md'): shutil.copy(os.path.join(ICI, '..', 'documents', m), os.path.join(OUT, m))
dec = dict(corrections=len(C), ajouts=len(AJ), p25=dict(collections.Counter(p[2] for p in d.P25)), ev157=len(L157), libelles=len(LC), lib_statut=dict(collections.Counter(l[5][:12] for l in LC)), sans_conseq=sum(1 for l in L157 if l[5].startswith('aucun') and l[6].startswith('aucun')), titulaires=sum(1 for l in LT if l[5] == 'oui'), est=len(LE), def_vides=sum(1 for l in LE if l[5] != 'aucun'), sans_contre=sum(1 for l in LE if l[7] == 0), pub=sum(1 for l in LE if l[8]), avis=dict(collections.Counter(l[11] for l in LE)), tete=sum(1 for l in LE if l[13] == 'NON'), sc=len(LS), sc_prov=dict(collections.Counter(l[5] for l in LS)), sc_proba=sum(1 for l in LS if l[8]), sc_ratt=sum(1 for l in LS if not l[14].startswith('aucun')), rendu=[r[2] for r in RD])
json.dump(dec, open(os.path.join(ICI, 'decompte.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(dec, ensure_ascii=False, indent=1))
