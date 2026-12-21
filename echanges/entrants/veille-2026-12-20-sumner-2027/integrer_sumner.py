"""20/12/2026 : prédictions de code pour 2027 de Jarred Sumner (créateur de Bun, Anthropic), message X du 19/12/2026, capture Reddit
partagée par Clément. Texte du message lu dans son intégration officielle (page Sulat qui l'embarque), contrebalancé par l'analyse de
Sulat qui confronte chaque prédiction aux faits publiés. Versé comme avis d'un acteur, pas comme mesure. Passages contrôlés mot pour mot.
Même mécanique que veille-2026-12-20-captures-reddit. Idempotent. Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-20-sumner-2027/integrer_sumner.py --dossier <textes> [--ecrire]
  <textes> : sulat.txt (texte extrait de https://news.sulat.com/2026/12/20/sumner-2027-predictions/).
Puis : python3 -I echanges/entrants/veille-2026-12-20-sumner-2027/pages_en.py
"""
import argparse, importlib.util, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-20'
UX = 'https://x.com/jarredsumner/status/2134227982709625047'
US = 'https://news.sulat.com/2026/12/20/sumner-2027-predictions/'

DOCS = [
    dict(fichier='sulat.txt', url=UX, titre='some coding predictions for 2027 (message X)', auteurs='Jarred Sumner',
         institutions='Anthropic (Bun, Claude Code)', date_publication='2026-12-19', type="avis d'un développeur influent employé par un laboratoire d'IA (message court)",
         langue='anglais', perimetre_geographique='mondial (logiciel)',
         methodologie="Aucune : prédictions personnelles en quatre lignes.",
         conclusions=("[avis] En 2027 : les preuves formelles commencent à remplacer les tests unitaires ; des équipes de 1 à 2 personnes livrent "
                      "des logiciels qui demandaient 1 000 ingénieurs ; Rust compile 10 fois plus vite ; une grande partie des logiciels est réécrite, plusieurs fois."),
         limites="Prédiction sans méthode ni mesure ; auteur salarié d'un laboratoire qui vend des outils de code ; texte lu dans l'intégration du message, pas sur X.",
         acteurs='ACT-LAB-ANTHROPIC', statut="acquis (texte intégral du message, via son intégration)", quanti=[],
         passages=['– proofs start to replace unit tests', '– teams of 1-2 ship software that used to take 1000 engineers',
                   '– lots of software you use gets rewritten, multiple times'],
         scenarios=[('SC-146', 'renforce', "Un développeur clé d'Anthropic prédit pour 2027 des réécritures massives de logiciels et des équipes de 1 à 2 personnes à la place de 1 000 ingénieurs (avis)."),
                    ('SC-022', 'documente', "Prédiction d'équipes de 1 à 2 personnes livrant ce qui demandait 1 000 ingénieurs (avis, non mesuré).")]),
    dict(fichier='sulat.txt', url=US, titre="Jarred Sumner's four coding predictions for 2027", auteurs='Sulat AI & Tech News',
         institutions='Sulat', date_publication='2026-12-20', type='analyse de presse spécialisée', langue='anglais', perimetre_geographique='mondial (logiciel)',
         methodologie="Confrontation de chaque prédiction aux cas publiés (portage de Bun, runtime Copilot, feuille de route Rust 2026, mesures C++).",
         conclusions=("[faits publiés] Le portage de Bun (535 496 lignes) a pris 11 jours et environ 165 000 $ de calcul, contre environ trois "
                      "ingénieurs pendant un an à la main ; compilation 3,4 fois plus rapide, pas 10. [constat de l'auteur] Aucun projet publié n'a "
                      "remplacé ses tests par des preuves ; aucun nouveau produit à l'échelle annoncée n'a été fait par 1 à 2 personnes sans suite de tests existante."),
         limites="Analyse d'un média, sur cas publiés seulement.", acteurs='ACT-LAB-ANTHROPIC', statut='acquis (article entier lu)',
         quanti=[dict(grandeur="Coût en calcul du portage de Bun vers Rust par agents (535 496 lignes, 11 jours ; à la main : environ 3 ingénieurs pendant un an)",
                      valeur='165 000', unite='$', territoire='mondial', periode='2026', nature='déclaré par le développeur, repris par la presse',
                      passage='around US$165,000 at API pricing, according to his write-up')],
         passages=['I found no published project that has swapped its unit tests for proofs.',
                   'I found no new product at the scale Sumner describes that was built by one or two people without an oracle',
                   "Bun’s own numbers are about 3.4x end to end, against Sumner’s 10x prediction"],
         scenarios=[('SC-146', 'nuance', "Les réécritures massives existent (Bun, Copilot), mais toutes s'appuient sur une suite de tests existante ; aucune preuve encore pour le reste."),
                    ('SC-022', 'nuance', "Aucun nouveau produit de cette taille fait par 1 à 2 personnes sans tests existants ; le portage de Bun équivaut à environ 3 ingénieurs-années, pas 1 000.")]),
]
SX = "Jarred Sumner (Anthropic, créateur de Bun), message X du 19/12/2026"
S146 = ("2026-12-20 · Avis, pas une mesure : pour 2027, le créateur de Bun, employé d'Anthropic, prédit que les preuves formelles commencent "
        "à remplacer les tests unitaires, que des équipes de 1 à 2 personnes livrent ce qui demandait 1 000 ingénieurs et qu'une grande partie "
        "des logiciels est réécrite, plusieurs fois. — " + SX)
S146B = ("2026-12-20 · Fait publié : le portage de Bun vers Rust (535 496 lignes) a pris 11 jours d'agents et environ 165 000 $ de calcul, "
         "contre environ trois ingénieurs pendant un an à la main. — Sulat (20/12/2026), d'après le compte rendu de Jarred Sumner")
S22 = ("2026-12-20 · Avis : des équipes de 1 à 2 personnes livreraient en 2027 des logiciels qui demandaient 1 000 ingénieurs. — " + SX)
C = ("2026-12-20 · Vérification de presse : aucun projet publié n'a remplacé ses tests par des preuves ; aucun nouveau produit à cette échelle "
     "fait par 1 à 2 personnes sans suite de tests existante ; le portage de Bun équivaut à environ trois ingénieurs-années, et la compilation "
     "est 3,4 fois plus rapide, pas 10. — Sulat (20/12/2026)")
src = lambda u, a, t, d, n: {'url': u, 'author': a, 'title': t, 'date': d, 'reading': 'primaire', 'consulted': DATE, 'note': n}
RX = src(UX, 'Jarred Sumner', 'some coding predictions for 2027', '2026-12-19', "Message lu en entier (via son intégration). Avis, pas une mesure.")
RS = src(US, 'Sulat AI & Tech News', "Jarred Sumner's four coding predictions for 2027", '2026-12-20', 'Lu en entier.')
AJOUTS = {
    'SC-146': {'signals': [S146, S146B], 'counterevidence': [C], 'sources': [RX, RS]},
    'SC-022': {'signals': [S22], 'counterevidence': [C], 'sources': [RX, RS]},
}
v.DATE = g.DATE = DATE
v.DOCS = DOCS
g.DATE_LONG = ('20 décembre 2026', '20 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-20'
g.PAR = "Claude (Anthropic), capture partagée par Clément le 20/12/2026, sources vérifiées, par PR"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (prédictions 2027 de Jarred Sumner et vérification de presse)'
g.RESUME = ("SC-146, SC-022 : prédictions de code pour 2027 de Jarred Sumner (avis), avec le fait publié du portage de Bun et la vérification "
            "de Sulat. Aucune probabilité changée.")
g.OBJET = "Prédictions de code pour 2027 de Jarred Sumner (19/12, avis) et vérification de Sulat (20/12)."

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.ICI = ICI
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
