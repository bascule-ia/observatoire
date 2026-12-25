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

# Idées d'action, chemin par chemin (propositions, pas des faits).
# « oui » : la personne veut ce chemin ; « non » : elle l'écarte. Un profil peut avoir ses propres idées (« oui.dirigeant »).
# « preparer » : chemin qu'on ne provoque pas soi-même ; les idées « oui » servent alors à s'y préparer.
OPTIONS = {
 "SC-117": {
  "oui": (["Notez vos tâches d'une semaine et voyez lesquelles l'IA change déjà.", "Demandez une formation sur ces tâches-là, avant qu'elles changent."], ["Write down a week of your tasks and see which ones AI already changes.", "Ask for training on those tasks before they change."]),
  "oui.dirigeant": (["Décrivez avec vos équipes ce que chaque poste devient.", "Payez la formation avant de changer les outils."], ["Work out with your teams what each job becomes.", "Fund training before changing the tools."]),
  "oui.etudiant": (["Apprenez à vérifier et à décider, pas seulement à produire.", "Montrez un projet fait avec l'IA et relu par vous."], ["Learn to check and decide, not only to produce.", "Show a project built with AI and checked by you."]),
  "oui.retraite": (["Transmettez à un plus jeune un savoir-faire qui ne s'écrit pas.", "Racontez comment votre métier avait déjà changé."], ["Pass on to someone younger a skill that is not written down.", "Tell how your job had already changed."]),
  "non": (["Listez ce que vous voulez continuer à faire vous-même, et pourquoi.", "Demandez à être consulté avant l'arrivée d'un outil, pas après."], ["List what you want to keep doing yourself, and why.", "Ask to be consulted before a tool arrives, not after."]),
  "non.dirigeant": (["Écrivez avec vos équipes ce qui reste fait par des personnes.", "N'installez un outil que là où l'équipe le demande."], ["Write down with your teams what stays done by people.", "Only bring in a tool where the team asks for it."])},
 "SC-112": {"preparer": True,
  "oui": (["Si un proche débute, aidez-le à entrer par l'expérience : stage, alternance, projet réel.", "Parlez-lui aussi des métiers voisins moins exposés."], ["If someone close to you is starting out, help them get in through experience: internship, work-study, real project.", "Tell them about neighbouring jobs that are less exposed too."]),
  "oui.dirigeant": (["Prévoyez qui remplacera vos experts dans dix ans, sans débutants formés.", "Ouvrez une autre porte : alternance, reconversion, projet court."], ["Plan who will replace your experts in ten years, with no trained beginners.", "Open another door: work-study, career change, short project."]),
  "oui.etudiant": (["Cherchez une entrée par l'expérience : stage, alternance, projet réel.", "Visez aussi des métiers voisins moins exposés."], ["Look for a way in through experience: internship, work-study, real project.", "Also aim at neighbouring jobs that are less exposed."]),
  "oui.recherche": (["Présentez une réalisation concrète plutôt qu'un diplôme seul.", "Visez aussi des métiers voisins moins exposés."], ["Show concrete work, not only a diploma.", "Also aim at neighbouring jobs that are less exposed."]),
  "non": (["Aidez un jeune à obtenir un stage ou un premier projet réel.", "Demandez aux entreprises et aux élus combien de débutants sont encore recrutés."], ["Help a young person get an internship or a first real project.", "Ask companies and representatives how many beginners are still hired."]),
  "non.dirigeant": (["Gardez des postes de débutants, même si l'IA fait une partie de leur travail.", "Prévoyez qui les forme, et sur quoi."], ["Keep entry-level posts, even if AI does part of their work.", "Decide who trains them, and on what."]),
  "non.etudiant": (["Cherchez l'alternance ou le stage tôt.", "Montrez une réalisation concrète, faite avec l'IA et vérifiée par vous."], ["Look for work-study or internships early.", "Show something concrete, built with AI and checked by you."])},
 "SC-011": {"preparer": True,
  "oui": (["Listez ce que vous savez faire hors d'un emploi salarié.", "Demandez aux candidats comment on vivrait avec moins d'emplois."], ["List what you can do outside paid employment.", "Ask candidates how people would live with fewer jobs."]),
  "non": (["Demandez que le temps gagné serve à former ou à réduire les horaires, pas à supprimer des postes.", "Demandez aux candidats leur plan si l'emploi recule."], ["Ask for time saved to go into training or shorter hours, not job cuts.", "Ask candidates for their plan if jobs shrink."])},
 "SC-080": {
  "oui": (["Demandez à l'école si un tuteur IA est prévu, et comment ses effets seront mesurés.", "Essayez-en un avec un enfant et regardez ce qu'il retient sans lui."], ["Ask the school whether an AI tutor is planned and how its effects will be measured.", "Try one with a child and see what stays without it."]),
  "non": (["Dites au conseil d'école ce qui doit rester entre un enseignant et l'élève.", "Demandez une preuve d'efficacité avant tout achat."], ["Tell the school board what must stay between teacher and pupil.", "Ask for proof that it works before anything is bought."])},
 "SC-128": {"preparer": True,
  "oui": (["Décidez ce qu'il faut encore savoir faire sans IA.", "Vérifiez de temps en temps, sans écran."], ["Decide what people still need to know without AI.", "Check now and then, without a screen."]),
  "non": (["À la maison : d'abord chercher seul, ensuite demander à l'IA.", "Demandez à l'école sa règle sur l'IA pour les devoirs."], ["At home: try alone first, then ask the AI.", "Ask the school for its rule on AI and homework."])},
 "SC-149": {
  "oui": (["Regardez qui propose de partager les gains de l'IA, et comment, avant de voter.", "Au travail, mettez les gains de productivité dans la négociation."], ["Check who proposes to share AI gains, and how, before voting.", "At work, put productivity gains on the bargaining table."]),
  "oui.dirigeant": (["Annoncez la part des gains qui revient aux équipes.", "Mesurez ces gains et publiez-les en interne."], ["State what share of the gains goes to your teams.", "Measure those gains and publish them internally."]),
  "non": (["Regardez qui défend une autre voie, et avec quels arguments, avant de voter.", "Dites ce que vous préférez : baisse d'impôts, investissement, salaires."], ["Check who argues for another way, and why, before voting.", "Say what you would rather have: lower taxes, investment, wages."])},
 "SC-014": {
  "oui": (["Mesurez le temps que l'IA fait gagner et dites à quoi il devrait servir.", "Proposez l'essai d'une semaine plus courte autour de vous."], ["Measure the time AI saves and say what it should be used for.", "Suggest a shorter-week trial around you."]),
  "non": (["Dites à quoi vous préférez que le temps gagné serve : salaire, qualité, formation.", "Demandez que la durée du travail reste négociée, entreprise par entreprise."], ["Say what you would rather use the time for: pay, quality, training.", "Ask for working time to stay negotiated, company by company."])},
 "SC-147": {"preparer": True,
  "oui": (["Regardez ce qui, dans vos revenus, dépend d'un travail que l'IA peut faire.", "Renseignez-vous sur l'intéressement ou l'actionnariat salarié."], ["Check how much of your income depends on work AI can do.", "Look into profit-sharing or employee share plans."]),
  "non": (["Demandez aux élus comment les gains de l'IA seront répartis.", "Mettez les gains de productivité dans la négociation, au travail."], ["Ask representatives how AI gains will be shared.", "Put productivity gains on the bargaining table at work."])},
 "SC-150": {"preparer": True,
  "oui": (["Protégez ce qui vous rend employable : un savoir-faire et un réseau.", "Réduisez ce qui dépend d'un seul revenu."], ["Protect what keeps you employable: a skill and a network.", "Rely less on a single income."]),
  "non": (["Soutenez les règles de partage et de concurrence que vous jugez justes.", "Choisissez, quand vous le pouvez, des outils ouverts ou locaux."], ["Back the sharing and competition rules you find fair.", "Choose open or local tools when you can."])},
 "SC-010": {"preparer": True,
  "oui": (["Profitez du délai pour apprendre un outil à fond.", "Ne décidez pas d'une reconversion sur une seule annonce."], ["Use the time to learn one tool thoroughly.", "Do not change careers on the strength of a single announcement."]),
  "non": (["Soutenez la recherche ouverte et les usages utiles, en santé ou en science.", "Partagez ce qui marche vraiment chez vous."], ["Support open research and useful applications, in health or science.", "Share what really works for you."])},
 "SC-008": {
  "oui": (["Confiez à un agent une tâche longue, puis relisez tout.", "Décidez d'avance ce qui demande votre accord."], ["Hand an agent a long task, then check all of it.", "Decide in advance what needs your approval."]),
  "non": (["Écrivez ce que vous ne déléguerez pas.", "Demandez qu'une personne reste responsable de chaque décision qui vous touche."], ["Write down what you will not delegate.", "Ask for a person to stay responsible for every decision that affects you."])},
 "SC-005": {"preparer": True,
  "oui": (["Réservez une heure par mois pour suivre ce qui change vraiment.", "Apprenez des principes plutôt qu'un outil précis."], ["Set aside an hour a month to follow what really changes.", "Learn principles rather than one specific tool."]),
  "non": (["Demandez à vos élus des évaluations indépendantes des modèles les plus puissants.", "Soutenez ceux qui demandent des limites communes entre laboratoires."], ["Ask representatives for independent evaluations of the most powerful models.", "Support those asking for common limits between labs."])},
 "SC-130": {
  "oui": (["Répondez à une consultation ou allez à un débat local sur l'IA.", "Dites à vos élus quel usage vous voulez voir encadré."], ["Answer a consultation or attend a local debate on AI.", "Tell representatives which use you want regulated."]),
  "non": (["Dites à vos élus quelles règles vous paraissent inutiles, et pourquoi.", "Proposez une autre voie : charte, label, choix des clients."], ["Tell representatives which rules seem useless to you, and why.", "Suggest another way: charter, label, customer choice."])},
 "SC-078": {"preparer": True,
  "oui": (["Choisissez trois sources que vous vérifiez vraiment.", "Convenez avec vos proches d'un mot de passe contre les fausses voix."], ["Pick three sources you really check.", "Agree a family password against fake voices."]),
  "non": (["Avant de partager, remontez à la source.", "Abonnez-vous à un média dont vous connaissez les méthodes."], ["Before sharing, go back to the source.", "Subscribe to a news outlet whose methods you know."])},
 "SC-138": {
  "oui": (["Dites précisément ce qui vous inquiète, et à qui de le régler.", "Rejoignez un collectif ou un débat près de chez vous."], ["Say exactly what worries you, and who should fix it.", "Join a group or a debate near you."]),
  "non": (["Parlez d'usages précis plutôt que de l'IA en général.", "Demandez que les personnes touchées soient associées dès le début."], ["Talk about specific uses rather than AI in general.", "Ask for the people affected to be involved from the start."])},
 "SC-067": {
  "oui": (["Demandez ce qu'un outil déduit de vous (droit d'accès RGPD).", "En cas de doute, saisissez les élus du personnel ou la CNIL."], ["Ask what a tool infers about you (GDPR access right).", "If in doubt, contact staff representatives or the data protection authority."]),
  "oui.dirigeant": (["Listez les outils qui notent ou surveillent des personnes.", "Arrêtez ceux que vous ne pourriez pas expliquer à vos équipes."], ["List the tools that score or watch people.", "Stop those you could not explain to your teams."]),
  "non": (["Préférez la prévention : demandez la liste des outils avant leur usage.", "Demandez des règles simples, connues de tous."], ["Prefer prevention: ask for the list of tools before they are used.", "Ask for simple rules everyone knows."])},
 "SC-098": {"preparer": True,
  "oui": (["Gardez une solution sans IA pour ce qui est vital chez vous.", "Sauvegardez vos documents importants hors ligne."], ["Keep a non-AI fallback for what is vital at home.", "Back up your important documents offline."]),
  "non": (["Demandez qui peut arrêter les agents utilisés au travail ou en mairie.", "Ne donnez à un agent que les accès dont il a besoin."], ["Ask who can stop the agents used at work or at the town hall.", "Give an agent only the access it needs."])},
 "SC-069": {"preparer": True,
  "oui": (["Suivez les négociations à l'ONU sur ce sujet.", "Demandez qui serait responsable en cas d'erreur."], ["Follow the UN talks on the subject.", "Ask who would be responsible for a mistake."]),
  "non": (["Demandez à vos parlementaires leur position sur les armes autonomes.", "Soutenez une organisation qui demande un traité."], ["Ask your MPs where they stand on autonomous weapons.", "Support an organisation calling for a treaty."])},
 "SC-051": {
  "oui": (["Regardez ce que vous pouvez faire tourner aux heures de soleil.", "Soutenez les projets solaires et éoliens que vous jugez bien placés."], ["See what you can run during sunny hours.", "Support the solar and wind projects you find well placed."]),
  "non": (["Participez aux enquêtes publiques sur les projets près de chez vous.", "Dites quelle autre énergie vous préférez, et où."], ["Take part in public inquiries on projects near you.", "Say which other energy you prefer, and where."])},
 "SC-055": {"preparer": True,
  "oui": (["Regardez ce que vous pouvez décaler hors des heures de pointe.", "Demandez qui est servi en premier quand le courant manque."], ["See what you can shift away from peak hours.", "Ask who is served first when power runs short."]),
  "non": (["Utilisez le plus petit outil qui suffit.", "Donnez votre avis sur les projets de centres de données près de chez vous."], ["Use the smallest tool that does the job.", "Have your say on data centre projects near you."])},
 "SC-086": {"preparer": True,
  "oui": (["Vérifiez l'exposition de votre logement aux chaleurs et aux inondations.", "Demandez le plan d'adaptation de votre commune."], ["Check your home's exposure to heat and floods.", "Ask for your town's adaptation plan."]),
  "non": (["Commencez par vos plus gros postes : chauffage, voiture, avion.", "Demandez à vos élus leurs objectifs chiffrés, et leurs résultats."], ["Start with your biggest items: heating, car, flights.", "Ask representatives for their targets in figures, and their results."])},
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
                            "prep": "preparer" in OPTIONS[sid],
                            "act": {r: v[k] for r, v in OPTIONS[sid].items() if r != "preparer"}})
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
