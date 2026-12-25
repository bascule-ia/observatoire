#!/usr/bin/env python3
"""Construit « Votre histoire » (dist/histoire.html et dist/en/histoire.html).

Le choix et les phrases des chemins sont ici ; les chances, l'événement, les motifs et les
leviers viennent de referentiel/scenarios-top100.json. À relancer après un changement d'estimation.
"""
import json, re
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]

# Chapitre : (clé, pictogramme, question FR, question EN, année, chemins)
# Chemin : (scénario, pictogramme, nom court FR, EN, « pour vous » FR, EN)
CHAPITRES = [
 ("travail", "💼", "Votre travail", "Your work", 2030, [
  ("SC-117", "🔄", "Il se transforme", "It changes", "Votre métier reste, mais une partie de vos tâches change : vous vérifiez et décidez plus, vous produisez moins à la main.", "Your job stays, but part of it changes: you check and decide more, and produce less by hand."),
  ("SC-112", "🚪", "L'entrée se ferme", "Entry closes", "Vous, ou un jeune proche, auriez bien plus de mal à décrocher un premier poste de bureau.", "You, or a young person close to you, would find a first office job much harder to get."),
  ("SC-011", "📉", "L'emploi recule", "Jobs shrink", "Retrouver un emploi salarié serait nettement plus difficile, pour vous comme autour de vous.", "Finding paid work again would be far harder, for you and those around you."),
 ]),
 ("ecole", "🎓", "L'école", "School", 2030, [
  ("SC-080", "🧑‍🏫", "Un tuteur pour chacun", "A tutor for all", "Vos enfants, ou ceux de vos proches, pourraient avoir un tuteur IA fait pour apprendre.", "Your children, or those close to you, could have an AI tutor built for learning."),
  ("SC-128", "🙈", "On apprend moins", "Less learning", "Les devoirs seraient rendus, mais sans que l'élève ait vraiment appris.", "Homework would get handed in without the pupil really learning."),
 ]),
 ("partage", "💶", "Votre argent", "Your money", 2035, [
  ("SC-149", "🤲", "Les gains partagés", "Gains shared", "Une partie de la richesse créée par l'IA vous reviendrait.", "Part of the wealth AI creates would come back to you."),
  ("SC-014", "⏳", "La semaine de 32 h", "32-hour week", "Vous travailleriez moins, avec du temps en plus chaque semaine.", "You would work less and gain time every week."),
  ("SC-147", "📊", "Plus concentré", "More concentrated", "Votre revenu monterait un peu, et les plus riches garderaient l'essentiel.", "Your income would rise a little, and the richest would keep most."),
  ("SC-150", "🏔️", "Deux mondes", "Two worlds", "Votre revenu stagnerait ou baisserait pendant qu'une minorité s'envole.", "Your income would stall or fall while a few soar."),
 ]),
 ("machines", "🤖", "Les machines", "The machines", 2030, [
  ("SC-010", "🐢", "Ça ralentit", "Slowdown", "Vous auriez plus de temps pour vous adapter.", "You would have more time to adapt."),
  ("SC-008", "🧰", "L'agent collègue", "Agent colleague", "Vous pourriez confier à un agent des missions qui prennent aujourd'hui un mois.", "You could hand an agent jobs that take a month today."),
  ("SC-005", "🚀", "Ça s'emballe", "Takeoff", "Les outils changeraient si vite que ce que vous apprenez se périmerait en quelques mois.", "Tools would change so fast that what you learn would date within months."),
 ]),
 ("societe", "🗞️", "La confiance", "Trust", 2030, [
  ("SC-130", "🗳️", "On choisit ensemble", "We choose", "Vous auriez votre mot à dire sur les usages de l'IA.", "You would have a say on how AI is used."),
  ("SC-078", "🌫️", "Plus rien n'est sûr", "Nothing is sure", "Vous auriez de plus en plus de mal à savoir quoi croire.", "You would find it harder and harder to know what to believe."),
  ("SC-138", "✊", "La défiance monte", "Distrust grows", "Autour de vous, l'IA deviendrait un sujet de colère ou de peur.", "Around you, AI would become a source of anger or fear."),
 ]),
 ("pouvoir", "🛡️", "Vos libertés", "Your freedoms", 2030, [
  ("SC-067", "⚖️", "Abus sanctionnés", "Abuse punished", "Si l'on vous surveillait illégalement avec l'IA, des sanctions réelles existeraient.", "If you were watched illegally with AI, real penalties would exist."),
  ("SC-098", "🔓", "L'IA échappe", "AI slips away", "Un service dont vous dépendez pourrait être touché par une IA que personne n'arrête tout de suite.", "A service you rely on could be hit by an AI nobody can stop at once."),
  ("SC-069", "🎯", "Armes autonomes", "Autonomous arms", "Des machines décideraient de vies humaines dans des guerres menées aussi en votre nom.", "Machines would decide over human lives in wars fought partly in your name."),
 ]),
 ("planete", "🌍", "La planète", "The planet", 2030, [
  ("SC-051", "☀️", "Soleil et vent", "Sun and wind", "Plus de la moitié du courant, dans le monde, viendrait du soleil et du vent.", "More than half of the world's power would come from sun and wind."),
  ("SC-055", "🔌", "Courant rationné", "Power runs short", "L'électricité deviendrait un sujet d'arbitrage, y compris près de chez vous.", "Electricity would become a trade-off, including near you."),
  ("SC-086", "🌡️", "Point de non-retour", "Tipping point", "Vous vivriez avec un basculement du climat qui ne se répare pas.", "You would live with a climate shift that cannot be undone."),
 ]),
]

ROLES = [("salarie", "🧑‍💻", "Salarié", "Employee"), ("independant", "🧭", "Indépendant", "Self-employed"), ("dirigeant", "🏢", "Dirigeant", "Leader"),
         ("public", "🏛️", "Élu ou agent public", "Public sector"), ("etudiant", "🎒", "Étudiant", "Student"), ("recherche", "🔎", "En recherche", "Job seeker"),
         ("retraite", "🌿", "Retraité", "Retired")]

# Options proposées (idées, pas des faits) : chapitre -> profil -> (FR, EN) ; « tous » sert de repli.
OPTIONS = {
 "travail": {
  "tous": (["Notez vos tâches d'une semaine et essayez l'IA sur une seule.", "Demandez quels usages sont prévus là où vous travaillez, et quelle formation."], ["Write down a week of your tasks and try AI on just one.", "Ask which uses are planned where you work, and what training."]),
  "independant": (["Repérez ce qu'un client pourrait bientôt faire sans vous.", "Vendez le résultat et la relecture, pas seulement les heures."], ["Spot what a client could soon do without you.", "Sell outcomes and checking, not only hours."]),
  "dirigeant": (["Décidez avec les équipes ce qu'on fait du temps gagné.", "Gardez des postes de débutants et formez-les."], ["Decide with your teams what to do with the time saved.", "Keep entry-level posts and train the people in them."]),
  "public": (["Demandez des chiffres d'embauche des jeunes sur votre territoire.", "Financez la formation avant les suppressions de postes."], ["Ask for youth hiring figures in your area.", "Fund training before posts are cut."]),
  "etudiant": (["Choisissez des stages où l'on apprend à décider, pas seulement à produire.", "Montrez un projet réel fait avec l'IA et vérifié par vous."], ["Pick internships where you learn to decide, not only to produce.", "Show a real project built with AI and checked by you."]),
  "retraite": (["Transmettez à un jeune un savoir-faire qui ne s'écrit pas.", "Interrogez vos élus sur l'emploi des débutants."], ["Pass on to a young person a skill that is not written down.", "Ask your representatives about entry-level jobs."]),
 },
 "ecole": {"tous": (["Demandez à l'école sa règle sur l'IA pour les devoirs.", "À la maison : d'abord chercher seul, ensuite demander à l'IA."], ["Ask the school for its rule on AI and homework.", "At home: try alone first, then ask the AI."]),
  "public": (["Testez un tuteur fait pour apprendre, avec une évaluation publique.", "Formez les enseignants avant d'équiper les élèves."], ["Trial a tutor built for learning, with a public evaluation.", "Train teachers before equipping pupils."])},
 "partage": {"tous": (["Suivez qui propose quoi sur le partage des gains, et votez en le sachant.", "Au travail, mettez le temps et la valeur gagnés dans la négociation."], ["Follow who proposes what on sharing the gains, and vote knowing it.", "At work, put the time and value gained on the bargaining table."]),
  "dirigeant": (["Annoncez la part des gains qui revient aux équipes.", "Testez une semaine raccourcie sur une équipe."], ["State what share of the gains goes to your teams.", "Trial a shorter week in one team."])},
 "machines": {"tous": (["Réservez une heure par mois pour essayer le meilleur outil du moment.", "Gardez la main sur ce que vous ne voulez pas déléguer."], ["Set aside an hour a month to try the best current tool.", "Keep hold of what you do not want to delegate."]),
  "public": (["Exigez des évaluations indépendantes avant déploiement.", "Prévoyez un plan si les capacités avancent plus vite qu'attendu."], ["Require independent evaluations before deployment.", "Plan for capabilities moving faster than expected."])},
 "societe": {"tous": (["Avant de partager, remontez à la source.", "Allez à un débat local ou répondez à une consultation sur l'IA."], ["Before sharing, go back to the source.", "Attend a local debate or answer a consultation on AI."]),
  "dirigeant": (["Dites clairement quand une IA parle à vos clients.", "Écrivez avec les équipes les usages autorisés et interdits."], ["Say clearly when an AI is talking to your customers.", "Write with your teams which uses are allowed and which are not."])},
 "pouvoir": {"tous": (["Demandez à votre employeur ou à un service ce qu'il déduit de vous (droit d'accès RGPD).", "Interrogez vos élus sur les armes autonomes et la surveillance."], ["Ask your employer or a service what it infers about you (GDPR access right).", "Ask your representatives about autonomous weapons and surveillance."]),
  "dirigeant": (["Inventoriez les outils qui notent ou surveillent des personnes.", "Gardez un arrêt manuel et un responsable nommé pour chaque agent."], ["List the tools that score or watch people.", "Keep a manual stop and a named owner for every agent."])},
 "planete": {"tous": (["Utilisez le plus petit outil qui suffit.", "Informez-vous sur les projets de centres de données près de chez vous et donnez votre avis."], ["Use the smallest tool that does the job.", "Find out about data centre projects near you and have your say."]),
  "public": (["Conditionnez les raccordements à l'énergie et à l'eau réellement disponibles.", "Publiez la consommation des centres de données du territoire."], ["Make grid connections depend on the energy and water actually available.", "Publish the consumption of data centres in your area."])},
}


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
    suf, k = ("_en", 1) if en else ("", 0)
    chapitres = []
    for cle, picto, qfr, qen, an, chemins in CHAPITRES:
        options = []
        for sid, ic, tfr, ten, pfr, pen in chemins:
            o = ref[sid]["observatory_estimate"]
            h = {a[:4]: v for a, v in o["event_by_horizon"].items()}
            assert str(an) in h, (sid, an)
            options.append({"id": sid, "i": ic, "t": ten if en else tfr, "vous": pen if en else pfr,
                            "p": h[str(an)], "h": h, "ev": o["event" + suf], "why": sans_amorce(o["why" + suf]),
                            "up": sans_amorce(o["raise_if" + suf]), "down": sans_amorce(o["lower_if" + suf]),
                            "who": liste(o["actors" + suf]), "url": ("/en" if en else "") + "/scenarios/" + sid.lower()})
        chapitres.append({"k": cle, "i": picto, "q": qen if en else qfr, "y": an, "o": options,
                          "act": {r: v[k] for r, v in OPTIONS[cle].items()}})
    roles = [{"k": r, "i": i, "t": e if en else f} for r, i, f, e in ROLES]
    return {"c": chapitres, "r": roles, "m": "/data/metiers-en.json" if en else "/data/metiers.json"}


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
