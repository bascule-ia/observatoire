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

# Ce que la personne peut faire, chemin par chemin (idées, pas des faits) : (FR, EN) ; un profil peut avoir les siennes.
OPTIONS = {
 "SC-117": {"tous": (["Notez vos tâches d'une semaine et voyez lesquelles l'IA change déjà.", "Demandez une formation sur ces tâches-là, avant qu'elles changent."], ["Write down a week of your tasks and see which ones AI already changes.", "Ask for training on those tasks before they change."]),
   "dirigeant": (["Décrivez avec vos équipes ce que chaque poste devient.", "Payez la formation avant de changer les outils."], ["Work out with your teams what each job becomes.", "Fund training before changing the tools."]),
   "etudiant": (["Apprenez à vérifier et à décider, pas seulement à produire.", "Montrez un projet fait avec l'IA et relu par vous."], ["Learn to check and decide, not only to produce.", "Show a project built with AI and checked by you."])},
 "SC-112": {"tous": (["Aidez un jeune à obtenir un stage ou un premier projet réel : c'est là que l'entrée se joue.", "Demandez à votre employeur ou à vos élus combien de débutants sont encore recrutés."], ["Help a young person get an internship or a first real project: that is where entry is decided.", "Ask your employer or representatives how many beginners are still hired."]),
   "dirigeant": (["Gardez des postes de débutants, même si l'IA fait une partie de leur travail.", "Prévoyez qui les forme, et sur quoi."], ["Keep entry-level posts, even if AI does part of their work.", "Decide who trains them, and on what."]),
   "etudiant": (["Cherchez l'alternance ou le stage tôt : l'expérience réelle fera la différence.", "Présentez une réalisation concrète faite avec l'IA et vérifiée par vous."], ["Look for work-study or internships early: real experience will make the difference.", "Show something concrete you built with AI and checked yourself."]),
   "recherche": (["Visez aussi des métiers voisins moins exposés.", "Présentez une réalisation concrète plutôt qu'un diplôme seul."], ["Also aim at neighbouring jobs that are less exposed.", "Show concrete work, not only a diploma."])},
 "SC-011": {"tous": (["Listez ce que vous savez faire qui se vend hors de votre poste actuel.", "Demandez aux candidats ce qu'ils prévoient pour les revenus si l'emploi recule."], ["List what you can do that is worth paying for outside your current job.", "Ask candidates what they plan for incomes if jobs shrink."])},
 "SC-080": {"tous": (["Demandez à l'école si un tuteur IA est prévu, et comment ses effets seront mesurés.", "Essayez un tuteur avec l'enfant et regardez ce qu'il retient sans lui."], ["Ask the school whether an AI tutor is planned and how its effects will be measured.", "Try a tutor with the child and see what stays without it."])},
 "SC-128": {"tous": (["À la maison : d'abord chercher seul, ensuite demander à l'IA.", "Demandez à l'école sa règle sur l'IA pour les devoirs."], ["At home: try alone first, then ask the AI.", "Ask the school for its rule on AI and homework."])},
 "SC-149": {"tous": (["Regardez qui propose de partager les gains de l'IA, et comment, avant de voter.", "Au travail, mettez les gains de productivité dans la négociation."], ["Check who proposes to share AI gains, and how, before voting.", "At work, put productivity gains on the bargaining table."])},
 "SC-014": {"tous": (["Mesurez le temps que l'IA vous fait gagner et dites à quoi il devrait servir.", "Proposez l'essai d'une semaine plus courte dans votre équipe."], ["Measure the time AI saves you and say what it should be used for.", "Suggest a shorter-week trial in your team."])},
 "SC-147": {"tous": (["Faites le point sur ce qui, dans vos revenus, dépend d'un travail que l'IA peut faire.", "Demandez aux élus comment les gains seront répartis."], ["Check how much of your income depends on work AI can do.", "Ask representatives how the gains will be shared."])},
 "SC-150": {"tous": (["Protégez d'abord ce qui vous rend employable : un savoir-faire et un réseau.", "Soutenez les règles de partage et de concurrence que vous jugez justes."], ["Protect what keeps you employable first: a skill and a network.", "Back the sharing and competition rules you find fair."])},
 "SC-010": {"tous": (["Profitez du délai pour apprendre un outil à fond.", "Ne décidez pas d'une reconversion sur une seule annonce."], ["Use the time to learn one tool thoroughly.", "Do not change careers on the strength of a single announcement."])},
 "SC-008": {"tous": (["Essayez de confier à un agent une tâche longue, puis relisez tout.", "Décidez ce que vous ne voulez pas déléguer."], ["Try handing an agent a long task, then check all of it.", "Decide what you do not want to delegate."])},
 "SC-005": {"tous": (["Réservez une heure par mois pour suivre ce qui change vraiment.", "Demandez à vos élus des évaluations indépendantes des modèles les plus puissants."], ["Set aside an hour a month to follow what really changes.", "Ask representatives for independent evaluations of the most powerful models."])},
 "SC-130": {"tous": (["Répondez à une consultation ou allez à un débat local sur l'IA.", "Dites à vos élus quel usage vous voulez voir encadré."], ["Answer a consultation or attend a local debate on AI.", "Tell representatives which use you want regulated."])},
 "SC-078": {"tous": (["Avant de partager, remontez à la source.", "Convenez avec vos proches d'un mot de passe familial contre les fausses voix."], ["Before sharing, go back to the source.", "Agree a family password against fake voices."])},
 "SC-138": {"tous": (["Parlez de vos inquiétudes précises plutôt que de l'IA en général.", "Au travail, demandez à être associé avant l'arrivée d'un outil."], ["Talk about your specific worries rather than AI in general.", "At work, ask to be involved before a tool arrives."])},
 "SC-067": {"tous": (["Demandez ce qu'un outil déduit de vous (droit d'accès RGPD).", "En cas de doute, saisissez les élus du personnel ou la CNIL."], ["Ask what a tool infers about you (GDPR access right).", "If in doubt, contact staff representatives or the data protection authority."])},
 "SC-098": {"tous": (["Gardez une solution sans IA pour ce qui est vital chez vous.", "Demandez qui peut arrêter les agents utilisés au travail ou en mairie."], ["Keep a non-AI fallback for what is vital at home.", "Ask who can stop the agents used at work or at the town hall."])},
 "SC-069": {"tous": (["Demandez à vos parlementaires leur position sur les armes autonomes.", "Suivez les négociations à l'ONU sur ce sujet."], ["Ask your MPs where they stand on autonomous weapons.", "Follow the UN talks on the subject."])},
 "SC-051": {"tous": (["Regardez ce que vous pouvez faire tourner aux heures de soleil.", "Donnez votre avis sur les projets solaires et éoliens près de chez vous."], ["See what you can run during sunny hours.", "Have your say on solar and wind projects near you."])},
 "SC-055": {"tous": (["Utilisez le plus petit outil qui suffit.", "Informez-vous sur les projets de centres de données près de chez vous."], ["Use the smallest tool that does the job.", "Find out about data centre projects near you."])},
 "SC-086": {"tous": (["Vérifiez l'exposition de votre logement aux chaleurs et aux inondations.", "Demandez le plan d'adaptation de votre commune."], ["Check your home's exposure to heat and floods.", "Ask for your town's adaptation plan."])},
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
                            "who": liste(o["actors" + suf]), "url": ("/en" if en else "") + "/scenarios/" + sid.lower(),
                            "act": {r: v[k] for r, v in OPTIONS[sid].items()}})
        chapitres.append({"k": cle, "i": picto, "q": qen if en else qfr, "y": an, "o": options})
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
