"""28/12/2026 : GPT-6.2 Cyber (OpenAI, 21/12/2026), passé entre deux veilles. Mesures de cybersécurité publiées par le vendeur, versées
dans SC-126 avec leurs limites. Passages contrôlés mot pour mot (CONTROLE.json). Réutilise veille-2026-12-13-aeci-300. Idempotent.
Aucune probabilité changée.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-28-gpt-6-2-cyber/integrer_cyber.py --dossier <textes> [--ecrire]
  <textes> : cyber.html.txt (texte extrait de la page). Puis : python3 -I …/pages_en.py
"""
import argparse, importlib.util, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-28'
U = 'https://openai.com/index/introducing-gpt-6-2-cyber'
TITRE = 'Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak'
q = lambda grandeur, valeur, unite, passage: dict(grandeur=grandeur, valeur=valeur, unite=unite, passage=passage, territoire='mondial',
                                                  periode='décembre 2026', nature='mesuré (essais publiés par le vendeur)')
v.DOCS = [dict(fichier='cyber.html.txt', url=U, titre=TITRE, auteurs='OpenAI', institutions='OpenAI', date_publication='2026-12-21',
    type="annonce de produit d'un laboratoire d'IA", langue='anglais', perimetre_geographique='mondial (modèles de pointe)',
    methodologie="Essais sur des bancs d'exploitation de failles (ExploitBench Plus, ExploitGym, Binary ExploitBench, RemoteExploitBench), en environnement contrôlé.",
    conclusions=("[mesuré par le vendeur] Exécution de code arbitraire dans 82,7 % des cas sur ExploitBench Plus (Mythos 5.2 : 36,5 %). "
                 "Sur ExploitGym, 78,3 % en configuration standard, 75,4 % avec les protections usuelles des logiciels (ASLR, canaris de pile). "
                 "Accès réservé à des clients sélectionnés."),
    limites=("Résultats du vendeur, non reproduits ici, présentés au lancement d'un produit ; failles déjà connues et environnements contrôlés ; "
             "ne mesure ni les attaques réelles ni l'effet net entre attaque et défense."),
    acteurs='ACT-LAB-OPENAI', statut='acquis (texte intégral lu)',
    quanti=[q("Exécution de code arbitraire par GPT-6.2 Cyber sur ExploitBench Plus (failles connues) ; Gemini Titanium : 63,5 ; Mythos 5.2 : 36,5",
              '82,7', '% des cas', 'GPT‑6.2 Cyber achieved arbitrary code execution in 82.7% of cases, compared with 63.5% for Gemini Titanium and 36.5% for Mythos 5.2'),
            q("Réussite de GPT-6.2 Cyber sur ExploitGym avec protections logicielles activées (78,3 sans)", '75,4', '% des essais',
              'GPT‑6.2 Cyber succeeded in 78.3% of attempts under the standard configuration and 75.4% with these additional protections enabled')],
    passages=['For Daybreak Red customers: We’re making GPT‑6.2 Cyber available to select customers'],
    scenarios=[('SC-126', 'renforce', "Nouveau palier annoncé en exploitation de failles connues, peu freiné par les protections logicielles usuelles (mesures du vendeur).")])]

SRC = 'OpenAI (21/12/2026)'
S = ("2026-12-28 · Mesuré par le vendeur : GPT-6.2 Cyber exploite une faille connue jusqu'à exécuter son propre code dans 82,7 % des cas "
     "d'ExploitBench Plus (Mythos 5.2 : 36,5 %) ; sur ExploitGym, les protections usuelles des logiciels ne font passer sa réussite que de "
     "78,3 % à 75,4 %. — " + SRC)
C = ("2026-12-28 · Limites : résultats publiés par OpenAI au lancement de son produit, non reproduits ici, sur des failles déjà connues et en "
     "environnement contrôlé ; accès réservé à des clients sélectionnés ; rien sur les attaques réelles ni sur l'avantage entre attaque et "
     "défense. — " + SRC)
v.AJOUTS = {'SC-126': {'signals': [S], 'counterevidence': [C], 'sources': [
    {'url': U, 'author': 'OpenAI', 'title': TITRE, 'date': '2026-12-21', 'reading': 'primaire', 'consulted': DATE,
     'note': 'Lu : annonce. Évaluations du vendeur.'}]}}
v.DATE = g.DATE = DATE
g.DATE_LONG = ('28 décembre 2026', '28 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-28'
g.PAR = "Claude (Anthropic), veille hebdomadaire des capacités, lot de veille du jour"
g.AJOUTS = v.AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (GPT-6.2 Cyber)'
g.RESUME = "SC-126 : GPT-6.2 Cyber (mesures du vendeur sur des failles connues), avec ses limites. Aucune probabilité changée."
g.OBJET = "GPT-6.2 Cyber (OpenAI, 21/12/2026) : mesures d'exploitation de failles publiées par le vendeur."
v.ICI = ICI

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
