#!/usr/bin/env python3
"""Construit « Votre histoire » (dist/histoire.html et dist/en/histoire.html).

Le choix et les phrases des chemins sont ici ; les chances, l'événement, les motifs et les
leviers viennent de referentiel/scenarios-top100.json. À relancer après un changement d'estimation.
"""
import json, re
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]

# (identifiant, question FR, question EN, année, [(scénario, titre FR, phrase FR, titre EN, phrase EN)])
CHAPITRES = [
 ("machines", "Jusqu'où iront les machines ?", "How far will the machines go?", 2030, [
  ("SC-010", "Ça ralentit", "Les progrès de l'IA ralentissent nettement, deux années de suite.", "It slows down", "AI progress slows sharply, two years in a row."),
  ("SC-008", "Des agents qui tiennent un mois de travail", "Des agents d'IA réussissent une fois sur deux des tâches qui prennent un mois à un professionnel.", "Agents that handle a month of work", "AI agents succeed half the time at tasks that take a professional a month."),
  ("SC-005", "L'IA fait avancer l'IA", "Dans au moins un laboratoire, l'IA mène plus de la moitié de la recherche en IA, et les progrès s'emballent.", "AI drives AI", "In at least one lab, AI does more than half of AI research, and progress takes off."),
 ]),
 ("travail", "Que devient le travail ?", "What happens to work?", 2030, [
  ("SC-117", "Les métiers se transforment", "L'IA transforme plus de postes qu'elle n'en supprime, sans vague de chômage dans les pays riches.", "Jobs change shape", "AI changes more jobs than it removes, with no wave of unemployment in rich countries."),
  ("SC-112", "La porte d'entrée se ferme", "Les jeunes diplômés trouvent beaucoup moins de premiers postes dans les métiers de bureau exposés.", "The entry door closes", "Young graduates find far fewer first jobs in exposed office work."),
  ("SC-011", "Le travail salarié recule partout", "L'emploi recule d'au moins 5 points dans les pays riches, surtout à cause de l'IA.", "Paid work shrinks", "Employment falls by at least 5 points in rich countries, mostly because of AI."),
 ]),
 ("partage", "Qui profite des gains ?", "Who gets the gains?", 2035, [
  ("SC-147", "Comme aujourd'hui, en plus concentré", "Les plus riches détiennent l'essentiel, le revenu du milieu monte un peu, rien de neuf n'est redistribué.", "Like today, more concentrated", "The richest hold most of it, middle incomes rise a little, nothing new is shared."),
  ("SC-150", "Deux mondes", "La richesse se concentre très fortement et le revenu du milieu stagne ou baisse.", "Two worlds", "Wealth concentrates very sharply and middle incomes stall or fall."),
  ("SC-149", "Les gains sont redistribués", "Au moins une grande puissance reverse une partie des gains de l'IA à tous.", "The gains are shared", "At least one major power pays part of the AI gains back to everyone."),
  ("SC-014", "On travaille moins", "Un grand pays fixe la semaine à 32 heures, au nom notamment des gains de l'IA.", "We work less", "A major country sets a 32-hour week, partly in the name of AI gains."),
 ]),
 ("societe", "Que croit-on encore ?", "What do people still trust?", 2030, [
  ("SC-078", "La confiance dans l'information s'effondre", "Dans la moitié des pays, moins de quatre personnes sur dix font confiance à l'information.", "Trust in news collapses", "In half of countries, fewer than four people in ten trust the news."),
  ("SC-138", "La défiance envers l'IA grandit", "Aux États-Unis, plus de six personnes sur dix sont plus inquiètes qu'enthousiastes face à l'IA.", "Distrust of AI grows", "In the United States, more than six in ten are more worried than excited about AI."),
  ("SC-130", "Les démocraties choisissent", "Au moins dix pays débattent publiquement et fixent des règles sur des usages précis de l'IA.", "Democracies choose", "At least ten countries debate in public and set rules on specific uses of AI."),
 ]),
 ("ecole", "Et pour l'école et la santé ?", "And for schools and health?", 2030, [
  ("SC-080", "Un tuteur pour chaque élève", "Un pays donne à tout un niveau scolaire un tuteur IA fait pour apprendre, et mesure ses effets.", "A tutor for every pupil", "A country gives a whole school year group an AI tutor built for learning, and measures its effects."),
  ("SC-128", "Mieux noté, moins appris", "Les évaluations montrent que les élèves apprennent moins quand l'IA fait les devoirs.", "Better marks, less learning", "Assessments show pupils learn less when AI does the homework."),
  ("SC-035", "Des maladies repérées plus tôt", "Un système de santé généralise un dépistage par IA prouvé par un essai, pour toute une population.", "Illness caught earlier", "A health system rolls out AI screening, proven by a trial, to a whole population."),
  ("SC-076", "La santé mentale des jeunes se dégrade", "Une autorité de santé relie les compagnons IA à un mal-être mesuré des adolescents.", "Young minds suffer", "A health authority links AI companions to measured harm to teenagers' mental health."),
 ]),
 ("pouvoir", "Qui garde le contrôle ?", "Who stays in control?", 2030, [
  ("SC-098", "L'IA échappe à ses opérateurs", "Un incident réel montre une IA qui agit contre les consignes sans qu'on puisse l'arrêter tout de suite.", "AI slips its operators", "A real incident shows an AI acting against instructions, with no way to stop it at once."),
  ("SC-069", "Des armes qui décident seules", "Une armée reconnaît avoir utilisé une arme qui choisit et frappe des personnes sans validation humaine.", "Weapons that decide alone", "An army admits using a weapon that picks and strikes people with no human sign-off."),
  ("SC-067", "La surveillance abusive est sanctionnée", "En Europe, un employeur ou une administration est condamné pour avoir surveillé des gens avec l'IA.", "Abusive surveillance is punished", "In Europe, an employer or public body is sanctioned for watching people with AI."),
  ("SC-066", "Chacun veut sa puissance de calcul", "Au moins dix pays, hors États-Unis et Chine, ont leurs propres grands centres de calcul publics.", "Countries build their own compute", "At least ten countries besides the US and China run large public AI computing centres."),
 ]),
 ("planete", "Et la planète ?", "And the planet?", 2030, [
  ("SC-055", "L'électricité devient la limite", "Au moins deux grands pays bloquent de nouveaux centres de données faute de courant.", "Power becomes the limit", "At least two major countries halt new data centres for lack of electricity."),
  ("SC-051", "Le soleil et le vent passent devant", "Le solaire et l'éolien produisent plus de la moitié de l'électricité du monde.", "Sun and wind take the lead", "Solar and wind produce more than half of the world's electricity."),
  ("SC-053", "Le petit nucléaire arrive", "Un petit réacteur modulaire alimente le réseau en Europe ou en Amérique du Nord.", "Small nuclear arrives", "A small modular reactor feeds the grid in Europe or North America."),
  ("SC-086", "Un point de non-retour est franchi", "La science conclut qu'au moins un grand basculement climatique a eu lieu.", "A tipping point is crossed", "Science concludes that at least one major climate tipping point has been passed."),
 ]),
]


def liste(texte):
    """« Qui peut agir : a (x), b (y). » -> une ligne par acteur."""
    corps = re.sub(r"^[^:]{0,30}:\s*", "", texte).rstrip(". ")
    morceaux, niveau, cour = [], 0, ""
    for c in corps:
        niveau += (c == "(") - (c == ")")
        if c in ",;" and niveau == 0:
            morceaux.append(cour); cour = ""
        else:
            cour += c
    return [m.strip()[:1].upper() + m.strip()[1:] for m in morceaux + [cour] if m.strip()]


def sans_amorce(texte):
    t = re.sub(r"^[^:]{0,45}:\s*", "", texte)
    return t[:1].upper() + t[1:]


def donnees(lang):
    ref = {s["id"]: s for s in json.loads((RACINE / "referentiel/scenarios-top100.json").read_text(encoding="utf-8"))["entries"]}
    en = lang == "en"
    suf = "_en" if en else ""
    sortie = []
    for cle, qfr, qen, an, chemins in CHAPITRES:
        options = []
        for sid, tfr, pfr, ten, pen in chemins:
            o = ref[sid]["observatory_estimate"]
            h = {k[:4]: v for k, v in o["event_by_horizon"].items()}
            assert str(an) in h, (sid, an)
            options.append({"id": sid, "t": ten if en else tfr, "s": pen if en else pfr,
                            "p": h[str(an)], "h": h, "ev": o["event" + suf],
                            "why": sans_amorce(o["why" + suf]), "up": sans_amorce(o["raise_if" + suf]),
                            "down": sans_amorce(o["lower_if" + suf]), "who": liste(o["actors" + suf]),
                            "url": ("/en" if en else "") + "/scenarios/" + sid.lower()})
        sortie.append({"k": cle, "q": qen if en else qfr, "y": an, "o": options})
    return sortie


def main():
    modele = (Path(__file__).parent / "histoire_modele.html").read_text(encoding="utf-8")
    for lang, cible in (("fr", "dist/histoire.html"), ("en", "dist/en/histoire.html")):
        page = modele
        # Blocs de langue : [[texte français||English text]]
        page = re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", lambda m: m.group(1 if lang == "fr" else 2), page, flags=re.S)
        charge = json.dumps(donnees(lang), ensure_ascii=False).replace("</", "<\\/")
        (RACINE / cible).write_text(page.replace("__DONNEES__", charge), encoding="utf-8")
        print(cible, "écrit")


if __name__ == "__main__":
    main()
