"""Construit dist/fiches-consolidees-data.js à partir du lot Fable du 29/11 et du complément hors pièces.

Rejouable. Reprend les 39 fiches consolidées (31 corrections établies déjà appliquées par Fable), puis applique
seulement : la correction de portée de l'essai sur la solitude (contre-lecture Codex), les précisions hors pièces
en limites, et les traitements provisoires des arbitrages (ARBITRAGES.csv). Aucune définition ni probabilité.
Usage, depuis bascule-ia/ : python -B echanges/outils/construire_fiches.py
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOT = ROOT / 'echanges/entrants/fable-20261129'
HP = ROOT / 'echanges/entrants/hors-pieces-20261129'
SORTIE = ROOT / 'dist/fiches-consolidees-data.js'
CLOTURE = ROOT / 'echanges/entrants/cloture-etape1-20261129'
LOTS_13H47 = ROOT / 'echanges/entrants/lots-13h47-fable-20261129'

# Contre-lecture Codex du 29/11 : l'essai n'a pas de groupe sans assistant ; il ne prouve pas l'absence d'effet.
PORTEE_SOLITUDE = [
    ('mecanisme', "L'essai randomisé disponible ne trouve aucun effet des conditions imposées ;",
     "L'essai randomisé disponible compare des façons d'utiliser un même assistant, sans groupe qui n'en utilise aucun : il ne détecte pas de différence entre ces conditions, ce qui n'établit pas l'absence d'effet de l'usage ;"),
    ('part_ia', "l'essai randomisé ne montre pas d'effet des conditions expérimentales.",
     "l'essai randomisé, sans groupe sans assistant, ne détecte pas de différence entre les conditions comparées, ce qui n'établit pas l'absence d'effet."),
]


# Recherche -> (précision affichée, début de la lacune qu'elle lève). Sens repris de RECHERCHES-HORS-PIECES.csv.
PRECISIONS = {
    'R1': ("Le règlement européen de 2017 définit le dispositif médical par la destination que lui donne le fabricant. Il ne dit pas qu’un assistant généraliste échappe à ce régime : la qualification d’un produit se décide au cas par cas, et aucune position d’autorité sur ces assistants n’a été lue.",
           'La règle qui fait dépendre le statut de dispositif médical'),
    'R2': ("Selon le Code du travail, l’employeur de l’intérimaire est l’entreprise de travail temporaire, et le licenciement économique est celui « effectué par un employeur ». Que la fin d’une mission échappe au licenciement collectif de l’entreprise utilisatrice est une déduction de ces deux articles : aucun texte lu ne l’énonce ainsi, et la jurisprudence n’a pas été recherchée.",
           'La règle selon laquelle une fin de mission échappe'),
    'R3': ("Office statistique européen, France, 2025 : 37,55 % des entreprises de 250 personnes ou plus qui utilisent l’IA ont un outil développé par leurs propres salariés, contre 18,61 % pour celles de 10 à 49 personnes. Ces parts portent sur les entreprises utilisatrices de l’IA, pas sur toutes les entreprises (21,8 % et 2,8 %) ; enquête déclarative.",
           'Les chiffres de 38 % et 19 %'),
    'R4': ("Les 29 milliards d’euros correspondent à 15 % des 196,4 milliards de ventes en ligne de 2025 publiés par la fédération du commerce en ligne, dont 120 milliards de services. Le calcul suppose que la part du trafic égale la part des ventes : c’est une hypothèse, et le chiffre de base vient d’une fédération professionnelle.",
           'Le calcul des 29 milliards'),
    'R5': ("Essai cosigné par quatre salariés de l’éditeur de l’assistant étudié, sur onze auteurs (les sept autres relèvent d’un laboratoire universitaire), ce qui ne rend pas ses résultats faux. Aucune déclaration de financement ou d’intérêts n’a été trouvée sur la page lue. Une version 2 d’octobre 2025 existe et n’a pas été comparée à la version 1.",
           'Les affiliations des auteurs de l’essai'),
    'R6': ("La décision du Conseil constitutionnel est publiée au Journal officiel du 19 août 2026 : la loi précède donc la fenêtre de l’événement, ouverte le 27 novembre 2026. Son numéro et sa date exacte ne sont connus que par des sites de cabinets d’avocats, le site officiel des lois n’ayant pas été accessible.",
           'La date de promulgation de la loi'),
}


def lit(p):
    return list(csv.DictReader(open(p, encoding='utf-8'), delimiter=';'))


def main():
    fiches = json.loads((LOT / 'fiches/FICHES-CONSOLIDEES.json').read_text(encoding='utf-8'))
    acteurs = lit(LOT / 'acteurs/ACTEURS-PAR-MAILLON.csv')
    passages = lit(LOT / 'sources/PASSAGES.csv')
    arbitrages = {a['identifiant']: a for a in lit(LOT / 'lacunes-et-arbitrages/ARBITRAGES.csv')}
    hors = lit(HP / 'RECHERCHES-HORS-PIECES.csv')
    sortie = []
    for f in fiches:
        fid = f['id']
        g = {k: f.get(k) for k in ('id', 'evenements', 'thematique', 'consequence', 'texte_pour_le_lecteur', 'mecanisme', 'touches',
                                   'ampleur', 'nature_du_chiffre', 'part_ia', 'horizon_evenement', 'debut_des_effets', 'duree_des_effets',
                                   'reversibilite', 'limites', 'inconnu', 'independance_des_sources')}
        g['liens'] = [{k: l.get(k) for k in ('rang', 'de', 'vers', 'nature', 'remarque')} for l in f.get('liens', [])]
        g['lacunes'] = list(f.get('lacunes_de_relecture') or [])
        g['precisions'] = []
        if fid == 'TH-LIENS-C1':
            for champ, avant, apres in PORTEE_SOLITUDE:
                assert avant in g[champ], (fid, champ)
                g[champ] = g[champ].replace(avant, apres)
            for l in g['liens']:
                l['remarque'] = (l['remarque'] or '').replace("L’essai randomisé ne trouve aucun effet des conditions imposées",
                                                              "L’essai randomisé, sans groupe sans assistant, ne détecte pas de différence entre les conditions comparées")
        # Recherches hors pièces : formulées à la voix neutre (le texte du lot est à la première personne) ; la lacune
        # qu'une recherche lève est retirée, l'autre partie de la lacune reste affichée.
        for r in hors:
            if r['fiche'] == fid and r['recherche'] in PRECISIONS:
                texte, levee = PRECISIONS[r['recherche']]
                g['precisions'].append(texte)
                if levee:
                    avant = len(g['lacunes'])
                    g['lacunes'] = [l for l in g['lacunes'] if not l.startswith(levee)]
                    assert len(g['lacunes']) == avant - 1, (fid, levee)
        # Arbitrage C39-022 : la phrase visée est un énoncé, que cet affichage ne reprend pas ; rien à appliquer ici.
        acts = []
        for a in acteurs:
            if a['fiche'] != fid:
                continue
            fonction = 'A39-01' if fid in arbitrages['A39-01']['fiches'] and a['verdict'] != 'conforme' else ''
            acts.append({'designation': '' if fonction else a['désignation au registre'], 'role': a['rôle retenu'],
                         'pouvoir': a['nature du pouvoir retenue'], 'maillon': a['maillon'], 'verdict': a['verdict'],
                         'remarque': a['remarque'] if a['verdict'] != 'conforme' else '', 'titulaire': a['titulaire']})
        g['acteurs'] = acts
        ps = [p for p in passages if p['fiche'] == fid]
        g['passages'] = {'total': len(ps), 'conformes': sum(p['interprétation relue'] == 'conforme' for p in ps),
                         'ecarts': [p['remarque'] or p['ce que la fiche en tire'] for p in ps if p['interprétation relue'] == 'écart']}
        sortie.append(g)
    # Appliquer seulement les différences du nouveau lot : préserver les corrections déjà intégrées,
    # notamment les précisions hors pièces et la distinction essai avec/sans assistant.
    avant = {f['id']: f for f in json.loads((CLOTURE / 'recu/FICHES-CONSOLIDEES-lot-du-29-novembre.json').read_text(encoding='utf-8'))}
    apres = {f['id']: f for f in json.loads((CLOTURE / 'fiches/FICHES-CONSOLIDEES-2.json').read_text(encoding='utf-8'))}
    assert set(avant) == set(apres) == {f['id'] for f in sortie}
    ajouts = lit(CLOTURE / 'corrections/AJOUTS-DE-PASSAGES.csv')
    for g in sortie:
        fid = g['id']
        assert avant[fid]['evenements'] == apres[fid]['evenements'] == g['evenements']
        for champ in list(g):
            if champ in avant[fid] and champ in apres[fid] and avant[fid][champ] != apres[fid][champ] and champ not in ('acteurs', 'passages'):
                g[champ] = apres[fid][champ]
        for champ in ('beneficiaires', 'penalises', 'statut_du_benefice', 'statut_du_prejudice', 'enonces'):
            g[champ] = apres[fid].get(champ)
        g['passages_ajoutes'] = [{'affirmation': a['ce que le passage établit'], 'source': a['source'],
                                 'passage': a['passage'], 'fichier': a['fichier joint']} for a in ajouts if a['fiche'] == fid]
        if fid == 'TH-LIENS-C1':
            g['precisions'] = [p for p in g['precisions'] if p != PRECISIONS['R5'][0]]
            g['precisions'].append("L’essai compare des configurations d’assistant entre elles, sans groupe sans assistant. La version révisée du 2 octobre 2025 était déjà utilisée dans la fiche. Quatre des onze auteurs sont salariés de l’éditeur : ce lien d’intérêt ne démontre ni validité ni invalidité des résultats.")
    # Lot Fable « lacunes et signaux » (13 h 47, ad702c1f…) : les trois lacunes sont résolues avec pièce, empreinte et
    # passage (lacunes/LES-3-LACUNES.csv). Seules les phrases affichées que ces pièces rendent inexactes sont remplacées.
    l3 = {r['fiche ou événement'].split(' ')[0]: r for r in lit(LOTS_13H47 / 'LACUNES-ET-SIGNAUX/lacunes/LES-3-LACUNES.csv')}
    assert set(l3) == {'TH-LIENS-C3', 'TH-AUTONOMIE-C2', 'TH-POUVOIR-C3'}
    for g in sortie:
        fid = g['id']
        if fid == 'TH-POUVOIR-C3':
            ancien = [p for p in g['precisions'] if p.startswith('La décision du Conseil constitutionnel est publiée')]
            assert len(ancien) == 1
            g['precisions'] = [p for p in g['precisions'] if p not in ancien]
            g['precisions'].append("Loi n° 2026-798 du 18 août 2026, publiée au Journal officiel du 19 août 2026 : son article 50 prolonge "
                                   "l’expérimentation jusqu’au 31 décembre 2030 et l’étend à des bâtiments ou lieux ouverts au public. La loi "
                                   "précède donc la fenêtre de l’événement, ouverte le 27 novembre 2026. Texte lu sur la reproduction d’un "
                                   "établissement public, non sur le Journal officiel ; l’arrêté fixant la liste des lieux n’a pas été trouvé.")
        elif fid == 'TH-AUTONOMIE-C2':
            a = 'L’enquête citée (40 %) n’a pas de champ décrit dans le passage lu.'
            assert a in g['limites']
            g['limites'] = g['limites'].replace(a, 'L’enquête citée (40 %) a interrogé 349 travailleurs techniques de février à avril 2026, '
                                                  'recrutés selon une méthode décrite ailleurs et non lue ; environ 30 % des réponses sont '
                                                  'incohérentes selon le rapport ; rien sur la France.')
        elif fid == 'TH-LIENS-C3':
            g['precisions'].append("Le billet de l’éditeur du 21 novembre 2025 confirme l’annonce du 29 octobre : limite ramenée à une heure "
                                   "par jour aux États-Unis, retrait des conversations ouvertes pour les moins de 18 ans à partir du 24 novembre. "
                                   "C’est la communication de l’entreprise sur un calendrier, pas un résultat constaté ; hors des États-Unis, "
                                   "le déploiement est annoncé « à venir ».")
    meta = {'date': '2026-11-29', 'origine': 'Lots Fable du 29 novembre, complément hors pièces et clôture étape 1 ; contre-lecture Codex',
            'lecture': 'Fiches rédigées puis relues par le même système (Fable) : relecture directe, pas une validation indépendante.',
            'empreinte_lot': hashlib.sha256((LOT / 'fiches/FICHES-CONSOLIDEES.json').read_bytes()).hexdigest(),
            'empreinte_cloture': hashlib.sha256((CLOTURE / 'fiches/FICHES-CONSOLIDEES-2.json').read_bytes()).hexdigest(),
            'lacunes_resolues': 'Bascule-IA-LACUNES-ET-SIGNAUX-2026-11-29.zip ad702c1f35f400b16bcb9a04db4eae3121b25bd42c9e8b787761c70dcfda6e71'}
    SORTIE.write_bytes(('window.BASCULE_FICHES=' + json.dumps({'meta': meta, 'fiches': sortie}, ensure_ascii=False) + ';\n').encode('utf-8'))
    return sortie


if __name__ == '__main__':
    print(len(main()), 'fiches')
