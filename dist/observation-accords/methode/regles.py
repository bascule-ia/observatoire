# -*- coding: utf-8 -*-
"""Règles de classement, fixées avant le dépouillement de l'archive globale (mises au point sur trois archives hebdomadaires).
Le programme ne décide jamais qu'un engagement est retenu : il désigne des passages à lire."""
import re
FIX = re.compile(r"intelligences?\s+artificielles?|\bIA\s+g[ée]n[ée]rative|\bl[’']IA\b|\(IA\)", re.I)   # motifs de la proposition V2
SIGLE = re.compile(r"\bIA\b")                                                                               # élargi : sigle seul, sensible à la casse
ARTEFACTS = re.compile(r"Le contenu g[ée]n[ée]r[ée] par l[’']IA peut [êe]tre incorrect\.?|Ce document a été anonymisé par une IA\.?", re.I)
FORMATION = re.compile(r"formation|former\b|formés?\b|sensibilis|mont[ée]e en comp[ée]tence|acculturation|apprentissage", re.I)
GOUVERNANCE = re.compile(r"comit[ée]|commission|\bCSE\b|CSSCT|consult|charte|r[ée]f[ée]rent|observatoire|groupe de travail|n[ée]gociation|dialogue social|\bsuivi\b|information des repr[ée]sentants|expertise|bilan annuel", re.I)
EMPLOI = re.compile(r"licenci|suppressions? d[e’'](?:s)?\s*(?:postes?|emplois?)|maintien (?:de l[’']emploi|des effectifs|dans l[’']emploi|du niveau d[’']emploi)|garanti\w*\s+(?:de |d[’']|l[’'])emploi|aucune? (?:suppression|licenciement|d[ée]part contraint|r[ée]duction d[’']effectif)|d[ée]parts? contraints?|pas de (?:suppression|r[ée]duction d[’']effectif|licenciement)|reclassement|niveau des effectifs|sauvegarde de l[’']emploi|plan social|\bPSE\b", re.I)
TEMPS = re.compile(r"r[ée]duction (?:du|de la|des?) (?:temps|dur[ée]e|horaires?) (?:de|du) travail|dur[ée]e (?:du|hebdomadaire|annuelle) (?:de |du )?travail|semaine de (?:4|quatre) jours|\bRTT\b|temps lib[ée]r[ée]|temps gagn[ée]|jours? de repos suppl[ée]mentaires?|charge de travail", re.I)
GAINS = re.compile(r"partage de la valeur|partage des gains|gains? de productivit[ée]|int[ée]ressement|redistribu|\bprimes?\b|participation aux r[ée]sultats|r[ée]tribution des gains", re.I)
USAGE = re.compile(r"ne (?:doi(?:t|vent)|peu(?:t|vent)|saurai(?:t|ent)) (?:pas|en aucun cas)|interdi|d[ée]cision (?:finale|humaine|automatis[ée]e)|contr[ôo]le humain|supervision humaine|intervention humaine|se substituer|surveillance|droit [àa] la d[ée]connexion|donn[ée]es personnelles|confidentialit[ée]", re.I)
DEPARTS = re.compile(r"rupture conventionnelle collective|\bRCC\b|plan de sauvegarde de l[’']emploi|\bPSE\b|plan de d[ée]parts? volontaires?|cong[ée] de mobilit[ée]|accord de performance collective|\bAPC\b", re.I)
CHIFFRE = re.compile(r"\d")
INTITULE_MOT = re.compile(r"^\s*(?:article|chapitre|titre|partie|section|sous-section|annexe|pr[ée]ambule|axe|th[èe]me)\b", re.I)
INTITULE_NUM = re.compile(r"^\s*(?:\d+(?:[.\-]\d+)*|[IVX]+|[a-zA-Z])\s*[.)\-–:/]\s*\S")
STYLE_TITRE = re.compile(r"^(?:titre|heading|tm\d|toc|ttl|sous-?titre|subtitle|title|article|chapitre)", re.I)
def lire_ligne(l):
    m = re.match(r"^\[([^|\]]*)\|([^\]]*)\]\s?(.*)$", l)
    return (m.group(1), m.group(2), m.group(3)) if m else ('', '', l)
def est_intitule(style, drap, t):
    """Renvoie la règle qui fait d'un paragraphe un intitulé, ou ''."""
    t = t.strip()
    if len(t) > 220: return ''
    if STYLE_TITRE.search(style): return 'style de titre ou de table des matières'
    if INTITULE_MOT.search(t) and len(t) <= 200: return 'commence par Article, Chapitre, Titre…'
    if INTITULE_NUM.search(t) and len(t) <= 140 and not t.rstrip().endswith(('.', ';', ',')): return 'numérotation en tête, texte court'
    if 'g' in drap and len(t) <= 120 and not t.rstrip().endswith(('.', ';', ',')): return 'paragraphe court en gras'
    return ''
def nettoyer(txt): return ARTEFACTS.sub(' ', txt)
def analyser(txt, titre_notice=''):
    """txt : texte paragraphe par paragraphe. Renvoie l'emplacement de l'IA, les drapeaux de contenu et les passages à lire."""
    L = [lire_ligne(l) for l in nettoyer(txt).split('\n') if l.strip()]
    idx = [i for i, (s, d, t) in enumerate(L) if FIX.search(t)]
    idx_sigle = [i for i, (s, d, t) in enumerate(L) if SIGLE.search(t) and i not in idx]
    r = dict(n_paragraphes=len(L), n_par_ia=len(idx), n_par_sigle_seul=len(idx_sigle))
    r['titre_notice_ia'] = bool(FIX.search(titre_notice or '')); r['titre_notice_sigle'] = bool(SIGLE.search(titre_notice or '')) and not r['titre_notice_ia']
    tete = ' '.join(t for s, d, t in L[:6] if len(t) < 300); r['titre_document_ia'] = bool(FIX.search(tete))
    intit = [(i, est_intitule(*L[i])) for i in idx]; intit = [(i, x) for i, x in intit if x and i >= 6 or (x and not r['titre_document_ia'])]
    r['intitules'] = [dict(par=i, regle=x, texte=L[i][2][:220]) for i, x in intit][:12]
    r['emplacement'] = 'titre' if (r['titre_notice_ia'] or r['titre_document_ia']) else ('intitulé' if intit else ('corps' if idx else ('sigle seul' if idx_sigle else 'aucun')))
    # portée de lecture : pour un intitulé, la section jusqu'au prochain intitulé (60 paragraphes au plus) ; sinon le paragraphe et ses deux voisins
    port = set(); section = set(); proche = set()
    for i in idx:
        if est_intitule(*L[i]):
            j = i + 1
            r0 = est_intitule(*L[i]); forts = ('style de titre ou de table des matières', 'commence par Article, Chapitre, Titre…')
            while j < len(L) and j < i + 60 and not (j > i + 1 and est_intitule(*L[j]) in forts + (r0,) and not FIX.search(L[j][2])): j += 1
            port |= set(range(i, min(j, i + 60))); section |= set(range(i, min(j, i + 60)))
        v = {k for k in (i - 2, i - 1, i, i + 1, i + 2) if 0 <= k < len(L)}; port |= v; proche |= {k for k in (i - 1, i, i + 1) if 0 <= k < len(L)}
    if r['emplacement'] == 'titre': port = set(range(len(L)))      # accord dont l'IA est l'objet : tout le texte est dans la portée
    P = [L[k][2] for k in sorted(port)]; bloc = '\n'.join(P)
    r['portee_paragraphes'] = len(port)
    for nom, rx in (('formation', FORMATION), ('gouvernance', GOUVERNANCE), ('usage', USAGE), ('emploi', EMPLOI), ('temps', TEMPS), ('gains', GAINS)):
        ps = [(k, L[k][2]) for k in sorted(port) if rx.search(L[k][2])]
        r[nom] = len(ps); r[nom + '_proche'] = sum(1 for k, t in ps if k in proche)
        r[nom + '_passages'] = [dict(par=k, proche=k in proche, texte=t[:900], chiffre=bool(CHIFFRE.search(t))) for k, t in sorted(ps, key=lambda x: (x[0] not in proche, x[0]))][:12] if nom in ('emploi', 'temps', 'gains') else []
    tout = '\n'.join(t for s, d, t in L)
    r['departs'] = bool(DEPARTS.search((titre_notice or '') + ' ' + tete)); r['departs_dans_le_texte'] = len(DEPARTS.findall(tout))
    r['premiers_passages_ia'] = [dict(par=i, texte=L[i][2][:400]) for i in idx[:4]]
    return r
