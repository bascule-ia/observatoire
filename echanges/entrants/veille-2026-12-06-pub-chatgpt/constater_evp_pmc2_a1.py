"""6/12/2026, décision de Clément (carte « Fusionner et marquer constaté », 19 h 49) : EVP-PMC2-A1 passe à « constaté avant l'estimation ».
Pièce : annonce d'OpenAI du 18 août 2026, mise à jour du 31 août (DOC-VEI-0392) : publicité dans ChatGPT ouverte dans 31 pays européens
dont la France, libre-service ouvert le 31 août 2026. L'estimation du 27 novembre 2026 (60 %, 40-75) reste à l'historique, exclue de toute
mesure de réussite (correction COR-V13-02, même traitement que EVP-PD1-E1 / COR-V13-01). Met aussi à jour dist/atlas-v13-data.js.
Ensuite : construire-donnees.cjs, installer_presentation_opus.py (restaurer dist/index.html), construire_pages_evenements.py
(ne garder que evp-pmc2-a1.html et la liste), harmoniser_rubriques.py, ouvrir_referencement.py. Idempotent.
Usage, depuis la racine du dépôt : python3 -I echanges/entrants/veille-2026-12-06-pub-chatgpt/constater_evp_pmc2_a1.py
"""
import csv, io, json, os

EV = 'EVP-PMC2-A1'
COR = 'COR-V13-02'
DATE = '2026-08-31'
CONSTAT = ("Annonce d'OpenAI du 18 août 2026 : publicité dans ChatGPT ouverte la semaine suivante dans 31 pays européens dont la France, "
           "d'abord par ses équipes et des agences ; mise à jour du 31 août 2026 : libre-service (Ads Manager) ouvert dans ces 31 pays (DOC-VEI-0392).")
STATUT = "constaté : publicité dans ChatGPT ouverte aux annonceurs en France fin août 2026 (libre-service le 31 août)"
ANCIEN_CONTRE = 'France non citée dans les annonces.'
NOUVEAU_CONTRE = ("Écrit avant le constat : « France non citée dans les annonces » était inexact, OpenAI l'ayant nommée le 18 août 2026 "
                  "(correction %s)." % COR)
LIGNE_HIST = {'statut_de_la_ligne': 'écrite après la réalisation de l’événement : historique seulement',
              'compte_dans_une_mesure_de_reussite': 'non : exclue de toute mesure de réussite', 'correction': COR}
TRANSPARENCE = ['T5', 'Erreurs convaincantes et fausse précision', 'correction', COR, '', 'constat interne',
                "Bascule a présenté comme prévision (60 %) l'ouverture de la publicité d'un assistant d'IA en France, déjà réalisée fin août 2026.",
                "Cas interne ; repéré le 6 décembre 2026 en vérifiant un chiffre publicitaire d'OpenAI ; corrigé le même jour.", '',
                'Claude (Anthropic), décision de Clément RICHIN du 6 décembre 2026', '2026-12-06', 'corrigé']

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
E = R + 'dist/exports-v13/'


def lire(f):
    return list(csv.reader(io.StringIO(open(E + f, encoding='utf-8', newline='').read()), delimiter=';'))


def ecrire(f, lignes):
    with open(E + f, 'w', encoding='utf-8', newline='') as h:
        csv.writer(h, delimiter=';', lineterminator='\r\n').writerows(lignes)


def atlas():
    A = R + 'dist/atlas-v13-data.js'
    t = open(A, encoding='utf-8', newline='').read(); i = t.index('{')
    d, fin = json.JSONDecoder().raw_decode(t[i:])
    e = d['events'][EV]
    if e['etat'] == 'constaté avant l’estimation':
        return
    e['raw'] = json.load(open(E + 'observatoire.json', encoding='utf-8'))['evenements'][EV]
    e.update(etat='constaté avant l’estimation', date_realisation=DATE, constat=CONSTAT, prevision_active=False, statut=STATUT, confiance=None)
    e['historique'][0].update(LIGNE_HIST)
    b = e['estimation_bascule']
    for k in ('centrale_pct', 'fourchette_de_jugement_pct', 'confiance', 'date', 'type', 'condition', 'nature'):
        b.pop(k, None)
    b['arguments_contraires'] = [NOUVEAU_CONTRE if x == ANCIEN_CONTRE else x for x in b['arguments_contraires']]
    open(A, 'w', encoding='utf-8', newline='').write(t[:i] + json.dumps(d, ensure_ascii=False) + t[i + fin:])
    print('atlas mis à jour')


def main():
    J = E + 'observatoire.json'
    d = json.load(open(J, encoding='utf-8'))
    e = d['evenements'][EV]
    if e['etat'] == 'constaté avant l’estimation':
        print('déjà constaté'); atlas(); return
    assert e['etat'] == 'futur' and e['estimation_actuelle']['centrale_pct'] == 60
    e.update(etat='constaté avant l’estimation', date_realisation=DATE, constat=CONSTAT, prevision_active=False, statut_decrit=STATUT, estimation_actuelle=None)
    e['historique_des_estimations'][0].update(LIGNE_HIST)
    e['raisonnement']['contre'] = [NOUVEAU_CONTRE if x == ANCIEN_CONTRE else x for x in e['raisonnement']['contre']]
    open(J, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
    # evenements.csv
    t = lire('evenements.csv'); h = t[0]; c = {k: i for i, k in enumerate(h)}
    for l in t[1:]:
        if l and l[0] == EV:
            l[c['etat']] = 'constaté avant l’estimation'; l[c['date_realisation']] = DATE; l[c['constat']] = CONSTAT
            l[c['prevision_active']] = 'non'; l[c['statut_decrit']] = STATUT
            for k in ('estimation_centrale_pct', 'estimation_basse_pct', 'estimation_haute_pct', 'confiance', 'date_de_l_estimation', 'type_de_probabilite'):
                l[c[k]] = ''
            l[c['arguments_contraires']] = l[c['arguments_contraires']].replace(ANCIEN_CONTRE, NOUVEAU_CONTRE)
    ecrire('evenements.csv', t)
    # historique
    t = lire('estimations_historique.csv'); c = {k: i for i, k in enumerate(t[0])}
    for l in t[1:]:
        if l and l[0] == EV:
            for k, v in LIGNE_HIST.items():
                l[c[k]] = v
    ecrire('estimations_historique.csv', t)
    # examen de réalisation
    t = lire('examen_realisation.csv'); c = {k: i for i, k in enumerate(t[0])}
    for l in t[1:]:
        if l and l[0] == EV:
            l[c['statut_decrit']] = STATUT; l[c['resultat_de_l_examen']] = 'réalisé avant l’estimation'; l[c['base']] = CONSTAT
    ecrire('examen_realisation.csv', t)
    # transparence
    t = lire('transparence_correspondances.csv')
    if not any(len(l) > 3 and l[3] == COR for l in t):
        assert len(TRANSPARENCE) == len(t[0])
        t.append(TRANSPARENCE)
        ecrire('transparence_correspondances.csv', t)
    atlas()
    print('constaté :', EV)


if __name__ == '__main__':
    main()
