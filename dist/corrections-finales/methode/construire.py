# -*- coding: utf-8 -*-
import os, sys, csv, json, shutil, collections
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
import donnees_final as d, outils as o, chemins
RAC = os.path.abspath(os.path.join(ICI, '..', '..')); TRA = os.path.join(RAC, 'final-2026-11-28'); PAQ = os.path.join(TRA, 'paquet')
if os.path.isdir(PAQ): shutil.rmtree(PAQ)
for s in ('corrections', 'fiches', 'tables', 'sources/pieces', 'methode', 'integration'): os.makedirs(os.path.join(PAQ, s))
P = lambda *a: os.path.join(PAQ, *a)
ex = {e['id']: e for e in json.load(open(os.path.join(RAC, 'consequences-2026-11-28', 'relais', 'MESURES-A-RELIRE.json'), encoding='utf-8'))['events']}
obs = json.load(open(os.path.join(RAC, 'livrables-claude-2026-11-27-v13e', 'integration', 'observatoire.json'), encoding='utf-8'))['evenements']
REG = {r['code']: r for r in csv.DictReader(open(os.path.join(RAC, 'livrables-claude-2026-11-27-v13e', 'integration', 'sources_references.csv'), encoding='utf-8'), delimiter=';')}
def ancien(ev, emp):
    """Renvoie (texte trouvé à l'emplacement, origine) ou (None, origine)."""
    p = emp.split(':')
    try:
        if p[0] == 'nouveau': return '', 'ajout'
        if p[0] == 'obs':
            e = obs[ev]
            if p[1] == 'titre': return e['titre'], 'référentiel du 27 novembre'
            return e['ampleur_si_l_evenement_survient']['combien'][int(p[2])][p[3]], 'référentiel du 27 novembre'
        if p[0] == 'reg': return REG[p[1]][p[2]], 'registre des sources du 27 novembre'
        e = ex[ev]
        if p[1] == 'grandeur': return e['toutes_les_grandeurs'][int(p[2])][p[3]], 'export du 28 novembre'
        if p[1] == 'avant': return e['mesure_mise_en_avant_dans_explorateur'][p[2]], 'export du 28 novembre'
        if p[1] == 'source': return next(s for s in e['sources'] if s.get('code') == p[2])[p[3] if len(p) > 3 else 'libelle'], 'export du 28 novembre'
        return e[p[1]], 'export du 28 novembre'
    except Exception: return None, 'emplacement introuvable'
DEFK = ('population', 'seuil', 'echeance', 'critere_de_constat', 'evenement')
E = ['correction', 'arbitrage', 'evenement', 'dans_les_parcours_affiches', 'categorie', 'type', 'champ', 'ancien_texte_exact', 'nouveau_texte_exact', 'indication_pour_le_lecteur', 'source', 'motif', 'population', 'indicateur', 'seuil', 'horizon', 'critere_de_constat', 'ancien_texte_verifie_dans', 'etat_d_integration', 'historique']
R = []
for cid, ar, ev, typ, champ, emp, old, new, lect, src, motif in d.C:
    txt, orig = ancien(ev, emp); ok = (txt == old)
    if emp == 'nouveau': etat = 'ajout restant à intégrer ; état actuel inconnu'
    elif not ok: etat = 'ANCIEN TEXTE NON RETROUVÉ'
    elif orig.startswith('export'): etat = 'restant à intégrer d’après le dernier export reçu (28 novembre) ; intégration postérieure non vérifiable d’ici'
    else: etat = 'état actuel inconnu : ancien texte présent dans le ' + orig + ', élément absent de l’export'
    hist = 'conserver l’ancien texte à l’historique, hors affichage actif' if old else 'sans objet : ajout'
    R.append([cid, ar, ev, 'oui' if ev in ex else 'non : dans le référentiel seulement', 'A', typ, champ, old, new if new else ('(retrait de l’affichage actif)' if old else ''), lect, src, motif, d.K, d.K, d.K, d.K, d.K, orig if ok else 'non vérifié', etat, hist])
o.ecrire(P('corrections', 'CORRECTIONS-PRESENTATION.csv'), E, R)
open(P('corrections', 'CORRECTIONS-PRESENTATION.json'), 'w', encoding='utf-8').write(json.dumps({'meta': {'date': '2026-11-28', 'statut': 'prêt à intégrer ; rien n’est appliqué ; aucune probabilité modifiée', 'regle': 'aucune correction ne touche la population, l’indicateur, le seuil, l’horizon ni le critère de constat de l’événement estimé'}, 'corrections': [dict(zip(E, r)) for r in R]}, ensure_ascii=False, indent=1))
# passages
cache = {}
def present(rel, frag):
    if rel not in cache: cache[rel] = open(os.path.join(RAC, rel), encoding='utf-8', errors='replace').read()
    return ('oui' if o.serre(frag) in o.serre(cache[rel]) else 'non'), o.ligne(cache[rel], frag)
PASS = []
PTR = []
for pid, ev, obj, etat, (fi, frag), etabli, lim, tranche, cat in d.PT:
    ok, ln = present(fi, frag); PASS.append([pid, fi, ln, frag, ok]); PTR.append([pid, ev, obj, etat, cat, etabli, fi, ln, frag, ok, lim, tranche])
for pid, fi, frag in d.PASSAGES_PLUS:
    ok, ln = present(fi, frag); PASS.append([pid, fi, ln, frag, ok])
o.ecrire(P('tables', 'POINTS-RESOLUS.csv'), ['point', 'evenement', 'objet', 'etat', 'categorie_finale', 'ce_qui_est_etabli', 'fichier', 'ligne', 'passage_decisif', 'passage_present', 'limites', 'ce_qui_permettrait_de_trancher'], PTR)
# transparence
CX = json.load(open('/root/.claude/uploads/c88c0367-6e61-596e-a95f-6a384ed39ca4/7599c007-Bascule-IA-transparence-donnees-2026-11-27.json', encoding='utf-8'))
PRO = {p['preuve']: p for p in CX['proofs']}; REFS = {r.get('code') or r.get('id'): r for r in CX['references']}
usage = collections.defaultdict(list)
for k in ('EVT-TR-A', 'EVT-TR-B', 'EVT-TR-C', 'EVT-TR-D'):
    for p in ex[k]['preuves']: usage[p].append(k)
TRT = []
for e, s, rel, lu, fi, frag, aff, ecart in d.TRE:
    ok, ln = present(fi, frag); PASS.append([e, fi, ln, frag, ok]); p = PRO[e]; src_s = REFS[s].get('source') or REFS[s].get('titre') or ''
    meme_source = p['source'].split(' — ')[0].strip() == str(src_s).strip() or str(src_s).strip() in p['source']
    TRT.append([e, s, ' ; '.join(usage[e]), p['affirmation'], p['source'], p['repere'], p['limite'], 'établie par le fichier d’origine du 27 novembre : la preuve et la source y citent le même intitulé' if meme_source else 'proposée, à confirmer : intitulés différents dans le fichier d’origine',
                'à confirmer seulement si ces identifiants ont été redéfinis depuis : l’export du 28 novembre n’en redonne pas les libellés', rel, lu, aff, fi, ln, frag, ok, ecart, 'une seule étude : %s et %s ne se comptent pas comme deux confirmations' % (e, s)])
o.ecrire(P('tables', 'TRANSPARENCE-IDENTIFIANTS.csv'), ['preuve', 'source', 'propositions', 'affirmation_d_origine', 'source_citee_a_l_origine', 'repere_d_origine', 'limite_d_origine', 'niveau_de_certitude_du_lien', 'reserve', 'relation_de_document', 'document_lu_a_l_origine', 'relation_d_affirmation_avec_le_lot16', 'piece_conservee', 'ligne', 'fragment_controle', 'fragment_present', 'ecart_ou_remarque', 'independance'], TRT)
open(P('sources', 'pieces', 'definitions_d_origine_TR-E.json'), 'w', encoding='utf-8').write(json.dumps({'origine': 'extrait du fichier de données « transparence » du 27 novembre 2026 reçu de l’utilisateur : liste « proofs »', 'proofs': CX['proofs']}, ensure_ascii=False, indent=1))
o.ecrire(P('tables', 'CHOIX-EDITORIAUX.csv'), ['choix', 'evenement', 'question', 'ou_lire'], [list(b) for b in d.B])
o.ecrire(P('tables', 'NON-VERIFIABLE.csv'), ['point', 'evenement', 'information', 'piece_manquante', 'ce_qui_permettrait_de_trancher'], [list(n) for n in d.NV])
o.ecrire(P('tables', 'JOURNAL-AVANT-APRES.csv'), ['objet', 'avant_lot_blocages', 'apres', 'motif'], [list(j) for j in d.JOURNAL])
for f in ('oj_L_202601744_en.txt', 'oj_L_202601744_en.xhtml'): shutil.copy(os.path.join(TRA, 'complements', f), P('sources', 'pieces', f))
incl = {d.OJ: 'sources/pieces/oj_L_202601744_en.txt'}
o.ecrire(P('sources', 'PASSAGES.csv'), ['objet', 'fichier_du_corpus', 'ligne', 'fragment', 'fragment_present', 'piece_incluse'], [p + [incl.get(p[1], '')] for p in PASS])
o.ecrire(P('sources', 'ACCES.csv'), ['voie', 'resultat', 'suite'], [
 ['dépôt ouvert de l’Office des publications de l’Union (adresse du Journal officiel, négociation de contenu, anglais)', 'texte officiel obtenu', 'lu ; joint'],
 ['site de consultation du droit de l’Union (cinq adresses essayées sur deux lots)', 'réponse vide, code 202', 'aucun contournement'],
 ['site du service statistique du ministère du Travail', 'vérification humaine exigée', 'aucun contournement ; étude non lue'],
 ['site d’information officielle sur la vie publique', 'navigateur exigé', 'aucun contournement'],
 ['site de presse sur l’alternance (article du 20 août 2024)', 'page lue', 'source secondaire'],
 ['recherches en ligne', 'trois requêtes sur deux lots', 'pistes, non preuves']])
for f in sorted(os.listdir(os.path.join(TRA, 'fiches_src'))): shutil.copy(os.path.join(TRA, 'fiches_src', f), P('fiches', f))
for f in ('donnees_final.py', 'outils.py', 'construire.py', 'chemins.py', 'test_chemins.py'): shutil.copy(os.path.join(ICI, f), P('methode', f))
shutil.copy(os.path.join(ICI, 'rejouer.py'), P('rejouer.py'))
for f in sorted(os.listdir(os.path.join(TRA, 'documents'))): shutil.copy(os.path.join(TRA, 'documents', f), P(f))
st = {'corrections': len(R), 'arbitrages_couverts': len({r[1] for r in R}), 'etats': dict(collections.Counter(r[18].split(' ;')[0].split(' :')[0] for r in R)), 'types': dict(collections.Counter(r[5] for r in R)), 'non_retrouves': [r[0] for r in R if 'NON RETROUVÉ' in r[18]],
      'passages': len(PASS), 'presents': sum(1 for p in PASS if p[4] == 'oui'), 'absents': [p[0] + ':' + p[3][:40] for p in PASS if p[4] != 'oui'], 'points': dict(collections.Counter(p[3] for p in PTR)), 'liens_tr': dict(collections.Counter(t[7].split(' :')[0] for t in TRT)), 'mots_fiches': {f: len(open(P('fiches', f), encoding='utf-8').read().split()) for f in os.listdir(P('fiches'))}}
open(P('integration', 'decompte.json'), 'w', encoding='utf-8').write(json.dumps(st, ensure_ascii=False, indent=1))
open(P('integration', 'paquet_final.json'), 'w', encoding='utf-8').write(json.dumps({'A_pret_a_integrer': [dict(zip(E, r)) for r in R], 'B_choix_editoriaux': [dict(zip(['choix', 'evenement', 'question', 'ou_lire'], b)) for b in d.B], 'C_non_verifiable': [dict(zip(['point', 'evenement', 'information', 'piece_manquante', 'ce_qui_permettrait_de_trancher'], n)) for n in d.NV],
  'points': [dict(zip(['point', 'evenement', 'objet', 'etat', 'categorie_finale', 'ce_qui_est_etabli', 'fichier', 'ligne', 'passage_decisif', 'passage_present', 'limites', 'ce_qui_permettrait_de_trancher'], p)) for p in PTR]}, ensure_ascii=False, indent=1))
M = sorted(chemins.fichiers_presents(PAQ))
open(P('MANIFESTE-SHA256.txt'), 'w', encoding='utf-8', newline='\n').write(''.join('%s  %s\n' % (chemins.empreinte(chemins.chemin_local(PAQ, m)), m) for m in M))
print(json.dumps(st, ensure_ascii=False)); print(len(M), 'fichiers')
