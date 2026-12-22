"""21/12/2026, suite : deuxième capture du tableau d'Opus 5.6 / Sonnet 5.6 (version de l'annonce). Elle montre trois lignes que le premier
versement (veille-2026-12-21-opus-5-6, DOC-VEI-0456-0457) ne portait pas : santé (HealthBench Professional), cybersécurité (CVE
Rediscovery), science des matériaux (banc interne), plus la robotique simulée (RoboDojo). Vérifiées dans la fiche système (DOC-VEI-0457,
déjà au référentiel) : on ajoute seulement des liens document → scénario et des données chiffrées à ce document, sans nouveau document.
Contrebalancé par ce que la fiche dit elle-même : recul sur PhysicianBench (tâches de médecin dans un dossier patient), garde-fous coupés
pour la cybersécurité, banc interne sans outils pour les matériaux, robotique seulement simulée.
Passages contrôlés mot pour mot (même texte extrait que le premier versement). Idempotent. Aucune probabilité changée.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-opus-5-6-suite/completer_opus_5_6.py --dossier <textes> [--ecrire]
  <textes> : systemcard.txt (fiche système PDF, pdftotext puis espaces normalisés).
Puis : python3 -I echanges/entrants/veille-2026-12-21-opus-5-6-suite/pages_en.py
"""
import argparse, csv, hashlib, importlib.util, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-21'
US = 'https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card'
SS = "Anthropic, fiche système de Claude Opus 5.6 et Sonnet 5.6 (21/12/2026)"

QUANTI = [
    dict(grandeur="Score d'Opus 5.6 sur HealthBench Professional (525 conversations cliniques écrites par des médecins, mesuré par Artificial Analysis), score brut ; Opus 5.5 : 71,4",
         valeur='76,7 (73,9 ajusté à la longueur)', unite='%', territoire='mondial', periode='décembre 2026', nature='mesuré (évaluateur indépendant)',
         passage='Opus 5.6 scored 76.7% (73.9% adjusted). It ranked first of the nine models shown on both raw and length-adjusted scores'),
    dict(grandeur="Taux de réussite d'Opus 5.6 sur PhysicianBench (100 tâches de médecin dans un dossier patient informatisé), 11 points sous Opus 5.5",
         valeur='57,8', unite='% des essais', territoire='mondial', periode='décembre 2026', nature='mesuré (banc public, essais du laboratoire)',
         passage='Opus 5.6 passed 57.8% of attempts, 11.0 points below Opus 5.5 and 7.6 below Fable 5.2'),
    dict(grandeur="Failles réelles retrouvées par Opus 5.6 parmi 2 198 avis de sécurité de novembre 2026 (garde-fous cyber et biologie coupés) ; Opus 5.5 : 81,2",
         valeur='91,2', unite='%', territoire='mondial', periode='novembre-décembre 2026', nature='mesuré (banc interne du laboratoire)',
         passage='At Max effort, with cyber and biology safeguards turned off, Opus 5.6 rediscovered 91.2% of the advisories'),
    dict(grandeur="Score d'Opus 5.6 sur le banc interne de science des matériaux par calcul (sans outils) ; Opus 5.5 : 46,3 ; Fable 5.2 : 54,1",
         valeur='56,6', unite='points', territoire='mondial', periode='décembre 2026', nature='mesuré (banc interne du laboratoire)',
         passage='At Max effort, Opus 5.6 scored 56.6, whereas Fable 5.2 scored 54.1, Opus 5.5 scored 46.3, and Sonnet 5.5 scored 41.2'),
    dict(grandeur="Réussite d'Opus 5.6 sur RoboDojo (manipulation à deux bras simulée, 41 tâches) ; Opus 5.5 : 39,4",
         valeur='82,2', unite='%', territoire='mondial', periode='décembre 2026', nature='mesuré (banc public, simulation, essais du laboratoire)',
         passage='Opus 5.6 scored 82.2%, about twice as high as Opus 5.5 (39.4%) and well above Fable 5.2 (64.9%)'),
]
PASSAGES = ['In an automated transcript review, the new models were more likely than Opus 5.5 to recommend or defer an order (such as a test or prescription) instead of placing it',
            'we cannot rule out that some of the code or advisories were included in model training',
            'Opus 5.6 has the strongest cyber capabilities of any model we have released',
            'they can meaningfully assist with cyber operations that use known attack techniques, but we see no indication that they can develop novel offensive capabilities',
            'The models had no access to tools, and safeguards were enabled',
            'RoboDojo is a public benchmark of simulated two-arm tabletop manipulation',
            'We used our own implementation of the harness, so scores are not comparable with the authors’ or other published results']
LIENS = [('SC-035', 'documente', "Sur 525 conversations cliniques écrites par des médecins, Opus 5.6 arrive premier (76,7 %, mesure d'Artificial Analysis), "
                                 "mais recule sur les tâches de médecin dans un dossier patient (PhysicianBench, 11 points sous Opus 5.5)."),
         ('SC-126', 'renforce', "Le modèle le plus fort du laboratoire en cybersécurité : 91,2 % de failles réelles retrouvées, garde-fous coupés ; "
                                "aide réelle avec des techniques d'attaque connues, pas de capacité offensive nouvelle selon le laboratoire."),
         ('SC-083', 'documente', "Banc interne de science des matériaux par calcul : 56,6 contre 46,3 pour Opus 5.5, sans outils."),
         ('SC-050', 'nuance', "En manipulation robotique simulée, le score double en trois mois (82,2 % contre 39,4 %) ; rien n'est encore mesuré sur un robot réel.")]

S35 = ("2026-12-21 · Mesuré par Artificial Analysis : sur 525 conversations cliniques écrites par des médecins (consultations, comptes rendus, "
       "recherche), Opus 5.6 obtient 76,7 % (73,9 % ajusté à la longueur des réponses) et arrive premier des neuf modèles comparés. — " + SS)
C35 = ("2026-12-21 · Sur 100 tâches de médecin réalisées dans un dossier patient informatisé (PhysicianBench), Opus 5.6 réussit 57,8 % des essais, "
       "11 points de moins qu'Opus 5.5 : il propose ou reporte plus souvent un examen ou une prescription au lieu de le passer. — " + SS)
S126 = ("2026-12-21 · Cybersécurité : Opus 5.6 est le modèle le plus fort qu'Anthropic ait publié ; garde-fous cyber et biologie coupés, il retrouve "
        "91,2 % de 2 198 failles réelles publiées en novembre 2026 (Opus 5.5 : 81,2 %). Selon le laboratoire, il aide vraiment avec des "
        "techniques d'attaque connues, sans signe de capacité offensive nouvelle. — " + SS)
C126 = ("2026-12-21 · Limites du score de cybersécurité : mesuré garde-fous coupés, sur un banc interne ; le laboratoire ne peut exclure qu'une "
        "partie du code ou des avis de sécurité ait servi à l'entraînement. — " + SS)
S83 = ("2026-12-21 · Science des matériaux par calcul : sur un banc interne d'Anthropic, Opus 5.6 obtient 56,6, contre 46,3 pour Opus 5.5 "
       "sorti trois mois plus tôt et 54,1 pour Fable 5.2. — " + SS)
C83 = "2026-12-21 · Banc interne et non publié, sans outils ; aucune découverte de matériau réelle n'est revendiquée. — " + SS
S50 = ("2026-12-21 · Manipulation robotique simulée (RoboDojo, deux bras, 41 tâches comme empiler des bols ou brancher un chargeur) : Opus 5.6 "
       "réussit 82,2 %, contre 39,4 % pour Opus 5.5, et réussit plus d'une fois sur deux des tâches qu'aucun modèle précédent ne réussissait. — " + SS)
C50 = ("2026-12-21 · Simulation seulement, avec le protocole du laboratoire : scores non comparables aux autres résultats publiés, et rien n'est "
       "mesuré sur un robot réel. — " + SS)

RS = {'url': US, 'author': 'Anthropic', 'title': 'System Card: Claude Opus 5.6 and Sonnet 5.6', 'date': '2026-12-21', 'reading': 'primaire',
      'consulted': DATE, 'note': 'Lu : sections 8.13.4, 8.15.2, 8.15.3, 8.19, 8.20 et résumé cyber. Évaluations du laboratoire.'}
AJOUTS = {
    'SC-035': {'signals': [S35], 'counterevidence': [C35], 'sources': [RS]},
    'SC-126': {'signals': [S126], 'counterevidence': [C126], 'sources': [RS]},
    'SC-083': {'signals': [S83], 'counterevidence': [C83], 'sources': [RS]},
    'SC-050': {'signals': [S50], 'counterevidence': [C50], 'sources': [RS]},
}
v.DATE = g.DATE = DATE
g.DATE_LONG = ('21 décembre 2026', '21 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-21-OPUS-5-6'
g.PAR = "Claude (Anthropic), deuxième capture partagée par Clément le 21/12/2026, vérifiée dans la fiche système, lot de veille du jour"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (fiche système d\'Opus 5.6 : santé, cybersécurité, matériaux, robotique simulée)'
g.RESUME = ("SC-035, SC-050, SC-083, SC-126 : lignes santé, cybersécurité, matériaux et robotique simulée du tableau d'Opus 5.6, vérifiées dans la "
            "fiche système, avec le recul sur PhysicianBench et les limites données par le laboratoire. Aucune probabilité changée.")


def completer_document(dossier, racine, ecrire):
    """Ajoute liens et données chiffrées au document déjà présent (pas de nouveau DOC-VEI). Idempotent."""
    EXP = racine + 'dist/exports-v13/'
    T = {t: g.lire(EXP + t + '.csv') for t in ('documents', 'donnees_quantitatives', 'documents_scenarios')}
    did = next(r['document'] for r in T['documents'][2] if r['url'] == US)
    t = open(os.path.join(dossier, 'systemcard.txt'), encoding='utf-8').read()
    ps = [q['passage'] for q in QUANTI] + PASSAGES
    for p in ps:
        assert p in t, p
    deja = {(r['document'], r['scenario']) for r in T['documents_scenarios'][2]}
    liens = [dict(document=did, scenario=s, lien=l, explication=x) for s, l, x in LIENS if (did, s) not in deja]
    qdeja = {(r['document'], r['passage']) for r in T['donnees_quantitatives'][2]}
    quanti = [dict(document=did, territoire=q['territoire'], passage_verifie='oui', **{k: q[k] for k in ('grandeur', 'valeur', 'unite', 'periode', 'nature', 'passage')})
              for q in QUANTI if (did, q['passage']) not in qdeja]
    print(did, 'liens :', len(liens), 'données :', len(quanti))
    if not ecrire or not (liens or quanti):
        return
    for nom, rows in (('documents_scenarios', liens), ('donnees_quantitatives', quanti)):
        src_, champs, anciens = T[nom]
        with open(EXP + nom + '.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src_ else '\n'); w.writeheader()
            w.writerows(anciens + [{c: r.get(c, '') for c in champs} for r in rows])
    src_, champs, docs = T['documents']
    for r in docs:
        if r['document'] == did:
            r['scenarios_associes'] = ' | '.join(sorted(set(r['scenarios_associes'].split(' | ')) | {s for s, _, _ in LIENS}))
    with open(EXP + 'documents.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src_ else '\n'); w.writeheader(); w.writerows(docs)
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for nom, rows in (('documents_scenarios', liens), ('donnees_quantitatives', quanti)):
        n = len(T[nom][2]) + len(rows)
        if isinstance(fichiers.get(nom + '.csv'), dict) and 'lignes' in fichiers[nom + '.csv']:
            fichiers[nom + '.csv']['lignes'] = n
        for l in dico[1:]:
            if l and l[0] == nom + '.csv' and len(l) > 4:
                l[4] = str(n)
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    K = racine + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    k['documents_scenarios'] += [{c: r.get(c, '') for c in T['documents_scenarios'][1]} for r in liens]
    k['donnees_quantitatives'] += [{c: r.get(c, '') for c in T['donnees_quantitatives'][1]} for r in quanti]
    for r in k['documents']:
        if r.get('document') == did:
            r['scenarios_associes'] = next(x['scenarios_associes'] for x in docs if x['document'] == did)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': g.FAM,
        'objet': "Suite du 21/12 : santé, cybersécurité, matériaux et robotique simulée vérifiés dans la fiche système d'Opus 5.6 (DOC-VEI-0457).",
        'controle_des_passages': {'passage retrouvé': len(ps)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump([{'url': US, 'lue_le': DATE, 'sha256_texte_extrait': hashlib.sha256(t.encode('utf-8')).hexdigest(), 'passages_retrouves': ps}],
              open(ICI + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    completer_document(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
