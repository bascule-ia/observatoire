"""Lot 5 du rattrapage du chemin complet (règle de Clément du 17/12/2026) : probabilité de l'observatoire pour l'événement proposé de chacun
des 29 scénarios des dossiers du 12/12 (SC-152 à SC-180). Jugement de Claude, révisable ; les champs d'origine (probability: null, méthode GPT)
restent inchangés, l'estimation va dans `observatory_estimate`. Pose une ligne FR dans chaque fiche, ajoute sa traduction à
traductions-en.json puis relance pages_en.py pour la page anglaise. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/rattrapage-2026-12-21-dossiers-proba/estimer_dossiers.py"""
import html, json, os, re, subprocess, sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '../../..'))
R = RACINE + '/dist/'
EN_DIR = RACINE + '/echanges/entrants/rattrapage-2026-12-21-dossiers-en/'
DATE = '2026-12-21'
FICHIERS = {'scenarios-frontieres-2026-12-12.json': 'frontieres-technologiques', 'scenarios-opacite-humaine-2026-12-12.json': 'opacite-humaine'}

# scénario : (probabilité que l'événement proposé se réalise à son échéance, pourquoi FR, pourquoi EN)
P = {
 'SC-152': (.55, "des robots pilotés par des modèles généralistes sont déjà testés en usine et en entrepôt ; publier erreurs et coût par heure reste rare.", "robots driven by general models are already tested in factories and warehouses; publishing errors and cost per hour is still rare."),
 'SC-153': (.35, "les laboratoires autonomes progressent, mais la comparaison publiée à une référence humaine, coût et délai compris, est exigeante.", "autonomous labs are progressing, but a published comparison with a human baseline, including cost and time, is demanding."),
 'SC-154': (.40, "les nez électroniques existent en contrôle qualité ; trois déploiements publiant erreurs et maintenance demandent un effort de transparence peu courant.", "electronic noses exist in quality control; three deployments publishing errors and maintenance require uncommon transparency."),
 'SC-155': (.15, "une indication autorisée plus un bénéfice clinique prouvé en essai prospectif multicentrique, en sept ans, est un chemin réglementaire long.", "an authorised indication plus clinical benefit proven in a prospective multicentre trial, within seven years, is a long regulatory path."),
 'SC-156': (.20, "les biocapteurs hormonaux continus sont au stade de la recherche ; une validation multihormonale indépendante et autorisée est lointaine.", "continuous hormonal biosensors are at the research stage; independent and authorised multi-hormone validation is distant."),
 'SC-157': (.25, "la biométrie olfactive reste expérimentale ; il faut à la fois une étude multisite et un texte sur la collecte chimique personnelle.", "olfactory biometrics remains experimental; it needs both a multisite study and a text on personal chemical collection."),
 'SC-158': (.35, "l'ADN environnemental humain inquiète déjà les chercheurs ; un protocole ou une décision explicite d'ici 2035 est plausible sans être acquis.", "human environmental DNA already worries researchers; an explicit protocol or decision by 2035 is plausible but not certain."),
 'SC-159': (.45, "la norme Wi-Fi de détection (IEEE 802.11bf) est publiée et des produits arrivent ; trois évaluations indépendantes en occupation réelle restent à faire.", "the Wi-Fi sensing standard (IEEE 802.11bf) is published and products are arriving; three independent evaluations in real occupancy remain to be done."),
 'SC-160': (.30, "les biomarqueurs vocaux ont des résultats prometteurs mais peu de validations externes ; une indication autorisée d'ici 2033 reste incertaine.", "voice biomarkers have promising results but few external validations; an authorised indication by 2033 remains uncertain."),
 'SC-161': (.50, "les dispositifs portables continus se multiplient et des essais sont en cours ; prouver un bénéfice clinique est plus dur que prouver une mesure.", "continuous wearable devices are multiplying and trials are under way; proving clinical benefit is harder than proving measurement."),
 'SC-162': (.35, "les assistants de santé multimodaux arrivent chez les grands fabricants de montres ; une validation publique par usage, avec désactivation et contrôle des accès, est plus rare.", "multimodal health assistants are arriving from the big watch makers; public validation by use, with deactivation and access control, is rarer."),
 'SC-163': (.35, "les capteurs collaboratifs existent par fabricant ; publier des gains entre fabricants différents suppose des normes d'échange encore jeunes.", "collaborative sensors exist per manufacturer; publishing gains across different manufacturers requires exchange standards that are still young."),
 'SC-164': (.40, "les interfaces de parole silencieuse progressent (implants, capteurs musculaires) ; la publication du débit et de la fatigue en usage réel est attendue des essais en cours.", "silent speech interfaces are progressing (implants, muscle sensors); publication of throughput and fatigue in real use is expected from ongoing trials."),
 'SC-165': (.25, "le calcul sur organoïdes reste un sujet de laboratoire ; une réplication indépendante avec coût énergétique complet est un seuil élevé, même en 2040.", "organoid computing remains a lab topic; independent replication with full energy cost is a high bar, even by 2040."),
 'SC-166': (.60, "un premier traitement d'édition génétique fait pour un seul patient a réussi en 2025 et les agences préparent un cadre ; un programme multi-patients d'ici 2035 est probable.", "a first gene-editing treatment made for a single patient succeeded in 2025 and agencies are preparing a framework; a multi-patient programme by 2035 is likely."),
 'SC-167': (.40, "les cellules programmées (CAR-T et suivantes) sont déjà autorisées ; une thérapie vivante « programmable » au sens strict avec essai comparatif reste moins mûre.", "programmed cells (CAR-T and successors) are already approved; a strictly 'programmable' living therapy with a comparative trial is less mature."),
 'SC-168': (.45, "des puces analogiques et de calcul en mémoire sont commercialisées ; deux comparaisons indépendantes à qualité égale demandent des bancs d'essai neutres.", "analogue and in-memory computing chips are on sale; two independent comparisons at equal quality require neutral benchmarks."),
 'SC-169': (.35, "les batteries structurelles avancent en aéronautique et automobile ; une certification structurelle demande des années d'essais.", "structural batteries are progressing in aerospace and automotive; structural certification takes years of testing."),
 'SC-170': (.60, "les revêtements et matériaux de refroidissement passif sont commercialisés et étudiés dans plusieurs climats ; les études sur la durée de vie suivront.", "passive cooling coatings and materials are on sale and studied in several climates; lifetime studies will follow."),
 'SC-171': (.55, "la recharge bidirectionnelle se déploie (Europe, Japon, Californie) ; publier la flexibilité réellement livrée et la dégradation des batteries est en cours chez quelques opérateurs.", "bidirectional charging is rolling out (Europe, Japan, California); publishing actually delivered flexibility and battery degradation is under way at a few operators."),
 'SC-172': (.45, "la fermentation de précision produit déjà des protéines laitières ; des analyses de coût complet et d'impact comparées restent rares et parfois contestées.", "precision fermentation already produces dairy proteins; full cost and compared impact analyses remain rare and sometimes contested."),
 'SC-173': (.40, "les satellites rendent visibles les fuites de méthane et les alertes sont envoyées ; le suivi publié des corrections reste faible (peu de réponses aux alertes).", "satellites make methane leaks visible and alerts are sent; published follow-up of fixes remains weak (few responses to alerts)."),
 'SC-174': (.70, "les prévisions météo par IA sont déjà opérationnelles (Centre européen, depuis 2025) ; des essais indépendants publiant calibration et gain de décision sont probables.", "AI weather forecasts are already operational (European Centre, since 2025); independent trials publishing calibration and decision gain are likely."),
 'SC-175': (.35, "des médias et vérificateurs utilisent l'IA, mais l'évaluation indépendante publiée en production, erreurs et abstentions comprises, reste exceptionnelle.", "media and fact-checkers use AI, but published independent evaluation in production, including errors and abstentions, remains exceptional."),
 'SC-176': (.30, "les assistants grand public ne publient pas d'évaluation d'erreurs pour ce type de fonction ; trois outils publics d'ici 2030 est un seuil exigeant.", "consumer assistants do not publish error evaluations for this kind of feature; three public tools by 2030 is a demanding bar."),
 'SC-177': (.30, "la mesure physiologique sans contact progresse, mais les audits indépendants en conditions réelles, avec écarts par population, sont rares.", "contactless physiological measurement is progressing, but independent real-world audits with gaps by population are rare."),
 'SC-178': (.25, "des prototypes et achats existent (Polygraph+ du ministère américain de la Défense), mais une institution qui publie un usage décisionnel réel serait exposée juridiquement.", "prototypes and purchases exist (US Department of Defense's Polygraph+), but an institution publishing real decision-making use would be legally exposed."),
 'SC-179': (.10, "aucune détection de la tromperie n'a jusqu'ici résisté à une réplication indépendante sur des populations externes ; le seuil est très exigeant.", "no deception detection has so far survived independent replication on external populations; the bar is very demanding."),
 'SC-180': (.60, "le Colorado et la Californie protègent déjà les données neuronales (2024), l'AI Act interdit la reconnaissance des émotions au travail et l'UNESCO a adopté une recommandation en 2025 ; deux juridictions explicites d'ici 2035 sont probables.", "Colorado and California already protect neural data (2024), the AI Act bans emotion recognition at work and UNESCO adopted a recommendation in 2025; two explicit jurisdictions by 2035 are likely."),
}
TITRE = "Estimation de l'observatoire (jugement de Claude, révisable) :"
TITRE_EN = "Observatory estimate (Claude's judgement, revisable):"


def pct(p, en):
    return '%d%%' % round(p * 100) if en else '%d %%' % round(p * 100)


def main():
    tr_p = EN_DIR + 'traductions-en.json'
    TR = json.load(open(tr_p, encoding='utf-8'))
    for f, page in FICHIERS.items():
        jp = R + 'data/' + f
        d = json.load(open(jp, encoding='utf-8'))
        evs = {e['scenario']: e for e in d['events']}
        p_html = R + 'sujets/' + page + '.html'
        h = open(p_html, encoding='utf-8', newline='').read()
        for sid, ev in evs.items():
            p, why, why_en = P[sid]
            an = re.search(r"fin (20\d\d)", ev['definition']).group(1)
            ev['observatory_estimate'] = {'type': 'jugement_claude_revisable', 'date': DATE, 'probability': p, 'by': an + '-12-31',
                                          'why': why, 'why_en': why_en,
                                          'by_whom': "Claude (Anthropic), rattrapage du chemin complet (règle de Clément du 17/12/2026)"}
            corps = "%s que l'événement proposé se réalise d'ici fin %s. Pourquoi : %s" % (pct(p, False), an, why)
            corps_en = "%s that the proposed event happens by end %s. Why: %s" % (pct(p, True), an, why_en)
            TR[TITRE] = TITRE_EN; TR[corps] = corps_en
            tag = 'BASCULE ESTIMATION ' + sid
            bloc = '<!-- %s START --><p class="dx-est"><b>%s</b> %s</p><!-- %s END -->' % (tag, html.escape(TITRE, quote=False), html.escape(corps, quote=False), tag)
            a, b = h.find('<!-- %s START -->' % tag), h.find('<!-- %s END -->' % tag)
            if a >= 0:
                h = h[:a] + h[b + len('<!-- %s END -->' % tag):]
            m = re.search(r'<article[^>]*\bid="%s"' % sid, h); assert m, sid
            i = m.start()
            j = h.find('</article>', i)
            h = h[:j] + bloc + h[j:]
        open(p_html, 'w', encoding='utf-8', newline='').write(h)
        open(jp, 'w', encoding='utf-8', newline='').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
    json.dump(TR, open(tr_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, '-I', EN_DIR + 'pages_en.py'], check=True)


if __name__ == '__main__':
    main()
