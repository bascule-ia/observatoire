"""Intègre les lots A à E des branches complètes du 5 décembre 2026 (plan : PLAN.md de ce dossier).

Lit tous les lot-*/resultats/lot-*.json de ce dossier (et essai/resultats/lot-essai.json avec --essai), fusionne, contrôle, puis,
avec --ecrire seulement, écrit :
- dist/exports-v13/documents_evenements.csv (créé ; une ligne par couple document–événement), déclaré dans RELATIONS.csv,
  DICTIONNAIRE-DES-CHAMPS.csv, _fichiers.json et dist/data/connaissances.json ;
- les références REF-VEI-… dans sources_references.csv ET atlas-v13-data.js (références, objet identique), et leur lien à
  l'événement dans evenement_sources.csv ; les limites ajoutées aux références existantes (references_limites) ;
- les conséquences (consequences.csv, numérotation -P<n>/-N<n> à la suite), les ampleurs (impacts_chiffres.csv), les estimations
  (estimations_reexaminees.csv) et les lignes « historique_rechiffrage » du lot D (estimations_historique.csv), toutes datées ;
- documents.csv et connaissances.json : champs modifiés par documents_maj (ancienne valeur gardée dans la couche d'affichage) ;
- dist/exports-v13/contradictions_evenements.csv (lot I, 3e vague : clé « contradictions_evenements » des lots ; une ligne par
  couple contradiction–événement), déclaré comme documents_evenements.csv ; identifiant des lignes de contradictions.csv : voir
  id_contradiction() ;
- dist/corrections-finales-data.js : clés ajouts_2026_12_05 (sources, conséquences, ampleurs, liens vers la veille, limites,
  contradictions) et rechiffrage_2026_12_05 (estimations) ; les autres clés ne sont pas touchées.
evenements.csv et observatoire.json restent strictement inchangés (contrôlé par empreinte).

Règles de fusion : un seul lien par couple document–événement, une ampleur par événement et grandeur, une estimation par
événement ; le lot D passe en premier (ses verdicts priment sur les estimations des autres lots), puis A, B, C, E, puis l'essai.
Contrôles : document et événement connus, passage retrouvé tel quel (après norm() de veille-2026-12-01/integrer.py) dans la
pièce citée, formule recalculée sans eval (calculate() de echanges/outils/controler_calculs_etape2.py, tolérance 0,6 %),
codes de référence en double refusés, aucune estimation sans signal, motif et source connue, ancienne valeur égale au chiffre
affiché. Un élément en erreur est écarté ; --ecrire refuse d'écrire s'il en reste, sauf --ecarter (écrit le reste).

Idempotent : les lignes que ce script a posées (repérées par leur marque datée) sont retirées puis reposées à l'identique ;
une seconde exécution ne change aucun octet.
Usage, depuis n'importe où : python3 -B integrer_branches.py [--cap RACINE_CAP] [--essai] [--ecrire [--ecarter]] [--rapport F.json]
Ne pas relancer ensuite rechiffrage_45.py : il réécrit estimations_reexaminees.csv sans les lignes du 5 décembre.
"""
import argparse, ast, collections, csv, glob, hashlib, importlib.util, io, json, math, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
DATE = '2026-12-05'
DATE_TEXTE = '5 décembre 2026'
LOT_REF = 'branches-2026-12-05'
CLE, CLE_R = 'ajouts_2026_12_05', 'rechiffrage_2026_12_05'
TOL = 0.006
LIENS = {'renforce', 'fragilise', 'nuance', 'mesure_directe', 'contexte'}
COMPARABILITE = {'', 'meme_champ', 'autre_champ', 'autre_pays'}
SENS = {'positive': 'positive', 'negative': 'négative', 'négative': 'négative'}
MARQUE_CSQ = ' ; ajoutée le %s d’après ' % DATE
MARQUE_AMP = ' [ajout du %s d’après ' % DATE
MARQUE_HIST = '[branches du %s]' % DATE
CHAMPS_DE = ['document', 'evenement', 'lien', 'grandeur', 'valeur', 'passage', 'explication', 'date']
DEF_DE = {
    'document': 'Identifiant du document de la veille (DOC-VEI-…), clé de documents.csv.',
    'evenement': 'Identifiant de l’événement relié (EVT-… ou EVP-…), clé de evenements.csv.',
    'lien': 'renforce, fragilise, nuance, mesure_directe (le document mesure ce que l’événement observe) ou contexte.',
    'grandeur': 'Grandeur citée par le document pour cet événement, si elle existe.',
    'valeur': 'Valeur de la grandeur, telle que publiée ; vide si le lien n’est pas chiffré.',
    'passage': 'Passage mot pour mot de la pièce, retrouvé par contrôle automatique.',
    'explication': 'Ce que le document apporte à l’événement.',
    'date': 'Date de l’ajout du lien.',
}
ROLE_DE = 'Liens entre documents de la veille et événements (renforce, fragilise, nuance, mesure directe, contexte), avec passage vérifié.'
# Contradictions rattachées aux événements (lot I, 3e vague du 5 décembre 2026).
CHAMPS_CE = ['contradiction', 'famille_de_veille', 'hypothese', 'evenement', 'comparabilite', 'explication', 'date']
DEF_CE = {
    'contradiction': 'Identifiant de la contradiction : CTR- suivi des 8 premiers caractères hexadécimaux (majuscules) du SHA-1 du texte UTF-8 '
                     '« famille_de_veille|hypothese » de contradictions.csv (champs tels quels). Stable si l’ordre des lignes change ; '
                     'change si l’hypothèse ou la famille est réécrite.',
    'famille_de_veille': 'Famille de veille de la contradiction, recopiée de contradictions.csv (avec hypothese : clé de jointure).',
    'hypothese': 'Hypothèse confrontée aux sources, recopiée de contradictions.csv.',
    'evenement': 'Identifiant de l’événement que la contradiction touche (EVT-… ou EVP-…), clé de evenements.csv.',
    'comparabilite': 'meme_champ, autre_champ (la contradiction porte sur une grandeur voisine) ou autre_pays.',
    'explication': 'Ce que la contradiction éclaire dans l’événement, et les limites du rapprochement.',
    'date': 'Date du rattachement.',
}
ROLE_CE = 'Contradictions (hypothèses confrontées aux sources, contradictions.csv) rattachées aux événements qu’elles touchent.'


def id_contradiction(r):
    """Identifiant déterministe d'une ligne de contradictions.csv (qui n'a pas de clé) : CTR-<8 hex du SHA-1 de « famille|hypothèse »>.
    La famille est nécessaire : deux lignes ont la même hypothèse (« La France est en retard d'adoption de l'IA »)."""
    return 'CTR-' + hashlib.sha1(('%s|%s' % (r['famille_de_veille'], r['hypothese'])).encode('utf-8')).hexdigest()[:8].upper()


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


B = charger('base_veille', ICI + '../veille-2026-12-01/integrer.py')
K = charger('calculs', ICI + '../../outils/controler_calculs_etape2.py')
norm = B.norm


def lire(path):
    src = open(path, encoding='utf-8', newline='').read()
    r = list(csv.DictReader(io.StringIO(src), delimiter=';'))
    return src, next(csv.reader(io.StringIO(src), delimiter=';')), r


def texte_csv(champs, rows, nl):
    o = io.StringIO()
    w = csv.DictWriter(o, fieldnames=champs, delimiter=';', extrasaction='ignore', lineterminator=nl)
    w.writeheader(); w.writerows(rows)
    return o.getvalue()


def nl_de(src):
    return '\r\n' if '\r\n' in src else '\n'


def lire_js(path):
    t = open(path, encoding='utf-8', newline='').read()
    i = t.index('{')
    d, fin = json.JSONDecoder().raw_decode(t[i:])
    return t, i, fin, d


def ecrire_js(path, t, i, fin, d):
    return t[:i] + json.dumps(d, ensure_ascii=False) + t[i + fin:]


def s(x):
    return '' if x is None else str(x)


def nombre(v):
    try:
        x = K.number(v)
        return x if math.isfinite(x) else None
    except (ValueError, TypeError):
        return None


def empreinte(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


# ---------- normalisation des formats réels des lots (5 décembre 2026, intégrateur) ----------
# Les lots D et E n'ont pas exactement le format commun de PLAN.md ; on les ramène à ce format sans en changer le sens.
CODE_D = 'REF-VEI-D-2026-12-05-%02d'
NOTE_STA_B1 = ('Réalisation probable de l’événement, à confirmer quand 14 jours de mode dégradé seront attestés ; statut de l’événement '
               'et estimation inchangés (décision de l’intégrateur du 5 décembre 2026).')
# Métadonnées lues dans l'en-tête de chaque pièce de lot-D/pieces/ (URL, date, nature) : complètent les liens « mesure directe »
# du lot D qui n'ont pas de document de veille (document null, reference_a_creer).
META_D = {
    'chu-guadeloupe-information-crise-2026-12-04.txt': dict(valeur='13', date_ou_periode='du 21 novembre au 4 décembre 2026 (en cours)', source='Cyberattaque au CHU de la Guadeloupe – Information au public (page d’information de crise)', organisme='CHU de la Guadeloupe', date_publication='2026-12-04', thematique='stabilite'),
    'ars-guadeloupe-cyberattaque-chu-2026-12-04.txt': dict(valeur='12', date_ou_periode='au 4 décembre 2026', source='Cyberattaque au CHU de Guadeloupe : organisation de la prise en charge des patients (point de situation)', organisme='ARS Guadeloupe, Saint-Martin et Saint-Barthélemy', date_publication='2026-12-04', thematique='stabilite'),
    'rte-bilan-s1-2026-synthese.txt': dict(valeur='51.0', date_ou_periode='1er semestre 2026', source='Bilan du premier semestre 2026 et perspectives sur la sécurité d’approvisionnement en électricité (synthèse)', organisme='RTE', date_publication='2026-07-16', thematique='ressources'),
    'eurostat-sts-sepp-q-FR-J62-2026-12-05.txt': dict(valeur='108.5', date_ou_periode='3e trimestre 2026 (T1 107,9 ; T2 108,4)', source='Service producer prices – quarterly data (sts_sepp_q), France, NACE J62, PRC_PRR, I21, données brutes', organisme='Eurostat', date_publication='2026-12-04', thematique='valeur'),
    'insee-cnt-resultats-detailles-t2-2026.txt': dict(valeur='31.5', date_ou_periode='2e trimestre 2026', source='Comptes nationaux trimestriels, résultats détaillés du 2e trimestre 2026 (Informations rapides n° 212)', organisme='Insee', date_publication='2026-08-28', thematique='emploi'),
    'charlotin-hallucinations-2026-12-05.txt': dict(valeur='14', date_ou_periode='au 2 décembre 2026 (cumul)', source='AI Hallucination Cases (base de données)', organisme='Damien Charlotin', date_publication='2026-12-02', thematique='juridique'),
    'sensduclient-observatoire-services-clients-2026.txt': dict(valeur='34', date_ou_periode='2026 (31 % en 2025)', source='Élu Service Client de l’Année 2027 (reprise de l’Observatoire des services clients 2026 Ipsos bva / ESCDA ; source secondaire)', organisme='Ipsos bva / ESCDA, via Sens du client', date_publication='2026-11', thematique='services'),
    'philstar-ibpap-projections-2026-07-15.txt': dict(valeur='1.96', unite='millions d’emplois (équivalents temps plein)', date_ou_periode='2026 (projection ; 1,9 million en 2025)', source='IT-BPM industry lowers outlook (The Philippine Star)', organisme='IBPAP, rapporté par The Philippine Star', date_publication='2026-07-15', thematique='pouvoir'),
}


def normaliser(lot, R):
    """Ramène un lot au format commun. Retourne la liste des adaptations faites (pour le rapport)."""
    faits = []
    # Lot D : liens « mesure directe » sans document de veille -> références REF-VEI-D-2026-12-05-nn rattachées à l'événement.
    if any(isinstance(x, dict) and not x.get('document') and x.get('reference_a_creer') for x in R.get('liens') or []):
        garde, n = [], 0
        R.setdefault('references_nouvelles', [])
        for x in R['liens']:
            if x.get('document') or not x.get('reference_a_creer'):
                garde.append(x); continue
            n += 1
            fl = s(x.get('fichier_local'))
            nom = os.path.basename(fl)
            m = META_D.get(nom)
            if m is None:
                garde.append(x); continue  # restera en erreur (document inconnu) : pas de métadonnées sûres
            lim = s(x.get('explication')).strip()
            if x.get('evenement') == 'EVT-STA-B1':
                lim = (lim + ' ' if lim else '') + NOTE_STA_B1
            R['references_nouvelles'].append({
                'code': CODE_D % n, 'indicateur': s(x.get('grandeur')), 'valeur': m['valeur'], 'unite': m.get('unite') or s(x.get('unite')),
                'date_ou_periode': m['date_ou_periode'], 'territoire': s(x.get('territoire')),
                'population_et_champ': s(x.get('territoire')), 'definition_et_denominateur': 'Valeur publiée : %s. Lien « mesure directe » (lot D) : %s.' % (s(x.get('valeur')), s(x.get('comparabilite'))),
                'source': m['source'], 'organisme': m['organisme'], 'date_publication': m['date_publication'], 'url': s(x.get('source_url')),
                'fichier': 'bascule-ia/' + fl if not fl.startswith('bascule-ia/') else fl, 'repere_dans_le_fichier': '« %s »' % s(x.get('passage')),
                'nature': s(x.get('nature')), 'limite': lim,
                'controle_session_principale': 'passage retrouvé par integrer_branches.py le %s (lot D)' % DATE_TEXTE,
                'pratique': '', 'dimension': '', 'pratiques_concernees': '', 'thematique': m['thematique'],
                'evenements': [x.get('evenement')], '_passage': s(x.get('passage')), '_fichier': fl, '_lien': s(x.get('lien'))})
        R['liens'] = garde
        faits.append('%d liens sans document convertis en références %s' % (n, CODE_D.replace('%02d', 'nn')))
    # Lot D : historique_rechiffrage donné comme objet {lignes_a_ajouter, lignes_a_modifier}.
    h = R.get('historique_rechiffrage')
    if isinstance(h, dict):
        mod = {(m['evenement'], s(m.get('rang'))): m for m in h.get('lignes_a_modifier') or []}
        lignes = []
        for x in h.get('lignes_a_ajouter') or []:
            x = dict(x)
            anc = [m for (ev, rg), m in mod.items() if ev == x['evenement']]
            if anc:
                x['_avant'], x['_apres'] = anc[0]['avant'], anc[0]['apres']
            lignes.append(x)
        R['historique_rechiffrage'] = lignes
        faits.append('historique_rechiffrage : %d lignes à ajouter, %d anciennes lignes à marquer remplacées' % (len(lignes), len(mod)))
    # Lot E : ampleurs sans « documents » : les sources sont les références de la formule.
    for x in R.get('ampleurs') or []:
        if not x.get('documents'):
            x['documents'] = list(dict.fromkeys(re.findall(r"ref\('([^']+)'\)", s(x.get('formule')))))
            faits.append('ampleur %s : sources prises dans la formule' % x.get('grandeur'))
    # Lot E, DOC-VEI-0240 : le 92 % porte sur les étudiants de Dartmouth (84 % pour les étudiants américains, College Pulse) ;
    # décision de l'intégrateur : corriger aussi le libellé de la grandeur, pas seulement le territoire.
    for x in R.get('documents_maj') or []:
        c = x.get('correction_donnee_existante')
        if isinstance(c, dict) and x.get('document') == 'DOC-VEI-0240' and 'nouvelle_grandeur' not in c:
            c['nouvelle_grandeur'] = c['grandeur'].replace('Part des étudiants ', 'Part des étudiants de Dartmouth (premier cycle) ', 1)
            faits.append('DOC-VEI-0240 : libellé de la grandeur précisé (Dartmouth)')
    return faits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cap', default=os.path.abspath(ICI + '../../../..'))
    ap.add_argument('--essai', action='store_true', help='ajoute essai/resultats/lot-essai.json (jeu fictif, copie jetable seulement)')
    ap.add_argument('--ecrire', action='store_true')
    ap.add_argument('--ecarter', action='store_true', help='avec --ecrire : écrit malgré des éléments écartés pour erreur')
    ap.add_argument('--rapport', help='écrit aussi le rapport dans ce fichier JSON')
    a = ap.parse_args()
    CAP = os.path.abspath(a.cap) + '/'
    BIA = CAP + 'bascule-ia/'
    DIST = BIA + 'dist/'
    EXP = DIST + 'exports-v13/'
    FIGES = [EXP + 'evenements.csv', EXP + 'observatoire.json']
    figes = {f: empreinte(f) for f in FIGES}

    # ---------- lecture des lots ----------
    fichiers = sorted(glob.glob(ICI + 'lot-*/resultats/lot-*.json'))
    if a.essai:
        fichiers.append(ICI + 'essai/resultats/lot-essai.json')
    lots = []; adaptations = {}
    for f in fichiers:
        R = json.load(open(f, encoding='utf-8'))
        adaptations[R.get('lot') or os.path.basename(f)] = normaliser(R.get('lot') or os.path.basename(f), R)
        lots.append((R.get('lot') or os.path.basename(f), os.path.dirname(os.path.dirname(f)) + '/', R, os.path.relpath(f, ICI)))
    ordre = lambda x: (0 if x[0] == 'D' else 2 if x[0].lower() == 'essai' else 1, x[0])
    lots.sort(key=ordre)

    # ---------- tables existantes ----------
    T = {t: lire(EXP + t + '.csv') for t in ('documents', 'sources_references', 'evenement_sources', 'consequences', 'impacts_chiffres', 'estimations_historique')}
    O = json.load(open(EXP + 'observatoire.json', encoding='utf-8'))['evenements']
    docs = {r['document']: r for r in T['documents'][2]}
    at, ai, afin, A = lire_js(DIST + 'atlas-v13-data.js')
    ct, ci, cfin, C = lire_js(DIST + 'corrections-finales-data.js')
    refs_exist = [r for r in T['sources_references'][2] if not r.get('lot', '').startswith(LOT_REF)]
    # codes posés par ce script lors d'une exécution précédente (toutes formes, pas seulement REF-VEI-) : retirés puis reposés
    nos_codes = {r['code'] for r in T['sources_references'][2] if r.get('lot', '').startswith(LOT_REF)}
    a_nous = lambda code: code in nos_codes or code.startswith('REF-VEI-')
    atlas_exist = [r for r in A['references'] if not str(r.get('lot', '')).startswith(LOT_REF)]
    codes_connus = ({r['code'] for r in refs_exist} | {r['code'] for r in atlas_exist} | {p.get('code') for p in A.get('published', [])}
                    | {r['code'] for r in T['evenement_sources'][2] if not a_nous(r['code'])} | set(docs))

    rapport = {'date': DATE, 'adaptations': adaptations, 'lots': {}, 'retenus': collections.Counter(), 'erreurs': [], 'ecartes': [], 'formules': [], 'non_relies': [], 'bilans': {}}

    def erreur(lot, typ, cle, raison):
        rapport['erreurs'].append({'lot': lot, 'type': typ, 'cle': cle, 'raison': raison})

    def ecarte(lot, typ, cle, raison):
        rapport['ecartes'].append({'lot': lot, 'type': typ, 'cle': cle, 'raison': raison})

    cache = {}

    def texte_piece(lotdir, f):
        f = s(f).split(' (')[0].strip()
        if not f:
            return ''
        bases = [lotdir] if f.startswith('pieces/') else []
        cands = [f] if f.startswith('/') else [b + f for b in bases + [CAP, BIA, DIST, EXP, ICI]]
        for c in cands:
            for q in (c, re.sub(r'\.(pdf|html?|xml|docx?)$', '.txt', c)):
                if q in cache:
                    return cache[q]
                if os.path.isfile(q) and q.endswith(('.txt', '.md', '.csv', '.json', '.html', '.htm', '.xml', '.vtt', '.srt', '.xhtml')):
                    cache[q] = norm(open(q, encoding='utf-8', errors='replace').read())
                    return cache[q]
        return ''

    def passage_ok(lotdir, p, f):
        if not p or len(p.strip()) < 6:
            return 'passage absent ou trop court'
        t = texte_piece(lotdir, f)
        if not t:
            return 'pièce introuvable ou illisible : %s' % f
        return None if norm(p) in t else 'passage non retrouvé dans %s' % f

    # ---------- références nouvelles (d'abord : les formules et les sources s'y appuient) ----------
    champs_ref = T['sources_references'][1]
    nouvelles = collections.OrderedDict(); ref_evts = collections.defaultdict(list); vus = collections.defaultdict(list)
    for lot, lotdir, R, _ in lots:
        for x in R.get('references_nouvelles') or []:
            vus[x.get('code')].append((lot, x))
    for code, occ in vus.items():
        lot, x = occ[0]
        m = re.fullmatch(r'REF-VEI-(\d{4})-(\d{2})', code or '')
        if len(occ) > 1:
            erreur(lot, 'reference', code, 'code en double dans les lots ' + ', '.join(o[0] for o in occ)); continue
        # Formes admises : REF-VEI-<n° de document existant>-<nn> ; REF-VEI-D-2026-12-05-<nn> (pièce du lot D sans document) ;
        # tout autre code REF-<FAMILLE>-… nouveau (références du lot E : aidants, projections, calculs).
        if m and ('DOC-VEI-' + m.group(1)) not in docs:
            erreur(lot, 'reference', code, 'REF-VEI-<n°> sans document DOC-VEI-<n°> existant'); continue
        if not m and not re.fullmatch(r'REF-VEI-D-2026-12-05-\d{2}', code or '') and (not re.fullmatch(r'REF-[A-Z0-9]+(-[A-Z0-9]+)+', code or '') or (code or '').startswith('REF-VEI-')):
            erreur(lot, 'reference', code, 'code hors forme admise'); continue
        if code in codes_connus:
            erreur(lot, 'reference', code, 'code déjà présent dans sources_references.csv, atlas-v13-data.js ou evenement_sources.csv'); continue
        if x.get('_passage'):
            pb = passage_ok(None, x['_passage'], x['_fichier'])
            rapport['retenus']['passages_controles'] += 1
            if pb:
                erreur(lot, 'reference', code, pb); continue
        manque = [c for c in champs_ref if c not in x and c != 'lot']
        if manque:
            erreur(lot, 'reference', code, 'champs absents : ' + ', '.join(manque)); continue
        evs = x.get('evenements') or []
        inconnus = [e for e in evs if e not in O]
        if inconnus:
            erreur(lot, 'reference', code, 'événement inconnu : %s' % inconnus); continue
        if not evs:
            rapport['retenus']['references_sans_evenement'] += 1  # aidants, projections : rattachement décidé à part
        row = {c: s(x.get(c)) for c in champs_ref}
        row['lot'] = '%s/lot-%s' % (LOT_REF, lot)
        nouvelles[code] = row; ref_evts[code] = list(dict.fromkeys(evs))
        rapport['retenus']['references'] += 1
    connus = codes_connus | set(nouvelles)
    refs_calc = refs_exist + list(nouvelles.values())

    # ---------- limites ajoutées aux références ----------
    limites = {}
    for lot, lotdir, R, _ in lots:
        for x in R.get('references_limites') or []:
            code, aj, rp = x.get('code'), s(x.get('ajout_limite')).strip(), s(x.get('remplacee_par')).strip()
            if code not in connus or not aj or (rp and rp not in connus):
                erreur(lot, 'reference_limite', code, 'code inconnu, limite vide ou remplaçante inconnue'); continue
            if code in limites:  # deux lots complètent la même référence : on garde les deux ajouts, sans conflit de remplaçante
                l = limites[code]
                if rp and l['remplacee_par'] and rp != l['remplacee_par']:
                    erreur(lot, 'reference_limite', code, 'remplaçante différente de celle du lot ' + l['lot']); continue
                if norm(aj) != norm(l['ajout_limite']):
                    l['ajout_limite'] += ' | ' + aj; l['remplacee_par'] = l['remplacee_par'] or rp; l['lot'] += '+' + lot
                    l['texte'] = 'Limite ajoutée le %s : %s' % (DATE_TEXTE, l['ajout_limite'].replace(' | ', ' ').rstrip('.') + '.') + (' Remplacée par %s.' % l['remplacee_par'] if l['remplacee_par'] else '')
                    rapport['retenus']['references_limites_completees'] += 1
                else:
                    ecarte(lot, 'reference_limite', code, 'déjà donnée par le lot ' + l['lot'])
                continue
            txt = 'Limite ajoutée le %s : %s' % (DATE_TEXTE, aj.rstrip('.') + '.') + (' Remplacée par %s.' % rp if rp else '')
            limites[code] = {'ajout_limite': aj, 'remplacee_par': rp, 'texte': txt, 'lot': lot}
            rapport['retenus']['references_limites'] += 1

    def sources_ok(lot, typ, cle, liste):
        liste = [d for d in liste or [] if d]
        if not liste:
            erreur(lot, typ, cle, 'aucune source citée'); return False
        inconnues = [d for d in liste if d not in connus]
        if inconnues:
            erreur(lot, typ, cle, 'sources inconnues : ' + ', '.join(inconnues)); return False
        return True

    # ---------- liens document–événement ----------
    liens = collections.OrderedDict()
    for lot, lotdir, R, _ in lots:
        for x in R.get('liens') or []:
            k = (x.get('document'), x.get('evenement'))
            if k[0] not in docs or k[1] not in O:
                erreur(lot, 'lien', '|'.join(map(s, k)), 'document ou événement inconnu'); continue
            if x.get('lien') not in LIENS or s(x.get('comparabilite')) not in COMPARABILITE:
                erreur(lot, 'lien', '|'.join(k), 'type de lien ou comparabilité hors liste'); continue
            pb = passage_ok(lotdir, x.get('passage'), x.get('fichier_local'))
            rapport['retenus']['passages_controles'] += 1
            if pb:
                erreur(lot, 'lien', '|'.join(k), pb); continue
            if k in liens:
                ecarte(lot, 'lien', '|'.join(k), 'couple déjà relié par le lot ' + liens[k]['lot'] + ('' if liens[k]['lien'] == x['lien'] else ' (lien différent : %s)' % x['lien'])); continue
            d = docs[k[0]]
            liens[k] = {'document': k[0], 'evenement': k[1], 'lien': x['lien'], 'grandeur': s(x.get('grandeur')), 'valeur': s(x.get('valeur')), 'unite': s(x.get('unite')),
                        'nature': s(x.get('nature')), 'territoire': s(x.get('territoire')), 'comparabilite': s(x.get('comparabilite')), 'passage': x['passage'],
                        'explication': s(x.get('explication')), 'titre': d['titre'], 'url': d['url'], 'date': DATE, 'lot': lot}
            rapport['retenus']['liens'] += 1

    # ---------- contradictions rattachées aux événements (lot I) ----------
    # « contradiction » : identifiant CTR-… (id_contradiction) ou numéro de ligne de données de contradictions.csv (1 = première
    # ligne après l'en-tête) ; si « hypothese » est donnée, elle doit être celle de la ligne (contrôle contre un décalage).
    ctr_rows = lire(EXP + 'contradictions.csv')[2]
    ctr_ids = [id_contradiction(r) for r in ctr_rows]
    if len(set(ctr_ids)) != len(ctr_ids):
        sys.exit('contradictions.csv : identifiant CTR- en double (même famille et même hypothèse sur deux lignes)')
    ctr_par_id = dict(zip(ctr_ids, ctr_rows))
    ctr_ev = collections.OrderedDict()
    for lot, lotdir, R, _ in lots:
        for x in R.get('contradictions_evenements') or []:
            ref, ev = x.get('contradiction'), x.get('evenement')
            cle = '%s|%s' % (s(ref), s(ev))
            if isinstance(ref, int) or (isinstance(ref, str) and ref.isdigit()):
                n = int(ref)
                cid = ctr_ids[n - 1] if 1 <= n <= len(ctr_ids) else None
            else:
                cid = ref if ref in ctr_par_id else None
            if cid is None or ev not in O:
                erreur(lot, 'contradiction', cle, 'contradiction ou événement inconnu'); continue
            r = ctr_par_id[cid]
            if x.get('hypothese') and norm(s(x['hypothese'])) != norm(r['hypothese']):
                erreur(lot, 'contradiction', cle, 'hypothèse différente de celle de la ligne visée de contradictions.csv'); continue
            if s(x.get('comparabilite')) not in COMPARABILITE - {''} or not s(x.get('explication')).strip():
                erreur(lot, 'contradiction', cle, 'comparabilité hors liste ou explication vide'); continue
            if (cid, ev) in ctr_ev:
                ecarte(lot, 'contradiction', cle, 'couple déjà rattaché par le lot ' + ctr_ev[(cid, ev)]['lot']); continue
            ctr_ev[(cid, ev)] = {'contradiction': cid, 'famille_de_veille': r['famille_de_veille'], 'hypothese': r['hypothese'], 'evenement': ev,
                                 'comparabilite': x['comparabilite'], 'explication': s(x['explication']).strip(), 'pour': r['pour'], 'contre': r['contre'],
                                 'sources': r['sources'], 'date': DATE, 'lot': lot}
            rapport['retenus']['contradictions_evenements'] += 1

    # ---------- conséquences ----------
    csq_exist = [r for r in T['consequences'][2] if MARQUE_CSQ not in r['nature']]
    num = collections.Counter()
    for r in csq_exist:
        m = re.fullmatch(r'(.+)-([PN])(\d+)', r['id'])
        if m:
            num[(m.group(1), m.group(2))] = max(num[(m.group(1), m.group(2))], int(m.group(3)))
    for e in O.values():
        for c in e.get('consequences') or []:
            m = re.fullmatch(r'(.+)-([PN])(\d+)', c['id'])
            if m:
                num[(m.group(1), m.group(2))] = max(num[(m.group(1), m.group(2))], int(m.group(3)))
    deja = {(r['evenement'], r['sens'], norm(r['consequence'])) for r in csq_exist}
    csq = []; vus_csq = {}
    for lot, lotdir, R, _ in lots:
        for x in R.get('consequences_nouvelles') or []:
            ev, sens, txt = x.get('evenement'), SENS.get(x.get('sens')), s(x.get('consequence')).strip()
            cle = '%s|%s|%s' % (ev, x.get('sens'), txt[:40])
            if ev not in O or not sens or not txt:
                erreur(lot, 'consequence', cle, 'événement inconnu, sens hors liste ou texte vide'); continue
            non_mesure = s(x.get('nature')).strip() == 'non mesuré' and txt.startswith('Non mesuré')
            if non_mesure and not x.get('documents'):
                x['documents'] = []  # PLAN.md : on documente les deux sens, « non mesuré » si non mesuré (aucune source à citer)
            elif not sources_ok(lot, 'consequence', cle, x.get('documents')):
                continue
            k = (ev, sens, norm(txt))
            if k in deja:
                ecarte(lot, 'consequence', cle, 'déjà présente dans consequences.csv'); continue
            if k in vus_csq:
                ecarte(lot, 'consequence', cle, 'déjà proposée par le lot ' + vus_csq[k]); continue
            vus_csq[k] = lot
            pn = 'P' if sens == 'positive' else 'N'
            num[(ev, pn)] += 1
            csq.append({'id': '%s-%s%d' % (ev, pn, num[(ev, pn)]), 'evenement': ev, 'sens': sens, 'texte': txt, 'population_concernee': s(x.get('population_concernee')),
                        'niveau_de_la_population': s(x.get('niveau_de_la_population')), 'nature': s(x.get('nature')), 'documents': x['documents'], 'date': DATE, 'lot': lot})
            rapport['retenus']['consequences'] += 1

    # ---------- ampleurs ----------
    amp_exist = [r for r in T['impacts_chiffres'][2] if MARQUE_AMP.strip() not in r['note']]  # note vide : marque sans espace devant
    deja = {(r['evenement'], norm(r['grandeur'])) for r in amp_exist}
    amp = collections.OrderedDict(); formules_remplacees = []
    for lot, lotdir, R, _ in lots:
        for x in R.get('ampleurs') or []:
            ev, g = x.get('evenement'), s(x.get('grandeur')).strip()
            cle = '%s|%s' % (ev, g)
            v = nombre(x.get('valeur'))
            if ev in O and g and not s(x.get('valeur')).strip() and s(x.get('note')).startswith('Non mesuré'):
                ecarte(lot, 'ampleur', cle, 'non mesuré : aucune valeur à poser dans impacts_chiffres.csv (table de grandeurs chiffrées) ; absence déjà visible'); continue
            if ev not in O or not g or v is None:
                erreur(lot, 'ampleur', cle, 'événement inconnu, grandeur vide ou valeur non numérique'); continue
            if not sources_ok(lot, 'ampleur', cle, x.get('documents')):
                continue
            f = s(x.get('formule')).strip()
            res = {'evenement': ev, 'grandeur': g, 'formule': f, 'affiche': v, 'lot': lot}
            try:
                if not f:
                    raise ValueError('formule absente')
                calc = K.calculate(ast.parse(f, mode='eval').body, refs_calc)
                assert math.isfinite(calc)
                ecart = abs(calc - v) / max(abs(calc), 1e-12)
                res.update(recalcule=calc, ecart_relatif=round(ecart, 6), statut='concordant_006' if ecart <= TOL else 'ecart')
            except (ValueError, KeyError, SyntaxError, ZeroDivisionError, AssertionError, OverflowError, TypeError) as exc:
                res.update(statut='non_recalcule', raison=str(exc))
            rapport['formules'].append(res)
            if res['statut'] != 'concordant_006':
                erreur(lot, 'ampleur', cle, 'formule : ' + res['statut'] + ' ' + res.get('raison', 'écart %.4f' % res.get('ecart_relatif', 0))); continue
            k = (ev, norm(g))
            if k in deja:
                ex = [r for r in amp_exist if (r['evenement'], norm(r['grandeur'])) == k][0]
                vx = nombre(ex['valeur'])
                if ex['formule'] == f:  # seconde exécution : trace reprise de la couche d'affichage
                    prev = ((C.get(CLE) or {}).get('formules_remplacees') or {}).get(ev + '|' + g)
                    if prev:
                        formules_remplacees.append({'evenement': ev, 'grandeur': g, **prev})
                    rapport['retenus']['formules_remplacees'] += 1; continue
                if vx is not None and abs(vx - v) <= TOL * max(abs(vx), 1e-12):
                    # même grandeur, même valeur, formule nouvelle recalculable : on remplace la formule, l'ancienne reste dans la note
                    formules_remplacees.append({'evenement': ev, 'grandeur': g, 'ancienne_formule': ex['formule'], 'formule': f, 'ancienne_note': ex['note'],
                                                'note': s(x.get('note')), 'documents': x['documents'], 'lot': lot})
                    rapport['retenus']['formules_remplacees'] += 1; continue
                ecarte(lot, 'ampleur', cle, 'grandeur déjà présente dans impacts_chiffres.csv avec une autre valeur'); continue
            if k in amp:
                ecarte(lot, 'ampleur', cle, 'déjà proposée par le lot ' + amp[k]['lot']); continue
            amp[k] = {'evenement': ev, 'grandeur': g, 'valeur': v, 'unite': s(x.get('unite')), 'nature': s(x.get('nature')), 'formule': f, 'note': s(x.get('note')),
                      'documents': x['documents'], 'date': DATE, 'lot': lot}
            rapport['retenus']['ampleurs'] += 1

    # ---------- estimations (lot D prioritaire) ----------
    def affichee(ev):
        r = (C.get('rechiffrage') or {}).get(ev)
        if r and r.get('fourchette'):
            return r['centrale'], r['fourchette']
        est = O[ev].get('estimation_actuelle') or {}
        return est.get('centrale_pct'), est.get('fourchette_de_jugement_pct')

    rech = collections.OrderedDict(); lignes_reex = []
    for lot, lotdir, R, _ in lots:
        for x in R.get('estimations') or []:
            ev = x.get('evenement')
            if ev not in O:
                erreur(lot, 'estimation', ev, 'événement inconnu'); continue
            if ev in rech:
                ecarte(lot, 'estimation', ev, 'estimation du lot %s prioritaire' % rech[ev]['lot']); continue
            c, fo, anc = nombre(x.get('centrale')), x.get('fourchette'), nombre(x.get('ancienne_centrale'))
            ac, af = affichee(ev)
            if not s(x.get('signal')).strip() or not s(x.get('motif')).strip():
                erreur(lot, 'estimation', ev, 'signal ou motif absent : aucune estimation sans signal atteint'); continue
            if not sources_ok(lot, 'estimation', ev, x.get('sources')):
                continue
            if c is None or not 0 <= c <= 100 or (fo is not None and not (isinstance(fo, list) and len(fo) == 2 and all(nombre(v) is not None for v in fo) and nombre(fo[0]) <= c <= nombre(fo[1]) and 0 <= nombre(fo[0]) and nombre(fo[1]) <= 100)):
                erreur(lot, 'estimation', ev, 'centrale ou fourchette invalide'); continue
            if fo is None and c != ac:
                erreur(lot, 'estimation', ev, 'sans fourchette, la centrale doit rester celle affichée (%s)' % ac); continue
            if anc is None or ac is None or abs(anc - ac) > 1e-9:
                erreur(lot, 'estimation', ev, 'ancienne_centrale %s différente du chiffre affiché %s' % (x.get('ancienne_centrale'), ac)); continue
            ent = lambda v: int(v) if float(v).is_integer() else v
            rech[ev] = {'centrale': ent(c), 'fourchette': [ent(nombre(v)) for v in fo] if fo is not None else None, 'ancienne_centrale': ent(ac),
                        'ancienne_fourchette': af, 'raison': s(x['motif']).strip(), 'signal': s(x['signal']).strip(), 'sources': x['sources'], 'date': DATE, 'lot': lot}
            rapport['retenus']['estimations'] += 1
    for ev, r in rech.items():
        if r['fourchette']:
            lignes_reex.append([ev, DATE, r['ancienne_centrale'], r['centrale'], r['fourchette'][0], r['fourchette'][1], ' à '.join(map(str, r['ancienne_fourchette'] or [])),
                                r['raison'], 'Branches complètes du %s, lot %s ; signal : %s ; sources : %s. Proposition de Claude, non indépendante ; jugement, pas une mesure.'
                                % (DATE_TEXTE, r['lot'], r['signal'], ', '.join(r['sources']))])

    # ---------- historique (lignes « historique_rechiffrage » du lot D) ----------
    champs_h = T['estimations_historique'][1]
    hist_exist = [r for r in T['estimations_historique'][2] if MARQUE_HIST not in r.get('correction', '')]
    hist = []; remplace = {}
    for lot, lotdir, R, _ in lots:
        for x in R.get('historique_rechiffrage') or []:
            ev = x.get('evenement')
            if lot != 'D' and lot.lower() != 'essai':
                ecarte(lot, 'historique', ev, 'réservé au lot D'); continue
            if ev not in O or nombre(x.get('centrale_pct')) is None or not s(x.get('date')) or not s(x.get('statut_de_la_ligne')):
                erreur(lot, 'historique', ev, 'événement inconnu, centrale, date ou statut absent'); continue
            row = {c: s(x.get(c)) for c in champs_h}
            row['correction'] = (row['correction'] + ' ' if row['correction'] else '') + MARQUE_HIST
            cle = (ev, row['date'], row['version'], row['centrale_pct'])
            if any((h['evenement'], h['date'], h['version'], h['centrale_pct']) == cle for h in hist_exist + hist):
                ecarte(lot, 'historique', ev, 'ligne déjà présente'); continue
            if x.get('_apres'):
                av, ap = {c: s(v) for c, v in x['_avant'].items()}, {c: s(v) for c, v in x['_apres'].items()}
                cibles = [r for r in hist_exist if r['evenement'] == ev and r['rang'] == av.get('rang')]
                if len(cibles) != 1 or (cibles[0] != av and cibles[0] != ap):
                    erreur(lot, 'historique', ev, 'ancienne ligne de rang %s introuvable ou différente de « avant »' % av.get('rang')); continue
                if any(r['evenement'] == ev and r['rang'] == row['rang'] for r in hist_exist):
                    erreur(lot, 'historique', ev, 'rang %s déjà pris' % row['rang']); continue
                remplace[(ev, av['rang'])] = ap
            hist.append(row); rapport['retenus']['historique'] += 1

    # ---------- documents_maj ----------
    # Format réel du lot E : champs de documents.csv remplacés ; « <champ>_ajout » ajouté à la fin du champ ; conclusions_ajoutees
    # ajoutées à conclusions_principales ; donnees_quantitatives_nouvelles ajoutées à donnees_quantitatives.csv ;
    # correction_donnee_existante appliquée à donnees_quantitatives.csv (ancienne valeur gardée dans la couche d'affichage) ;
    # les autres clés (fichier_local, url_texte_complet, source_de_la_mise_a_jour) gardées comme compléments d'affichage.
    # Chaque passage cité est contrôlé dans sa pièce. Base des ajouts : valeur d'avant le 5/12 (idempotent).
    champs_doc = T['documents'][1]
    anciens_aj = (C.get(CLE) or {}).get('documents_maj') or {}
    avant_de = lambda d, k: anciens_aj.get(d, {}).get(k, {}).get('avant', docs[d][k])
    dq_src, dq_champs, dq_rows = lire(EXP + 'donnees_quantitatives.csv')
    maj = collections.defaultdict(dict); maj_lot = {}; complements = {}; dq_nouvelles = []; dq_corrections = []
    for lot, lotdir, R, _ in lots:
        for x in R.get('documents_maj') or []:
            d = x.get('document')
            if d not in docs:
                erreur(lot, 'document_maj', d, 'document inconnu'); continue
            ch = {}; comp = {}
            for k, v in x.items():
                if k == 'document':
                    continue
                if k in champs_doc and isinstance(v, str):
                    if v.endswith('[inchangé]'):
                        continue
                    ch[k] = v
                elif k.endswith('_ajout') and k[:-6] in champs_doc:
                    base = avant_de(d, k[:-6])
                    ch[k[:-6]] = (base.rstrip() + ' ' if base else '') + s(v).strip()
                elif k == 'conclusions_ajoutees':
                    ajouts = []
                    for c in v or []:
                        pb = passage_ok(lotdir, c.get('passage'), c.get('fichier_local'))
                        rapport['retenus']['passages_controles'] += 1
                        if pb:
                            erreur(lot, 'document_maj', d, 'conclusion : ' + pb); continue
                        ajouts.append('[%s] %s' % (s(c.get('nature')), s(c.get('texte')).strip()))
                    if ajouts:
                        base = avant_de(d, 'conclusions_principales')
                        ch['conclusions_principales'] = ' | '.join(([base] if base else []) + ajouts)
                elif k == 'donnees_quantitatives_nouvelles':
                    for q in v or []:
                        pb = passage_ok(lotdir, q.get('passage'), q.get('fichier_local'))
                        rapport['retenus']['passages_controles'] += 1
                        if pb:
                            erreur(lot, 'donnee_quantitative', d + '|' + s(q.get('grandeur')), pb); continue
                        dq_nouvelles.append({'document': d, **{c: s(q.get(c)) for c in dq_champs if c not in ('document', 'passage_verifie')}, 'passage_verifie': 'oui', '_lot': lot})
                elif k == 'correction_donnee_existante':
                    pb = passage_ok(lotdir, v.get('passage'), v.get('fichier_local'))
                    rapport['retenus']['passages_controles'] += 1
                    if pb or v.get('table') != 'donnees_quantitatives.csv' or v.get('champ') not in dq_champs:
                        erreur(lot, 'donnee_corrigee', d, pb or 'table ou champ inattendu'); continue
                    dq_corrections.append({'document': d, **v, '_lot': lot})
                else:
                    comp[k] = v
            if not ch and not comp:
                erreur(lot, 'document_maj', d, 'aucun champ utilisable'); continue
            conflit = [k for k, v in ch.items() if k in maj[d] and maj[d][k] != v]
            if conflit:
                erreur(lot, 'document_maj', d, 'valeur différente du lot %s pour %s' % (maj_lot[d], ', '.join(conflit))); continue
            maj[d].update(ch); maj_lot[d] = lot
            if comp:
                complements[d] = comp
            rapport['retenus']['documents_maj'] += 1
    # donnees_quantitatives.csv : corrections (ligne repérée par document et grandeur d'origine) puis lignes nouvelles
    dq_trace = {}
    for c in dq_corrections:
        cible = [r for r in dq_rows if r['document'] == c['document'] and r['grandeur'] in (c['grandeur'], c.get('nouvelle_grandeur', ''))]
        if len(cible) != 1:
            erreur(c['_lot'], 'donnee_corrigee', c['document'], 'ligne à corriger introuvable ou ambiguë'); continue
        r = cible[0]
        modifs = {c['champ']: (c['ancienne_valeur'], c['nouvelle_valeur'])}
        if c.get('nouvelle_grandeur'):
            modifs['grandeur'] = (c['grandeur'], c['nouvelle_grandeur'])
        if any(r[k] not in (a_, n_) for k, (a_, n_) in modifs.items()):
            erreur(c['_lot'], 'donnee_corrigee', c['document'], 'valeur actuelle différente de l’ancienne valeur annoncée'); continue
        for k, (a_, n_) in modifs.items():
            r[k] = n_
        dq_trace.setdefault(c['document'], []).append({'grandeur': r['grandeur'], 'valeur': r['valeur'], 'unite': r['unite'],
                                                     'modifie': {k: {'avant': a_, 'apres': n_} for k, (a_, n_) in modifs.items()},
                                                     'passage': c['passage'], 'fichier': c['fichier_local'], 'date': DATE, 'lot': c['_lot']})
        rapport['retenus']['donnees_corrigees'] += 1
    for q in dq_nouvelles:
        if any(all(r[c] == q[c] for c in dq_champs) for r in dq_rows):
            rapport['retenus']['donnees_quantitatives'] += 1; continue  # posée par une exécution précédente (idempotent)
        if any(r['document'] == q['document'] and norm(r['grandeur']) == norm(q['grandeur']) for r in dq_rows):
            ecarte(q['_lot'], 'donnee_quantitative', q['document'] + '|' + q['grandeur'], 'déjà présente dans donnees_quantitatives.csv'); continue
        dq_rows.append({c: q[c] for c in dq_champs}); rapport['retenus']['donnees_quantitatives'] += 1

    for lot, lotdir, R, f in lots:
        rapport['lots'][lot] = {'fichier': f, **{k: len(R.get(k) or []) for k in ('liens', 'references_nouvelles', 'consequences_nouvelles', 'ampleurs', 'estimations',
                                                                                   'references_limites', 'documents_maj', 'non_relies', 'historique_rechiffrage',
                                                                                   'contradictions_evenements')}}
        rapport['bilans'][lot] = R.get('bilan', '')
        rapport['non_relies'] += [{'lot': lot, **x} for x in R.get('non_relies') or []]
    if remplace:
        rapport['retenus']['historique_remplacees'] = len(remplace)
    rapport['retenus'] = dict(rapport['retenus'])
    rapport['formules_resume'] = dict(collections.Counter(r['statut'] for r in rapport['formules']))
    print(json.dumps({k: v for k, v in rapport.items() if k not in ('formules', 'non_relies', 'bilans')} | {'non_relies': len(rapport['non_relies'])}, ensure_ascii=False, indent=1))
    if a.rapport:
        json.dump(rapport, open(a.rapport, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if not a.ecrire:
        print('Essai à blanc : rien n’est écrit (ajouter --ecrire).'); return
    if rapport['erreurs'] and not a.ecarter:
        sys.exit('Écriture refusée : %d élément(s) en erreur (corriger les lots ou relancer avec --ecarter).' % len(rapport['erreurs']))
    if not lots:
        sys.exit('Aucun lot à intégrer.')

    sortie = {}  # chemin -> texte

    # documents_evenements.csv : lignes d'autres dates conservées, celles du jour reposées
    P = EXP + 'documents_evenements.csv'
    anciens = lire(P)[2] if os.path.exists(P) else []
    rows_de = [r for r in anciens if r['date'] != DATE] + [{c: l[c] for c in CHAMPS_DE} for l in liens.values()]
    sortie[P] = texte_csv(CHAMPS_DE, rows_de, '\r\n')
    # contradictions_evenements.csv : même règle (lignes d'autres dates conservées)
    P = EXP + 'contradictions_evenements.csv'
    anciens = lire(P)[2] if os.path.exists(P) else []
    rows_ce = [r for r in anciens if r['date'] != DATE] + [{c: l[c] for c in CHAMPS_CE} for l in ctr_ev.values()]
    sortie[P] = texte_csv(CHAMPS_CE, rows_ce, '\r\n')

    # sources_references.csv + atlas (objet identique) + evenement_sources.csv
    src, champs, rows = T['sources_references']
    def avec_limite(r):
        l = limites.get(r.get('code'))
        if l and l['texte'] not in s(r.get('limite')):
            r = dict(r); r['limite'] = (s(r.get('limite')).rstrip() + ' ' if r.get('limite') else '') + l['texte']
        return r
    sortie[EXP + 'sources_references.csv'] = texte_csv(champs, [avec_limite(r) for r in refs_exist] + list(nouvelles.values()), nl_de(src))
    A['references'] = [avec_limite(r) for r in atlas_exist] + [dict(r) for r in nouvelles.values()]
    sortie[DIST + 'atlas-v13-data.js'] = ecrire_js(DIST + 'atlas-v13-data.js', at, ai, afin, A)
    src, champs, rows = T['evenement_sources']
    es = [avec_limite(r) for r in rows if not a_nous(r['code'])]
    for code, r in nouvelles.items():
        for ev in ref_evts[code]:
            es.append({'evenement': ev, 'type': 'donnée de référence', 'code': code, 'libelle': r['indicateur'] + (' : %s %s' % (r['valeur'], r['unite']) if r['valeur'] else ''),
                       'organisme_ou_source': r['organisme'] or r['source'], 'nature': r['nature'], 'limite': r['limite'], 'url': r['url'], 'fichier': r['fichier']})
    sortie[EXP + 'evenement_sources.csv'] = texte_csv(champs, es, nl_de(src))
    n_es = len(es)

    # consequences.csv, impacts_chiffres.csv
    src, champs, rows = T['consequences']
    cs = csq_exist + [{'id': c['id'], 'evenement': c['evenement'], 'sens': c['sens'], 'consequence': c['texte'], 'population_concernee': c['population_concernee'],
                       'niveau_de_la_population': c['niveau_de_la_population'], 'nature': c['nature'] + MARQUE_CSQ + (', '.join(c['documents']) or 'le lot %s, aucune source' % c['lot'])} for c in csq]
    sortie[EXP + 'consequences.csv'] = texte_csv(champs, cs, nl_de(src))
    src, champs, rows = T['impacts_chiffres']
    im = amp_exist + [{'evenement': x['evenement'], 'grandeur': x['grandeur'], 'valeur': repr(float(x['valeur'])), 'unite': x['unite'], 'nature': x['nature'], 'formule': x['formule'],
                       'note': (x['note'] + ' ' if x['note'] else '') + MARQUE_AMP.strip() + ' ' + ', '.join(x['documents']) + ']'} for x in amp.values()]
    for fr in formules_remplacees:
        for r in im:
            if r['evenement'] == fr['evenement'] and norm(r['grandeur']) == norm(fr['grandeur']) and r['formule'] == fr['ancienne_formule']:
                r['formule'] = fr['formule']
                r['note'] = (fr['note'] or r['note']) + ' [formule révisée le %s d’après le lot %s (%s) ; ancienne formule : %s%s]' % (
                    DATE, fr['lot'], ', '.join(fr['documents']), fr['ancienne_formule'], ' ; ancienne note : ' + fr['ancienne_note'] if fr['ancienne_note'] else '')
    sortie[EXP + 'impacts_chiffres.csv'] = texte_csv(champs, im, nl_de(src))

    # estimations_historique.csv : ancienne ligne « en vigueur » marquée remplacée quand le lot D en pose une nouvelle
    src, champs, rows = T['estimations_historique']
    for r in hist_exist:  # lot D : ancienne ligne remplacée selon « apres » (convention des lignes COR-V12-01, COR-V13-02 à 04)
        ap = remplace.get((r['evenement'], r['rang']))
        if ap:
            r.update(ap)
    for h in hist:
        if h['statut_de_la_ligne'].startswith('en vigueur') and (h['evenement'], '1') not in remplace and not any(k[0] == h['evenement'] for k in remplace):
            for r in hist_exist:
                if r['evenement'] == h['evenement'] and r['statut_de_la_ligne'].startswith('en vigueur'):
                    r['statut_de_la_ligne'] = 'remplacée le %s : %s' % (h['date'], r['statut_de_la_ligne'])
        if not h['rang']:
            h['rang'] = str(1 + max([int(r['rang']) for r in hist_exist + hist if r['evenement'] == h['evenement'] and r['rang'].isdigit()] or [0]))
    sortie[EXP + 'estimations_historique.csv'] = texte_csv(champs, hist_exist + hist, nl_de(src))
    n_hist = len(hist_exist) + len(hist)

    # estimations_reexaminees.csv : écrit ligne à ligne par rechiffrage_45.py (quelques lignes ont des « ; » non protégés) ; on garde ses lignes telles quelles
    P = EXP + 'estimations_reexaminees.csv'
    lignes = open(P, encoding='utf-8', newline='').read().split('\n')
    garde = [l for l in lignes if l and (next(csv.reader([l], delimiter=';')) + ['', ''])[1] != DATE]
    o = io.StringIO(); csv.writer(o, delimiter=';', lineterminator='\n').writerows(lignes_reex)
    sortie[P] = '\n'.join(garde) + '\n' + o.getvalue()

    # documents.csv (documents_maj), ancienne valeur gardée
    src, champs, rows = T['documents']
    hist_maj = {}
    for r in rows:
        if r['document'] in maj:
            hist_maj[r['document']] = {}
            for k, v in maj[r['document']].items():
                avant = anciens_aj.get(r['document'], {}).get(k, {}).get('avant', r[k])
                hist_maj[r['document']][k] = {'avant': avant, 'apres': v}
                r[k] = v
    sortie[EXP + 'documents.csv'] = texte_csv(champs, rows, nl_de(src))
    sortie[EXP + 'donnees_quantitatives.csv'] = texte_csv(dq_champs, dq_rows, nl_de(dq_src))

    # RELATIONS, DICTIONNAIRE, _fichiers.json
    rel = list(csv.reader(open(EXP + 'RELATIONS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for l in (['documents_evenements.csv', 'document', 'plusieurs pour un', 'documents.csv', 'document', 'Un seul lien par couple document–événement.'],
              ['documents_evenements.csv', 'evenement', 'plusieurs pour un', 'evenements.csv', 'evenement', 'Lien sourcé par un passage vérifié ; ne modifie pas l’estimation.'],
              ['contradictions_evenements.csv', 'contradiction', 'plusieurs pour un', 'contradictions.csv', 'famille_de_veille + hypothese',
               'contradictions.csv n’a pas de clé : CTR- + 8 premiers caractères hexadécimaux du SHA-1 de « famille_de_veille|hypothese » ; un seul rattachement par couple contradiction–événement.'],
              ['contradictions_evenements.csv', 'evenement', 'plusieurs pour un', 'evenements.csv', 'evenement', 'Rattachement relu (lot I) ; ne modifie pas l’estimation.']):
        if not any(r[:2] == l[:2] for r in rel):
            rel.append(l)
    o = io.StringIO(); csv.writer(o, delimiter=';').writerows(rel); sortie[EXP + 'RELATIONS.csv'] = o.getvalue()
    comptes = {'documents_evenements.csv': len(rows_de), 'contradictions_evenements.csv': len(rows_ce), 'consequences.csv': len(cs), 'impacts_chiffres.csv': len(im), 'estimations_historique.csv': n_hist,
               'evenement_sources.csv': n_es, 'documents.csv': len(rows), 'donnees_quantitatives.csv': len(dq_rows)}
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for c in CHAMPS_DE:
        if not any(l[:3] == ['documents_evenements.csv', ROLE_DE, c] for l in dico):
            dico.append(['documents_evenements.csv', ROLE_DE, c, DEF_DE[c], ''])
    for c in CHAMPS_CE:
        if not any(l[:3] == ['contradictions_evenements.csv', ROLE_CE, c] for l in dico):
            dico.append(['contradictions_evenements.csv', ROLE_CE, c, DEF_CE[c], ''])
    for l in dico[1:]:
        if l and l[0] in comptes and len(l) > 4:
            l[4] = str(comptes[l[0]])
    o = io.StringIO(); csv.writer(o, delimiter=';').writerows(dico); sortie[EXP + 'DICTIONNAIRE-DES-CHAMPS.csv'] = o.getvalue()
    fich = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    fich['documents_evenements.csv'] = {'champs': CHAMPS_DE, 'lignes': len(rows_de), 'description': ROLE_DE}
    fich['contradictions_evenements.csv'] = {'champs': CHAMPS_CE, 'lignes': len(rows_ce), 'description': ROLE_CE}
    for t, n in comptes.items():
        if isinstance(fich.get(t), dict) and 'lignes' in fich[t]:
            fich[t]['lignes'] = n
    sortie[EXP + '_fichiers.json'] = json.dumps(fich, ensure_ascii=False, indent=1)

    # connaissances.json
    KP = DIST + 'data/connaissances.json'
    k = json.load(open(KP, encoding='utf-8'))
    k['documents_evenements'] = rows_de
    k['meta'].setdefault('tables', {})['documents_evenements.csv'] = 'exports-v13/documents_evenements.csv'
    k['contradictions_evenements'] = rows_ce
    k['meta']['tables']['contradictions_evenements.csv'] = 'exports-v13/contradictions_evenements.csv'
    for d in k['documents']:
        if d['document'] in maj:
            d.update(maj[d['document']])
    k['donnees_quantitatives'] = dq_rows
    k['meta']['complements'] = [c for c in k['meta'].get('complements', []) if c.get('famille') != 'BRANCHES-' + DATE] + [{
        'date': DATE, 'famille': 'BRANCHES-' + DATE, 'objet': 'Branches complètes : documents de la veille reliés aux événements (%d liens), %d documents mis à jour.' % (len(liens), len(maj)),
        'controle_des_passages': {'lien : passage retrouvé': len(liens)}}]
    sortie[KP] = json.dumps(k, ensure_ascii=False, indent=1, default=list)

    # corrections-finales-data.js : deux clés seulement
    par = lambda it: {ev: [{kk: vv for kk, vv in x.items() if kk != 'evenement'} for x in it if x['evenement'] == ev] for ev in dict.fromkeys(x['evenement'] for x in it)}
    srcs = [{'evenement': ev, 'code': code, 'libelle': r['indicateur'] + (' : %s %s' % (r['valeur'], r['unite']) if r['valeur'] else ''), 'organisme_ou_source': r['organisme'] or r['source'],
             'nature': r['nature'], 'limite': r['limite'], 'url': r['url'], 'date': DATE} for code, r in nouvelles.items() for ev in ref_evts[code]]
    C[CLE] = {'date': DATE,
              'source': 'Branches complètes du %s (lots %s), intégrées par echanges/entrants/branches-2026-12-05/integrer_branches.py : passages retrouvés dans les pièces, formules recalculées (tolérance 0,6 %%). Propositions de Claude, non indépendantes ; evenements.csv et observatoire.json inchangés.' % (DATE_TEXTE, ', '.join(l[0] for l in lots)),
              'liens': par(list(liens.values())), 'contradictions': par(list(ctr_ev.values())), 'sources': par(srcs), 'consequences': par(csq), 'ampleurs': par(list(amp.values())),
              'limites_refs': {c: {kk: v for kk, v in l.items() if kk != 'lot'} for c, l in limites.items()}, 'documents_maj': hist_maj,
              'documents_complements': complements, 'donnees_corrigees': dq_trace,
              'formules_remplacees': {fr['evenement'] + '|' + fr['grandeur']: {kk: v for kk, v in fr.items() if kk not in ('evenement', 'grandeur')} for fr in formules_remplacees},
              'bilans': rapport['bilans']}
    C[CLE_R] = dict(rech)
    sortie[DIST + 'corrections-finales-data.js'] = ecrire_js(DIST + 'corrections-finales-data.js', ct, ci, cfin, C)

    ecrits = []
    for p, txt in sortie.items():
        if not os.path.exists(p) or open(p, encoding='utf-8', newline='').read() != txt:
            with open(p, 'w', encoding='utf-8', newline='') as fh:
                fh.write(txt)
            ecrits.append(os.path.relpath(p, CAP))
    assert {f: empreinte(f) for f in FIGES} == figes, 'evenements.csv ou observatoire.json modifié'
    json.dump({'date': DATE, 'lots': rapport['lots'], 'retenus': rapport['retenus'], 'ecartes': rapport['ecartes'], 'erreurs_ecartees': rapport['erreurs'],
               'formules': rapport['formules_resume']}, open(ICI + 'CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({'fichiers_modifies': ecrits, 'figes_inchanges': [os.path.relpath(f, CAP) for f in FIGES]}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
