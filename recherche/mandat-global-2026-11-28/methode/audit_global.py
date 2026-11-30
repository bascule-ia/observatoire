# -*- coding: utf-8 -*-
"""Étape 1 : audit de tous les événements. Lit la référence reçue, les classements (donnees_audit177) et la couche déjà auditée.
Fonctions pures sur les fichiers du relais ; le contrôle des valeurs aux repères demande le corpus."""
import os, re, csv, json, collections
import donnees_audit177 as d
NE = 'ampleur de l’effet non établie'
def nettoie(s):
    s = re.sub(r'\s*\((?:[^()]*\b(?:E\d{2,}|PREC-[A-Z0-9-]+|REF-[A-Z0-9-]+|PUB-[A-Z0-9-]+)\b[^()]*)\)', '', str(s or ''))
    return re.sub(r'\b(?:E\d{2,}|PREC-[A-Z0-9-]+|REF-[A-Z0-9-]+|PUB-[A-Z0-9-]+|EV[TP]-[A-Z0-9-]+)\b', '', s).replace(' ,', ',').replace('  ', ' ').strip(' ;,')
def lien_ia(t):
    t = (t or '').lower()
    if t.startswith('par construction'): return 'par construction : l’événement porte sur l’IA elle-même', ''
    if t.startswith('sans objet'): return 'sans objet : décision, règle ou indicateur de contexte', 'Cet événement décrit une décision ou un contexte ; il ne mesure pas un effet de l’IA.'
    if t.startswith('déclarée'): return 'déclarée par les répondants', 'La part de l’IA est celle que déclarent les personnes interrogées.'
    if any(k in t for k in ('aucune', 'sans lien', 'faible', 'non établie', 'inconnue', 'non mesurable', 'non séparable', 'indirecte', 'ne sépare pas')): return 'indicateur toutes causes : la part de l’IA n’est pas mesurée', 'Indicateur toutes causes : la part de l’IA n’y est pas mesurée.'
    return 'partagée ou discutée', 'La part de l’IA est partagée avec d’autres causes et n’est pas mesurée.'
DEC = ('promulg', 'publi', 'décision', 'adopt', 'loi ', 'texte', 'accord', 'désignation', 'annonce', 'dépôt', 'délibération', 'un projet', 'un cas', 'un service', 'une mesure', 'un essai', 'un audit', 'une étude', 'une évaluation', 'un incident', 'jugement', 'sanction', 'procédure', 'offre ouverte', 'fonction ouverte', 'attribution', 'autorisation', 'généralisation', 'résultats', 'preuve', 'obligation', 'ligne budgétaire', 'mention', 'document', 'bilan', 'règle', 'plan ou', 'scénario', 'premiers projets')
def type_evt(seuil):
    s = str(seuil or '').lower()
    if re.search(r'\d', s) and not any(s.startswith(k) for k in ('un ', 'une ', 'deux événements')) : return 'indicateur chiffré'
    if any(k in s for k in DEC): return 'décision, publication ou fait à constater'
    return 'autre : issues multiples ou critère qualitatif'
def charger(rel):
    inv = json.load(open(os.path.join(rel, 'INVENTAIRE-AUDIT.json'), encoding='utf-8'))['events']
    ref = json.load(open(os.path.join(rel, 'REFERENCE-216-EVENEMENTS.json'), encoding='utf-8'))
    lp = json.load(open(os.path.join(rel, 'LECTURE-PRESENTATION.json'), encoding='utf-8'))
    return inv, ref, lp
def grandeurs(inv, ref, lp):
    E = ['evenement', 'rang', 'origine_de_l_audit', 'grandeur', 'valeur', 'unite', 'nature_au_referentiel', 'formule', 'note', 'role', 'traitement', 'motif_ou_probleme']
    R = []; EV = ref['evenements']; A = lp['audit']['evenements']
    for e in inv:
        i = e['id']
        if e['audit_precedent']:
            for g in A.get(i, {}).get('grandeurs', []):
                R.append([i, g.get('rang', ''), 'lot consolidé du 28 novembre (repris)', g.get('grandeur_affichee', ''), g.get('valeur', ''), g.get('unite', ''), g.get('nature_affichee', ''), g.get('formule_affichee', ''), g.get('note_affichee', ''), g.get('role_propose', ''), g.get('traitement_propose', ''), g.get('probleme_releve', '')])
        else:
            for k, g in enumerate((EV[i]['ampleur_si_l_evenement_survient'] or {}).get('combien') or []):
                tr, motif = d.TR.get((i, k), ('à garder en détail', ''))
                R.append([i, k, 'mandat global (grandeur relue)', g['grandeur'], g['valeur'], g['unite'], g['nature'], g['formule'], g.get('note', ''), d.ROLE[d.R[i][k]], tr, motif])
    return E, R
def evenements(inv, ref, lp, approfondis=()):
    E = ['evenement', 'titre', 'thematiques_et_chemins', 'audit_precedent', 'type_d_evenement', 'population', 'seuil', 'temporalite', 'nombre_de_grandeurs', 'indicateur_actuel_propose', 'ampleur', 'lien_avec_l_ia', 'avertissement_essentiel', 'titre_qui_surinterprete', 'doublon_possible', 'presentation_courte_pour_le_lecteur', 'origine_de_la_presentation', 'profondeur_de_lecture']
    R = []; EV = ref['evenements']; A = lp['audit']['evenements']; dbl = collections.defaultdict(list)
    for a, b, m in d.DOUBLONS: dbl[a].append(m); dbl[b].append(m)
    for e in inv:
        i = e['id']; x = EV[i]; df = x['definition']; g = (x['ampleur_si_l_evenement_survient'] or {}).get('combien') or []
        cat, avert = lien_ia(x.get('part_attribuable_a_l_ia')); th = ' ; '.join('%s/%s' % (r['thematique'], r['chemin']) for r in e['rattachements'])
        ty = type_evt(df.get('seuil'))
        if e['audit_precedent']:
            a = A.get(i, {}); ind = a.get('grandeur_a_mettre_en_avant', ''); amp = NE if 'non établie' in ind else 'voir l’indicateur'; avert = a.get('avertissement_indispensable', avert)
            orig = 'lot consolidé et corrections finales (repris)'; prof = 'sources relues (fiche prioritaire)' if a.get('fiche_prioritaire') else 'passages aux repères relus (lot consolidé)'; ng = a.get('nombre_de_grandeurs', len(g))
        else:
            refs = [s for s in (x.get('sources') or []) if str(s.get('type', '')).startswith('donnée')]
            ind = nettoie(refs[0]['libelle']) if (refs and ty == 'indicateur chiffré') else ''
            obs = [(k, y) for k, y in enumerate(g) if d.R[i][k] in 'EP' and d.TR.get((i, k), ('',))[0] != d.M]
            amp = (('variation constatée, toutes causes : ' if d.R[i][obs[0][0]] == 'E' else 'estimation publiée, autre contexte : ') + '%s = %s %s' % (obs[0][1]['grandeur'], ('%g' % obs[0][1]['valeur']).replace('.', ','), obs[0][1]['unite'])) if obs else NE
            orig = 'proposée par règle à partir du référentiel, relue en liste'; prof = 'titre, définition et grandeurs relus ; valeurs contrôlées aux repères par programme ; sources non relues dans leur contexte'; ng = len(g)
            if i in approfondis: prof = 'sources relues par lecture déléguée (fiche approfondie) ; ' + prof.split(' ; ')[0]
        if cat.startswith('sans objet') and ty == 'indicateur chiffré' and not e['audit_precedent']: avert = 'Indicateur de contexte : il ne mesure pas un effet de l’IA.'
        pres = ' '.join(p for p in [('Indicateur : %s.' % ind.rstrip('.')) if ind and 'non établie' not in ind else '', ('Seuil de l’événement : %s.' % nettoie(df.get('seuil')).rstrip('.')) if ty == 'indicateur chiffré' else ('À constater : %s.' % nettoie(df.get('seuil')).rstrip('.')), ('Ampleur de l’effet non établie.' if amp == NE else 'Ampleur : %s.' % amp.rstrip('.')) if amp != 'voir l’indicateur' else (ind[0].upper() + ind[1:].rstrip('.') + '.' if 'non établie' in ind else ''), avert] if p)
        R.append([i, x['titre'], th, 'oui' if e['audit_precedent'] else 'non', ty, nettoie(df.get('population')), nettoie(df.get('seuil')), nettoie(df.get('echeance')), ng, ind, amp, cat, avert, d.TITRES.get(i, ''), ' | '.join(dbl.get(i, [])), pres, orig, prof])
    return E, R
def signalements(inv, ref):
    E = ['evenement', 'type', 'constat']; R = []; EV = ref['evenements']
    for i, c in d.TITRES.items(): R.append([i, 'titre qui surinterprète la définition', c])
    for a, b, m in d.DOUBLONS: R.append([a + ' ; ' + b, 'doublon ou recouvrement possible', m])
    for e in inv:
        if e['audit_precedent']: continue
        x = EV[e['id']]; cat, _ = lien_ia(x.get('part_attribuable_a_l_ia'))
        if cat.startswith('indicateur toutes causes'): R.append([e['id'], 'les sources ne mesurent pas l’effet de l’IA', 'Part attribuable à l’IA au référentiel : « %s ». L’indicateur est toutes causes.' % nettoie(x.get('part_attribuable_a_l_ia'))])
    return E, R
