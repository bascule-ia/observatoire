# -*- coding: utf-8 -*-
"""Résultats de l'observation, recalculés à partir des registres et de la table des engagements (utilisé par l'assembleur et par le rejeu)."""
import collections
import tables as T
NON = 'non documenté par ce décompte'
def resultats(eng, reg, comp, C):
    cmp_ = T.comparaison(eng, reg); L = [['règle de comptage', 'période', 'catégorie', 'unité', 'nombre', 'portée de la lecture']]
    noms = cmp_[0]
    for l in cmp_[1:]:
        for k, portee in ((2, 'texte intégral relu'), (3, 'texte intégral relu, sauf un engagement relu par passages'), (4, 'compris dans les deux lignes précédentes'), (5, 'texte intégral relu'), (6, 'texte intégral relu'), (7, 'texte intégral relu'), (8, 'extraits seulement : minimum')):
            L.append([l[0], l[1], noms[k], 'textes' if k == 8 else 'engagements', l[k], portee])
    return L
def perimetre(reg, comp, C, branche, eng):
    oui = [r for r in reg if r['le_motif_designe_l_ia'] == 'oui']
    return [['élément', 'valeur', 'précision'],
            ['notices de la base examinées', C['notices'], 'accords d’entreprise signés depuis le 1er septembre 2017 et diffusés jusqu’au 23 novembre 2026'],
            ['notices dont le texte a été lu par programme', C['texte_lu'], 'recherche de motifs sur le texte entier'],
            ['documents sans texte exploitable', C['sans_texte'], 'contenu inconnu'],
            ['textes contenant un motif fixé', C['motif_fixe_apres_retrait_des_mentions_automatiques'], 'après retrait des mentions automatiques'],
            ['candidats complémentaires lus', len(comp), 'sigle seul, outils, algorithme, motifs supplémentaires'],
            ['textes au registre', len(reg), 'lus par extraits par une lecture déléguée'],
            ['textes où le motif désigne l’IA', len(oui), 'classement par lecture d’extraits ; non confirmés un par un en lecture intégrale'],
            ['textes relus en texte intégral', len({t for e in eng for t in e['textes'].split(' | ')} - {'ACCOTEXT000051402145', 'ACCOTEXT000051402146'}) + 1, 'treize textes portant un engagement et un texte exclu ; deux autres textes sont relus par passages'],
            ['engagements relus', len(eng), 'un engagement peut figurer dans plusieurs textes'],
            ['textes de branche mentionnant l’IA', sum(1 for b in branche if b['categorie_principale'] != 'homonyme'), 'base des conventions et accords de branche au 8 novembre 2026 ; passages lus'],
            ['entreprises ou groupes au registre (SIREN)', len({r['siret'][:9] for r in oui}), 'parmi les textes où le motif désigne l’IA']]
def niveaux(eng):
    L = [['engagement', 'entite', 'categorie', 'famille', 'statut', 'engagement_ecrit', 'application_effective', 'resultat_observe', 'effet_attribuable_a_l_ia', 'duree_de_l_engagement', 'duree_des_effets']]
    for e in eng: L.append([e['engagement'], e['entite'], e['categorie'], e['famille'], e['statut'], 'établi par le texte publié (' + e['reperes'] + ')', NON, NON, NON, e['duree'], NON])
    return L
