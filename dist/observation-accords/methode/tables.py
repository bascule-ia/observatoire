# -*- coding: utf-8 -*-
"""Tables dérivées, calculées à partir des registres et de la table des engagements.
Utilisé par le constructeur et par le rejeu depuis le ZIP : mêmes fonctions, mêmes résultats."""
import collections
SUB = 'engagement substantiel'; PRO = 'obligation de procédure ou de gouvernance'; FOR = 'formation'; DRO = 'droits d’auteur et droits voisins'; CHA = 'charge de travail et déconnexion'; USA = 'autre règle d’usage'
DEBUT = '2026-01-01'
def comparaison(eng, reg):
    """eng : lignes de CAS-DECISIFS ; reg : lignes du registre d'entreprise."""
    R = {r['identifiant']: r for r in reg}
    def infos(e):
        T = [R[t] for t in e['textes'].split(' | ') if t in R]
        return dict(A=any(r['emplacement_de_l_ia'].startswith(('titre', 'intitulé')) for r in T), date=min(r['date_de_signature'] for r in T), mixte=any(r['organise_des_departs'] == 'oui' for r in T) or 'mixte' in e['changement'] or 'rupture conventionnelle' in e['limites'])
    I = {e['engagement']: infos(e) for e in eng}
    extraits = [r for r in reg if r['statut_v2'].startswith('engagement ferme hors des trois familles')]
    L = [['lecture', 'période', 'substantiel : certains', 'substantiel : douteux', 'dont dans un accord mixte (départs)', 'droits d’auteur et droits voisins : fermes', 'procédure ou gouvernance : fermes, relus en texte intégral', 'formation : ferme, relu en texte intégral', 'gouvernance, formation, usage, charge de travail : fermes, lus par extraits seulement (textes)']]
    for nom, fa in (('A — IA dans le titre ou un intitulé', lambda i: i['A']), ('B — clause rattachée à l’IA, quel que soit l’emplacement', lambda i: True)):
        for per, fp in (('toutes dates examinées', lambda e, i: True), ('signés depuis le 1er janvier 2026', lambda e, i: i['date'] >= DEBUT), ('antérieurs à 2026 dont la validité au 28 novembre 2026 est vérifiable par le texte', lambda e, i: i['date'] < DEBUT and e['validite'].startswith('en vigueur'))):
            S = [e for e in eng if fa(I[e['engagement']]) and fp(e, I[e['engagement']])]
            c = lambda cat, st=None: sum(1 for e in S if e['categorie'] == cat and (st is None or e['statut'] == st))
            ex = [r for r in extraits if (nom.startswith('B') or r['emplacement_de_l_ia'].startswith(('titre', 'intitulé'))) and (per.startswith('toutes') or (per.startswith('signés') and r['date_de_signature'] >= DEBUT))]
            L.append([nom, per, c(SUB, 'retenu'), c(SUB, 'douteux'), sum(1 for e in S if e['categorie'] == SUB and I[e['engagement']]['mixte']), c(DRO), c(PRO), c(FOR), len(ex) if not per.startswith('antérieurs') else 'non évalué'])
    return L
def unites(eng, reg):
    R = {r['identifiant']: r for r in reg}; L = [['ensemble', 'textes', 'accords (un accord et ses avenants comptent pour un)', 'engagements distincts', 'entreprises ou groupes (SIREN)']]
    def ligne(nom, E):
        T = sorted({t for e in E for t in e['textes'].split(' | ')}); acc = len({(R[t]['accord_lie'] or t) if t in R and R[t]['accord_initial_ou_avenant'] == 'avenant' and R[t]['accord_lie'] else t for t in T})
        L.append([nom, len(T), acc, len(E), len({R[t]['siret'][:9] for t in T if t in R})])
    ligne('engagements substantiels, certains', [e for e in eng if e['categorie'] == SUB and e['statut'] == 'retenu'])
    ligne('engagements substantiels, douteux', [e for e in eng if e['categorie'] == SUB and e['statut'] == 'douteux'])
    ligne('droits d’auteur et droits voisins, fermes', [e for e in eng if e['categorie'] == DRO])
    ligne('procédure ou gouvernance, fermes, relus en texte intégral', [e for e in eng if e['categorie'] == PRO])
    ligne('formation, ferme, relu en texte intégral', [e for e in eng if e['categorie'] == FOR])
    ligne('tous les engagements relus en texte intégral', eng)
    v = [r for r in reg if r['le_motif_designe_l_ia'] == 'oui']
    L.append(['textes d’accords d’entreprise où le motif désigne l’IA (registre complet)', len(v), 'non calculé : la base ne relie pas les avenants', 'sans objet', len({r['siret'][:9] for r in v})])
    return L
def perimetres(reg):
    cats = ['engagement substantiel, certain', 'engagement substantiel, douteux', DRO, PRO, FOR, CHA, USA, 'simple mention ou contexte']
    def cat(r):
        s, c = r['statut_v2'], r['categorie_v2']
        if c == SUB: return cats[0] if s == 'retenu' else cats[1]
        if c in (DRO, PRO, FOR, CHA, USA): return c
        return {'gouvernance': PRO, 'formation': FOR, 'règle d’usage': USA}.get(r['categorie_principale'], cats[7])
    L = [['périmètre', 'textes avec un motif', 'homonymes', 'sens indéterminé', 'le motif désigne l’IA'] + cats]
    for e in ('titre', 'intitulé d’un chapitre ou article', 'corps du texte seulement', None):
        a = [r for r in reg if e is None or r['emplacement_de_l_ia'] == e]; v = [r for r in a if r['le_motif_designe_l_ia'] == 'oui']; k = collections.Counter(cat(r) for r in v)
        L.append([e or 'ensemble', len(a), sum(r['le_motif_designe_l_ia'].startswith('non') for r in a), sum(r['le_motif_designe_l_ia'] == 'indéterminé' for r in a), len(v)] + [k[c] for c in cats])
    return L
def couverture(comp, C):
    """comp : registre des candidats complémentaires ; C : comptages de recherche (donnees/comptages_de_recherche.json)."""
    L = [['ensemble', 'documents où le motif apparaît', 'déjà dans le registre des motifs fixés (doublons)', 'candidats uniques hors registre', 'écartés avant lecture', 'textes examinés', 'intelligence artificielle', 'gestion algorithmique du travail', 'automatisation sans IA avérée', 'homonymes et autres sens', 'sens indéterminé', 'textes portant un engagement nouveau', 'restant à lire ou inaccessibles']]
    for nom, cle in (('sigle « IA » seul', 'sigle seul'), ('« ChatGPT », « Copilot », « chatbot », « IAG »', 'outil ou IAG'), ('« algorithme »', 'algorithme'), ('motifs supplémentaires (« I.A. », « machine learning », « GPT »…)', 'motif supplémentaire')):
        S = [r for r in comp if r['ensemble'] == cle]; k = collections.Counter(r['classe'] for r in S); c = C[cle]
        L.append([nom, c['documents'], c['dans_le_registre'], c['uniques'], c.get('ecartes', 0), len(S), k['intelligence artificielle'], k['gestion algorithmique du travail'], k['automatisation sans IA avérée'], k['homonyme ou autre sens'], k['indéterminé'], sum(1 for r in S if r['engagement']), 0])
    L.append(['recouvrements entre ces quatre ensembles', C['recouvrements'], '', '', '', '', '', '', '', '', '', '', ''])
    L.append(['documents sans texte exploitable (toute la base)', C['sans_texte'], '', '', '', 0, '', '', '', '', '', '', C['sans_texte']])
    return L
