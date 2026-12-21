"""21/12/2026 : mannequins et agences face aux mannequins générés par IA (BFM Tech du 21/12/2026, d'après une enquête du Guardian du
19/12/2026 sur Asos), capture r/france partagée par Clément. Source lue : l'article de BFM (le Guardian n'est pas lisible depuis nos outils,
il est cité tel que BFM le rapporte). Versé comme signal documenté, avec les réserves des marques (complément plutôt que remplacement).
Même mécanique que veille-2026-12-20-captures-reddit. Idempotent. Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-mannequins-ia/integrer_mannequins.py --dossier <textes> [--ecrire]
  <textes> : bfm.txt (texte extrait de la page BFM Tech).
Puis : python3 -I echanges/entrants/veille-2026-12-21-mannequins-ia/pages_en.py
"""
import argparse, importlib.util, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-21'
UB = ('https://www.bfmtv.com/tech/intelligence-artificielle/extremement-inquiets-nerveux-pour-leur-futur-les-mannequins-et-leurs-agences-'
      'craignent-d-etre-bientot-remplaces-par-l-intelligence-artificielle_AV-202612210355.html')

DOCS = [
    dict(fichier='bfm.txt', url=UB, titre="« Extrêmement inquiets », « nerveux pour leur futur » : les mannequins et leurs agences craignent d'être bientôt remplacés par l'intelligence artificielle",
         auteurs='François Boyer', institutions='BFM Tech (BFM Business)', date_publication='2026-12-21',
         type="article de presse reprenant une enquête du Guardian (19/12/2026)", langue='français', perimetre_geographique='Royaume-Uni, Europe (mode en ligne)',
         methodologie=("Reprise d'une enquête du Guardian : témoignage d'un dirigeant d'agence, source interne chez Asos, test de cinq images "
                       "par un outil de détection d'IA (Reality Defender), réponse d'Asos ; exemples d'autres marques."),
         conclusions=("[constaté par le Guardian] Cinq images de mannequins d'Asos testées, toutes identifiées comme manipulées par l'IA, sans "
                      "mention pour le client. [source interne] Projet lancé depuis six mois pour réduire les coûts et produire plus ; essai "
                      "prévu de mannequins réels et générés montrés ensemble aux clients. [déclaré] Zalando : plus de 90 % de ses campagnes "
                      "au moins assistées par l'IA. [avis] Les agences voient un problème « envahissant », les mannequins « extrêmement nerveux »."),
         limites=("Article de reprise ; enquête primaire du Guardian non lue directement ; une seule source interne ; Asos, H&M et Zalando "
                  "parlent de complément, pas de remplacement ; aucun chiffre d'emplois perdus."),
         acteurs='', statut="acquis (article entier lu ; enquête du Guardian citée par BFM)",
         quanti=[dict(grandeur="Part des campagnes de Zalando au moins assistées par l'IA (déclaration de la marque)", valeur='plus de 90', unite='%',
                      territoire='Europe (Zalando)', periode='2026', nature='déclaré par la marque, rapporté par la presse',
                      passage="Plus de 90% de ses campagnes seraient, selon la marque, au moins assistées par l'intelligence artificielle")],
         passages=["Le Guardian a ainsi testé cinq images de mannequins sur un outil de détection d'IA créé par Reality Defender",
                   "toutes ont été identifiées comme ayant été manipulées par l'intelligence artificielle",
                   "sans avertir les consommateurs",
                   "Zalando reste prudente, affirmant que la technologie serait un complément plus qu'un remplacement pour ses équipes créatives"],
         scenarios=[('SC-117', 'nuance', "Dans la mode en ligne, l'IA remplace déjà une partie des photos de mannequins : pour ce métier, la transformation prend la forme d'un remplacement partiel."),
                    ('SC-078', 'documente', "Des images de mannequins générées par IA sont montrées aux clients sans le leur dire ; les agences réclament un étiquetage.")]),
]
SB = "BFM Tech, François Boyer (21/12/2026), d'après une enquête du Guardian (19/12/2026)"
S117 = ("2026-12-21 · Mode en ligne : selon une enquête du Guardian, Asos montre des mannequins générés par IA (cinq images testées, toutes "
        "détectées comme manipulées) dans un projet lancé pour réduire les coûts ; Zalando déclare plus de 90 % de campagnes au moins "
        "assistées par l'IA ; les agences décrivent des mannequins « extrêmement nerveux » pour leur avenir. — " + SB)
S78 = ("2026-12-21 · Des images de mannequins générées par IA sont montrées aux clients d'Asos sans qu'ils en soient avertis ; aucune loi "
       "britannique n'oblige à le signaler et les agences réclament un étiquetage. — " + SB)
C = ("2026-12-21 · Les marques présentent l'IA comme un complément : Asos dit associer photos réelles et générées et vérifier chaque image, "
     "Zalando et H&M parlent de complément plutôt que de remplacement ; aucun chiffre d'emplois perdus n'est publié. — " + SB)
src = lambda u, a, t, d, n: {'url': u, 'author': a, 'title': t, 'date': d, 'reading': 'secondaire', 'consulted': DATE, 'note': n}
RB = src(UB, 'François Boyer (BFM Tech)', "Les mannequins et leurs agences craignent d'être bientôt remplacés par l'intelligence artificielle", '2026-12-21',
         "Lu en entier. Reprend une enquête du Guardian (19/12/2026), non lue directement.")
AJOUTS = {
    'SC-117': {'signals': [S117], 'counterevidence': [C], 'sources': [RB]},
    'SC-078': {'signals': [S78], 'counterevidence': [C], 'sources': [RB]},
}
v.DATE = g.DATE = DATE
v.DOCS = DOCS
g.DATE_LONG = ('21 décembre 2026', '21 December 2026')
g.FAM = 'TRAVAIL-IA-2026-12-21'
g.PAR = "Claude (Anthropic), capture partagée par Clément le 21/12/2026, source vérifiée, par PR"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (mannequins générés par IA dans la mode en ligne)'
g.RESUME = "SC-117, SC-078 : mannequins générés par IA chez Asos (enquête du Guardian reprise par BFM), Zalando, réserves des marques. Aucune probabilité changée."
g.OBJET = "Mannequins générés par IA dans la mode en ligne (BFM Tech du 21/12, d'après le Guardian du 19/12)."

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.ICI = ICI
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
