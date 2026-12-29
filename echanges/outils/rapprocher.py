"""Rapproche la matrice de réalisation des lots déjà présents dans le dépôt.

Rejouable et déterministe : relit la matrice initiale (colonnes d'état remises à
leur valeur de départ), le référentiel V13 et le mandat global du 28/11, puis
réécrit la matrice. Aucun « oui » sans preuve, vérificateur et date ; la nature de
lecture (déléguée, programme) reste écrite dans la preuve. Une lecture par le même
fournisseur que l'auteur n'est pas une vérification indépendante.
Usage, depuis bascule-ia/ : python -B echanges/outils/rapprocher.py
"""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MATRICE = ROOT / 'echanges/MATRICE-REALISATION.csv'
LOT = ROOT / 'recherche/mandat-global-2026-11-28'
REF = json.loads((ROOT / 'echanges/REFERENCE.json').read_text(encoding='utf-8'))
DATE = '2026-11-28'
QUI = 'Claude Opus (intégrateur) d’après le mandat global Claude'
CHAMPS = ['etat_realisation', 'passage_retrouve', 'calcul_refait', 'interpretation_relue', 'rendu_controle',
          'preuve_ou_lot', 'verificateur', 'date_verification', 'blocage', 'traitement_provisoire', 'prochaine_action']
DEPART = {'etat_realisation': 'a_evaluer', 'passage_retrouve': 'non_evalue', 'calcul_refait': 'non_evalue',
          'interpretation_relue': 'non_evalue', 'rendu_controle': 'non_evalue'}


def lire(nom):
    return list(csv.DictReader(open(LOT / nom, encoding='utf-8'), delimiter=';'))


def par(rows, cle):
    out = defaultdict(list)
    for r in rows:
        out[r[cle]].append(r)
    return out


def main():
    obs = ROOT / REF['fichier'].replace('../', '')
    assert hashlib.sha256(obs.read_bytes()).hexdigest() == REF['sha256'], 'référence modifiée : réconcilier avant tout'
    evenements = json.loads(obs.read_text(encoding='utf-8'))['evenements']
    audit = {r['evenement']: r for r in lire('audit/AUDIT-EVENEMENTS.csv')}
    grandeurs = par(lire('audit/AUDIT-GRANDEURS.csv'), 'evenement')
    refs = par(lire('audit/RELECTURE-REFERENCES.csv'), 'evenement')
    signal = par(lire('audit/SIGNALEMENTS.csv'), 'evenement')
    corr = par(lire('audit/CORRECTIONS-PRESENTATION.csv'), 'evenement')
    site = (ROOT / 'dist/corrections-finales-data.js').read_text(encoding='utf-8')
    site_data, _ = json.JSONDecoder().raw_decode(site[site.index('{'):])
    site_corr = {(c['evenement'], c['ancien_texte_exact']) for c in site_data['corrections']}
    fiches = lire('tables/CONSEQUENCES.csv')
    passages = par(lire('tables/PASSAGES.csv'), 'fiche')
    acteurs = par(lire('tables/ACTEURS-LEVIERS.csv'), 'fiche')
    horizons = {r['fiche']: r for r in lire('tables/HORIZONS-DUREES.csv')}
    fiche_ev = defaultdict(list)
    for f in fiches:
        for e in f['evenements'].replace(',', ' ').split():
            fiche_ev[e].append(f['fiche'])

    rows = [r for r in csv.DictReader(open(MATRICE, encoding='utf-8')) if r['type_objet'] in ('evenement', 'transversal')]
    fields = list(rows[0].keys())
    for r in rows:
        for k in CHAMPS:
            r[k] = DEPART.get(k, '')
        r['prochaine_action'] = 'Rapprocher les lots existants avant toute nouvelle recherche.' if r['type_objet'] == 'evenement' else 'Inventorier le perimetre et decomposer dans cette meme matrice.'
        if r['type_objet'] != 'evenement':
            continue
        eid, dim = r['objet_id'], r['dimension']
        ev, a = evenements[eid], audit.get(eid)
        lot = 'recherche/mandat-global-2026-11-28/'

        def oui(champ, preuve):
            r[champ] = 'oui'
            r['preuve_ou_lot'] = preuve
            r['verificateur'] = QUI
            r['date_verification'] = DATE

        if dim == 'evenement' and a:
            prof = a['profondeur_de_lecture']
            oui('interpretation_relue', lot + 'audit/AUDIT-EVENEMENTS.csv (' + prof + ')')
            if 'sources relues' in prof or 'passages aux repères relus' in prof:
                r['passage_retrouve'] = 'oui'
            r['etat_realisation'] = 'en_cours'
            types = sorted({s['type'] for s in signal.get(eid, []) if 'titre' in s['type'] or 'doublon' in s['type'] or 'objet' in s['type']})
            if types:
                r['blocage'] = ' ; '.join(types)
                r['prochaine_action'] = 'Proposition versionnée (titre ou définition), sans transfert d’estimation.'
            else:
                r['prochaine_action'] = 'Examen des antécédents et relecture des sources (Fable).'
        elif dim == 'ampleur':
            g, rr = grandeurs.get(eid, []), refs.get(eid, [])
            if not g:
                r['calcul_refait'] = 'sans_objet'
                r['traitement_provisoire'] = 'Aucune grandeur : « ampleur de l’effet non établie » à afficher, pas un effet nul.'
                r['etat_realisation'] = 'en_cours'
                r['prochaine_action'] = 'Contrôler l’affichage de la lacune (Codex).'
            else:
                statuts = [x['statut'] for x in rr]
                if statuts and all(s.startswith('repère retrouvé ; valeur présente') for s in statuts):
                    oui('passage_retrouve', lot + 'audit/RELECTURE-REFERENCES.csv (contrôle par programme aux repères)')
                elif any('non retrouvé' in s or 'non retrouvée' in s for s in statuts):
                    r['passage_retrouve'] = 'non'
                    r['preuve_ou_lot'] = lot + 'audit/RELECTURE-REFERENCES.csv'
                    r['blocage'] = 'repère ou valeur non retrouvé par programme'
                traitements = sorted({x['traitement'] for x in g} - {'à garder en détail'})
                r['etat_realisation'] = 'en_cours'
                if traitements:
                    r['prochaine_action'] = 'Traitement proposé : ' + ', '.join(traitements) + ' (AUDIT-GRANDEURS) ; comparer à l’affichage.'
                else:
                    r['prochaine_action'] = 'Vérifier unité, dénominateur, territoire et attribution (Fable).'
        elif dim == 'probabilite':
            est = ev.get('estimation_actuelle')
            if not est:
                r['etat_realisation'] = 'clos'
                r['interpretation_relue'] = 'sans_objet'
                r['traitement_provisoire'] = 'Aucune estimation au référentiel.'
                r['preuve_ou_lot'] = REF['fichier']
                r['verificateur'] = QUI
                r['date_verification'] = DATE
            else:
                # Choix général (AR-PROBA, mandat de clôture du 29/11) : jugements argumentés non calibrés, affichés comme
                # tels. Il n'est pas reposé ici ; reste le contrôle individuel, et aucune estimation n'est « vérifiée ».
                r['etat_realisation'] = 'en_cours'
                r['blocage'] = 'Contrôle individuel à faire : événement, horizon, seuil, arguments et sources (un seul estimateur IA, non calibré).'
                r['traitement_provisoire'] = 'Choix général AR-PROBA appliqué : affichée « Estimation argumentée · Non calibré », rattachée à son événement ou à son issue ; aucune révision silencieuse.'
                r['prochaine_action'] = 'Fable : concordance événement, population, horizon, seuil et arguments, sans réestimer.'
        elif dim in ('consequence', 'acteur', 'temporalite'):
            fs = fiche_ev.get(eid, [])
            if not fs:
                r['prochaine_action'] = {'consequence': 'Aucune fiche de conséquence : à documenter (Fable).',
                                         'acteur': 'Aucun acteur relié à une fiche : à documenter (Fable).',
                                         'temporalite': 'Échéance, délai et durée à séparer (Fable).'}[dim]
                continue
            r['etat_realisation'] = 'en_cours'
            if dim == 'consequence':
                oui('interpretation_relue', lot + 'tables/CONSEQUENCES.csv ' + ', '.join(fs) + ' (lecture déléguée ou lot consolidé)')
                if any(p['citation_presente'] == 'oui' for f in fs for p in passages.get(f, [])):
                    r['passage_retrouve'] = 'oui'
                r['prochaine_action'] = 'Relire mécanisme, groupes touchés et passages (Fable).'
            elif dim == 'acteur':
                if any(acteurs.get(f) for f in fs):
                    oui('interpretation_relue', lot + 'tables/ACTEURS-LEVIERS.csv ' + ', '.join(fs) + ' (acteurs typés, non vérifiés sur source officielle)')
                r['prochaine_action'] = 'Vérifier pouvoirs, leviers et titulaires sur sources officielles datées (Fable).'
            else:
                if any(f in horizons for f in fs):
                    oui('interpretation_relue', lot + 'tables/HORIZONS-DUREES.csv ' + ', '.join(fs))
                r['prochaine_action'] = 'Vérifier échéance, délai, durée et réversibilité (Fable).'
        elif dim == 'chemin' and a:
            r['preuve_ou_lot'] = lot + 'chemins/ ' + a['thematiques_et_chemins'] + ' (assemblé par programme)'
            r['prochaine_action'] = 'Qualifier chaque lien : causal, condition, association ou hypothèse (Fable).'
        elif dim == 'affichage':
            cs = [c for c in corr.get(eid, []) if c['traitement'] != 'signalement']
            sg = [c for c in corr.get(eid, []) if c['traitement'] == 'signalement']
            if sg and not cs:
                r['preuve_ou_lot'] = lot + 'audit/CORRECTIONS-PRESENTATION.csv'
                r['blocage'] = 'signalement de présentation : ' + sg[0]['motif'][:120]
                r['prochaine_action'] = 'Examiner le signalement dans le rendu réel (Codex), puis proposer une correction ciblée.'
            elif cs:
                # Appliquée = une correction de la couche du site porte sur le même événement et le même ancien texte
                # (la seule présence du nouveau texte ailleurs dans le fichier ne suffit pas : faux positif du 28/11).
                appliquees = [c for c in cs if (eid, c['ancien_texte_exact']) in site_corr]
                r['preuve_ou_lot'] = lot + 'audit/CORRECTIONS-PRESENTATION.csv'
                if len(appliquees) == len(cs):
                    r['etat_realisation'] = 'integre_a_controler'
                    r['prochaine_action'] = 'Contrôler le rendu réel de la correction (Codex).'
                    if any(c['valeur'] and c['nouveau_texte_exact'].startswith(('Une ', 'Ordre de grandeur')) for c in cs):
                        r['traitement_provisoire'] = 'Libellé en ordre de grandeur : valeur affichée à deux chiffres significatifs, valeur exacte conservée dans l’export.'
                else:
                    r['etat_realisation'] = 'pret_a_integrer'
                    r['prochaine_action'] = 'Intégrer ' + str(len(cs) - len(appliquees)) + ' correction(s) proposée(s), ancien texte à l’historique (Opus).'
            else:
                r['prochaine_action'] = 'Contrôler le rendu réel des cartes et du détail (Codex).'

    revue(rows)
    fable(rows)
    etape2(rows)
    rows += decomposer(rows, fields)
    rows += scenarios(rows, fields)
    recus_29(rows)
    recus_opus_29(rows)
    rendu(rows)
    with open(MATRICE, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return rows


REVUE = ROOT / 'echanges/entrants/V13-REVUE-EVENEMENTS-ET-FICHES-2026-11-28'
QUI_REVUE = 'Claude Opus (intégrateur) d’après la revue GPT (Codex) du 28/11'


def revue(rows):
    """Lot GPT « revue des événements et des fiches » du 28/11 : reporte ses constats sans rien décider à sa place.

    Aucun « oui » n'est ajouté : la revue recopie la référence et propose des traitements ; sa relecture des 39 fiches
    est faite par le même auteur que le lot consolidé, donc pas une vérification indépendante.
    """
    def lit(nom):
        return list(csv.DictReader(open(REVUE / nom, encoding='utf-8'), delimiter=';'))
    lot = 'echanges/entrants/V13-REVUE-EVENEMENTS-ET-FICHES-2026-11-28/'
    traiter = {r['evenement']: r for r in lit('evenements/EVENEMENTS-A-TRAITER.csv')}
    issues = par(lit('evenements/ISSUES-MULTIPLES.csv'), 'evenement')
    fiches = json.loads((REVUE / 'fiches-du-lot-consolide/FICHES-REVISEES.json').read_text(encoding='utf-8'))
    ev_fiche = {f['id']: f['evenements'] for f in fiches}
    corr = defaultdict(list)
    for c in lit('fiches/CORRECTIONS-DE-RELECTURE-DIRECTE.csv'):
        for e in ev_fiche[c['fiche']]:
            corr[e].append(c['correction'] + ' (' + c['fiche'] + ', ' + c['motif'][:90] + ')')
    atlas = (ROOT / 'dist/atlas.js').read_text(encoding='utf-8')
    site = (ROOT / 'dist/corrections-finales-data.js').read_text(encoding='utf-8')
    site_notes = json.JSONDecoder().raw_decode(site[site.index('{'):])[0]['notes']
    arbitre = {'EVT-POU-A3': 'AR-REVUE-1', 'EVP-PFC2-E1': 'AR-REVUE-2', 'EVT-ORG-C2': 'AR-REVUE-2', 'EVT-ORG-A2': 'AR-REVUE-3'}

    def note(r, champ, texte):
        r[champ] = (r[champ] + ' | ' if r[champ] else '') + texte

    for r in rows:
        eid, dim = r['objet_id'], r['dimension']
        if r['type_objet'] != 'evenement':
            continue
        if dim == 'evenement' and eid in traiter:
            x = traiter[eid]
            note(r, 'blocage', 'revue 28/11 : ' + x['type de difficulté'] + ' (non réalisé au sens strict)')
            r['traitement_provisoire'] = 'Recommandation de la revue : ' + x['recommandation'][:220]
            affiche = bool(site_notes.get(eid))
            if affiche:
                note(r, 'traitement_provisoire', 'Antécédent, niveau actuel ou condition affiché dans le détail (dist/corrections-finales-data.js, notes), estimation inchangée.')
            suite = ('Décision attendue, voir ARBITRAGES.md ' + arbitre[eid] + ' ; en attendant, option 1 (rien ne change dans l’estimation).') if eid in arbitre else ''
            r['prochaine_action'] = suite or ('Contrôler le rendu de la note sur l’aperçu hébergé (Codex).' if affiche else 'Rédiger l’antécédent ou le niveau actuel à afficher près du seuil (Opus).')
            note(r, 'preuve_ou_lot', lot + 'evenements/EVENEMENTS-A-TRAITER.csv')
        elif dim == 'affichage' and eid in issues:
            xs = issues[eid]
            note(r, 'blocage', 'pourcentage de tête non rattaché à son issue (' + str(len(xs)) + ' issues ou seuils, ' + xs[0]['nature'] + ')')
            note(r, 'preuve_ou_lot', lot + 'evenements/ISSUES-MULTIPLES.csv')
            if 'issueList(e)' in atlas:
                if r['etat_realisation'] == 'pret_a_integrer':
                    note(r, 'prochaine_action', 'Issues : intégrées le 28/11, rendu à contrôler (Codex).')
                    continue
                r['etat_realisation'] = 'integre_a_controler'
                note(r, 'traitement_provisoire', 'Intégré le 28/11 dans dist/atlas.js : le détail liste chaque issue avec son estimation et la carte nomme l’issue du pourcentage de tête (correspondance par estimation centrale et fourchette). Vu dans Chromium en local.')
                r['prochaine_action'] = 'Contrôle du rendu sur l’aperçu hébergé après republication (Codex) ; décision AR-REVUE-4 sur l’issue à montrer en tête.'
            else:
                r['etat_realisation'] = 'en_cours' if r['etat_realisation'] == 'a_evaluer' else r['etat_realisation']
                r['prochaine_action'] = 'Afficher chaque issue avec son estimation et nommer celle du pourcentage de tête (Opus).'
        elif dim == 'consequence' and eid in corr:
            note(r, 'blocage', 'correction de fiche proposée : ' + ' ; '.join(corr[eid]))
            note(r, 'preuve_ou_lot', lot + 'fiches/CORRECTIONS-DE-RELECTURE-DIRECTE.csv')
            r['prochaine_action'] = 'Appliquer la correction au texte de la fiche quand elle sera affichée (elle ne l’est pas sur le site V13).'


CONTROLES = sorted((ROOT / 'echanges/retours').glob('CONTROLE-PARCOURS-*.csv'))
CONTROLE = CONTROLES[-1] if CONTROLES else ROOT / 'echanges/retours/CONTROLE-PARCOURS-absent.csv'
DATE_CONTROLE = CONTROLE.stem[-10:]


def rendu(rows):
    """Contrôle navigateur des parcours (outils/controler_parcours.cjs) : renseigne rendu_controle de la dimension affichage.

    Ce contrôle porte sur la copie du dépôt servie en local (Chromium) : présence de la carte, titre corrigé,
    probabilité identique sur la carte, le détail et l'export, issue nommée, valeurs retirées absentes, historique,
    aucune erreur de rendu. Il ne juge pas le sens des sources. L'aperçu hébergé reste à contrôler après republication.
    """
    if not CONTROLE.exists():
        return
    lignes = list(csv.DictReader(open(CONTROLE, encoding='utf-8'), delimiter=';'))
    js = [l for l in lignes if l['parcours'] == 'erreurs_javascript']
    if not js or js[0]['resultat'] != 'conforme':
        return
    emp = [l for l in lignes if l['parcours'] == 'empreinte_dist']
    h = hashlib.sha256()
    for f in (emp[0]['detail'].split() if emp else []):
        h.update((f + '\0').encode())
        h.update((ROOT / 'dist' / f).read_bytes())
    if not emp or emp[0]['resultat'] != 'copie locale' or emp[0]['evenement'] != h.hexdigest():
        return  # contrôle périmé ou fait sur une autre adresse : ne rien reporter
    res, prat = defaultdict(set), defaultdict(set)
    for l in lignes:
        if l['parcours'] not in ('erreurs_javascript', 'empreinte_dist'):
            res[l['evenement']].add(l['resultat'])
        if l['parcours'].startswith('pratique '):
            prat[l['parcours'][9:]].add(l['resultat'])
    for r in rows:
        if r['type_objet'] == 'pratique' and r['objet_id'] in prat:
            r['rendu_controle'] = 'oui' if prat[r['objet_id']] == {'conforme'} else 'non'
            r['preuve_ou_lot'] = 'echanges/retours/' + CONTROLE.name + ' (pratique sélectionnée dans la vue par activité, Chromium)'
            r['verificateur'] = 'Claude Opus (intégrateur), contrôle par programme dans le navigateur'
            r['date_verification'] = DATE_CONTROLE
            if r['etat_realisation'] == 'a_evaluer':
                r['etat_realisation'] = 'en_cours'
            continue
        if r['type_objet'] != 'evenement' or r['dimension'] != 'affichage' or r['objet_id'] not in res:
            continue
        r['rendu_controle'] = 'oui' if res[r['objet_id']] == {'conforme'} else 'non'
        r['preuve_ou_lot'] = (r['preuve_ou_lot'] + ' | ' if r['preuve_ou_lot'] else '') + 'echanges/retours/' + CONTROLE.name + ' (Chromium, copie locale de dist/)'
        r['verificateur'] = 'Claude Opus (intégrateur), contrôle par programme dans le navigateur'
        r['date_verification'] = DATE_CONTROLE
        if r['etat_realisation'] == 'a_evaluer':
            r['etat_realisation'] = 'en_cours'
            r['prochaine_action'] = 'Rendu de la copie du dépôt conforme ; relire le sens des textes affichés et contrôler l’aperçu hébergé (Codex).'


FABLE = ROOT / 'echanges/entrants/fable-20261129'
QUI_FABLE = 'Fable (auteur des fiches), relecture directe du 28-29/11 ; non indépendante'


def fable(rows):
    """Lot Fable du 29/11 : fiches consolidées, liens qualifiés, acteurs par maillon, passages, faits antérieurs.

    Les fiches sont affichées (dist/fiches-consolidees-data.js) : les dimensions conséquence, chemin et acteur des
    événements reliés passent à « intégré, à contrôler ». La présence des passages est attestée par le contrôle de
    Codex sur la copie complète du lot (18 contrôles) ; le sens reste à confronter par une lecture indépendante.
    """
    def lit(nom):
        return list(csv.DictReader(open(FABLE / nom, encoding='utf-8'), delimiter=';'))
    fiches = json.loads((FABLE / 'fiches/FICHES-CONSOLIDEES.json').read_text(encoding='utf-8'))
    ev = defaultdict(list)
    for f in fiches:
        for e in f['evenements']:
            ev[e].append(f)
    passages = par(lit('sources/PASSAGES.csv'), 'fiche')
    acteurs = par(lit('acteurs/ACTEURS-PAR-MAILLON.csv'), 'fiche')
    lacunes = par(lit('lacunes-et-arbitrages/LACUNES.csv'), 'fiche')
    faits = {r['événement']: r for r in lit('definitions-216/FAITS-ANTERIEURS.csv')}
    affiche = (ROOT / 'dist/fiches-consolidees-data.js').exists()
    site = (ROOT / 'dist/corrections-finales-data.js').read_text(encoding='utf-8')
    notes = json.JSONDecoder().raw_decode(site[site.index('{'):])[0]['notes']
    lot = 'echanges/entrants/fable-20261129/'

    def note(r, champ, texte):
        r[champ] = (r[champ] + ' | ' if r[champ] else '') + texte

    for r in rows:
        if r['type_objet'] != 'evenement':
            continue
        eid, dim = r['objet_id'], r['dimension']
        if dim == 'evenement' and eid in faits and eid in notes and 'revue 28/11' not in r['blocage']:
            note(r, 'traitement_provisoire', 'Fable 29/11 (' + faits[eid]['type'] + ') : niveau actuel ou antécédent affiché dans le détail, estimation inchangée.')
            note(r, 'preuve_ou_lot', lot + 'definitions-216/FAITS-ANTERIEURS.csv')
            r['prochaine_action'] = 'Contrôler le rendu de la note ; arbitrage éventuel de définition seulement si demandé.'
        fs = ev.get(eid)
        if not fs or dim not in ('consequence', 'chemin', 'acteur'):
            continue
        ids = ', '.join(f['id'] for f in fs)
        if dim == 'consequence':
            ps = [p for f in fs for p in passages.get(f['id'], [])]
            ecarts = [p['remarque'] or p['ce que la fiche en tire'] for p in ps if p['interprétation relue'] != 'conforme']
            # « oui » seulement si tous les passages sont conformes ; sinon « non évalué ».
            r['passage_retrouve'] = 'oui' if ps and not ecarts else 'non_evalue'
            r['interpretation_relue'] = 'oui' if ps and not ecarts else 'non_evalue'
            r['preuve_ou_lot'] = lot + 'sources/PASSAGES.csv ' + ids + ' : ' + str(len(ps)) + ' passages retrouvés (contrôle de Codex sur la copie complète du lot) ; interprétation relue par ' + QUI_FABLE
            r['verificateur'] = QUI_FABLE + ' ; présence : Codex, contrôle par programme'
            r['date_verification'] = '2026-11-29'
            r['blocage'] = (str(len(ecarts)) + ' passage(s) à préciser ou en écart ; ' if ecarts else '') + str(sum(len(lacunes.get(f['id'], [])) for f in fs)) + ' lacune(s) dans LACUNES.csv'
        elif dim == 'chemin':
            nat = defaultdict(int)
            for f in fs:
                for l in f.get('liens', []):
                    nat[l['nature']] += 1
            r['interpretation_relue'] = 'oui'
            r['preuve_ou_lot'] = lot + 'mecanismes/LIENS.csv ' + ids + ' (liens qualifiés)'
            r['verificateur'] = QUI_FABLE
            r['date_verification'] = '2026-11-29'
            r['traitement_provisoire'] = 'Liens affichés avec leur nature : ' + ', '.join(str(v) + ' ' + k for k, v in sorted(nat.items())) + '.'
        else:
            acts = [a for f in fs for a in acteurs.get(f['id'], [])]
            r['interpretation_relue'] = 'oui' if acts and all(a['verdict'] == 'conforme' for a in acts) else 'non_evalue'
            r['preuve_ou_lot'] = lot + 'acteurs/ACTEURS-PAR-MAILLON.csv ' + ids
            r['verificateur'] = QUI_FABLE
            r['date_verification'] = '2026-11-29'
            k = defaultdict(int)
            for a in acts:
                k[a['verdict']] += 1
            r['blocage'] = ', '.join(str(v) + ' ' + n for n, v in sorted(k.items())) + ' ; titulaires et pouvoirs à vérifier sur source officielle'
            r['traitement_provisoire'] = 'Rôle retenu affiché ; fonction masquée quand le pouvoir appartient à une institution (A39-01) ; remarque affichée pour les rôles à préciser (A39-05).'
        if affiche:
            r['etat_realisation'] = 'integre_a_controler'
            r['prochaine_action'] = 'Fable confronte le rendu affiché aux sources ; Codex contrôle la lecture.'


ETAPE3 = ROOT / 'echanges/entrants/cloture-etape3-20261129'
CALCULS2 = ROOT / 'echanges/retours/2026-11-29-etape2-relais/CONTROLE-CALCULS-FABLE-ETAPE2.json'
LOT3 = 'echanges/entrants/cloture-etape3-20261129/'


def arrondi_coherent(exact, affiche):
    """Vrai si la valeur affichée est un arrondi du résultat exact : à deux décimales au plus, ou à moins de 0,6 %."""
    return exact == affiche or any(round(exact, k) == affiche for k in (0, 1, 2)) or \
        (exact != 0 and abs(exact - affiche) / abs(exact) < 0.006)


def etape2(rows):
    """Lot Fable étape 3 (cumulatif : remplace les propositions de l'étape 2) sur les 157 conséquences sans fiche.

    La matrice du dépôt reste seule source d'état ; aucune clôture sur la seule réception.
    - calcul_refait « oui » : toutes les expressions de l'événement recalculées par Codex (programme indépendant du
      code Fable) et la valeur affichée est un arrondi du résultat exact, vérifié ici par programme ;
      « sans objet » pour les événements sans formule (proposition Fable).
    - passage_retrouve « oui » : seulement pour les 82 événements relevés référence par référence, quand toutes les
      références sont retrouvées ; leur présence à la ligne déclarée est contrôlée par Codex (206 sur 206).
    - interpretation_relue reste « non évalué » : le « sens vérifié » de Fable est la fidélité du chiffre (libellé,
      période, champ) au registre, lue par le même système qui a instruit l'événement ; ni la pertinence de la
      référence pour l'événement ni la causalité de l'IA ne sont vérifiées.
    Les corrections de l'étape 1, inchangées, ne sont pas réappliquées.
    """
    props = {r['objet']: r for r in csv.DictReader(open(ETAPE3 / 'PROPOSITIONS-DE-MISE-A-JOUR-DE-LA-MATRICE.csv', encoding='utf-8-sig'), delimiter=';')}
    assert len(props) == 157
    par_ev = {r['événement']: r for r in csv.DictReader(open(ETAPE3 / 'references-82/PAR-EVENEMENT.csv', encoding='utf-8-sig'), delimiter=';')}
    assert len(par_ev) == 82
    calc = defaultdict(list)
    for c in json.loads(CALCULS2.read_text(encoding='utf-8'))['resultats']:
        calc[c['evenement']].append(c)
    assert all(arrondi_coherent(c['recalcule'], c['affiche']) for cs in calc.values() for c in cs)
    lecture = {(r['événement'], r['formule']): r['lecture de l’écart'] for r in csv.DictReader(open(ETAPE3 / 'calculs/RECONCILIATION-ARITHMETIQUE.csv', encoding='utf-8-sig'), delimiter=';')}
    assert all(lecture[(c['evenement'], c['formule'])] != 'à examiner' for cs in calc.values() for c in cs)
    masques = {r['événement'] for r in csv.DictReader(open(ETAPE3 / 'calculs/RECONCILIATION-ARITHMETIQUE.csv', encoding='utf-8-sig'), delimiter=';')
               if 'déjà masquée' in r['remarque']}
    vus = 0
    for r in rows:
        if r['type_objet'] != 'evenement' or r['dimension'] != 'consequence' or r['objet_id'] not in props:
            continue
        vus += 1
        eid, pr, cs = r['objet_id'], props[r['objet_id']], calc.get(r['objet_id'], [])
        pe = par_ev.get(eid)
        r['etat_realisation'] = 'en_cours'
        r['interpretation_relue'] = 'non_evalue'
        r['calcul_refait'] = 'oui' if cs else ('sans_objet' if pr['calcul_refait'] == 'sans_objet' else 'non_evalue')
        if pe:
            r['passage_retrouve'] = {'oui': 'oui', 'non': 'non'}.get(pe['passage retrouvé'], 'non_evalue')
        else:
            r['passage_retrouve'] = 'non_evalue'
        preuve = [LOT3 + 'consequences-157/INSTRUCTION-157.csv']
        if pe:
            preuve.append(LOT3 + 'references-82/REFERENCES-RELUES.csv (' + pe['références'] + ' référence(s), présence à la ligne contrôlée par Codex)')
        if cs:
            preuve.append('echanges/retours/2026-11-29-etape2-relais/CONTROLE-CALCULS-FABLE-ETAPE2.json et ' + LOT3 + 'calculs/RECONCILIATION-ARITHMETIQUE.csv (' + str(len(cs)) + ' expression(s))')
        r['preuve_ou_lot'] = ' ; '.join(preuve)
        qui = []
        if cs:
            qui.append('calcul : Codex, recalcul indépendant ; arrondi vérifié par programme (Claude Opus)')
        if pe and r['passage_retrouve'] == 'oui':
            qui.append('passages : relevé Fable, présence contrôlée par Codex')
        r['verificateur'] = ' ; '.join(qui) or 'Fable, lecture directe (proposition)'
        r['date_verification'] = '2026-11-29'
        bl = []
        if pe:
            bl.append('Sens de la source (fidélité du chiffre) vérifié par Fable pour ' + pe['dont sens vérifié'] + ' référence(s) sur ' + pe['références'] +
                      ' ; pertinence pour l’événement et causalité de l’IA non vérifiées')
            if pe['références restant à vérifier']:
                bl.append('références ouvertes : ' + pe['références restant à vérifier'])
        else:
            bl.append('Ligne citée relue par le producteur seulement (partiel), sans relevé référence par référence')
        if eid in masques:
            bl.append('grandeur historique déjà masquée, non réintroduite')
        r['blocage'] = ' ; '.join(bl)
        r['traitement_provisoire'] = 'Proposition Fable étape 3 (dossier ' + pr['dossier_lu'] + ', passage ' + pr['passage_retrouve'] + ', sens ' + \
                                     pr['sens_de_la_source_verifie'].split(' :')[0] + ', calcul ' + pr['calcul_refait'] + ') rapprochée sans reprendre le sens comme interprétation relue.'
        r['prochaine_action'] = ('Relecture indépendante de la pertinence des références pour l’événement (Codex), puis confrontation au rendu.' if pe
                                 else 'Fable applique le relevé référence par référence (methode/localiser.py), puis relecture indépendante.')
    assert vus == 157, vus


AJOUTS_SCENARIOS = ROOT / 'echanges/retours/2026-11-29-controle-global/SCENARIOS-A-AJOUTER.csv'
# Empreintes admises du référentiel des scénarios : celle de la préparation (29/11), puis chaque version décidée par Clément.
REFERENTIELS_ADMIS = {
    'd0f32e5dc40841ecdab220e0150b805c883a4cf9c6618883b3ab6f4d6da41a20': 'préparation Codex du 29/11 (133 scénarios)',
    'b7b84a3093ef11abf4873048650c8c18db333e5953491e24066452fd4d875efb': 'décision de Clément du 01/12 : SC-134 à SC-136 ajoutés, 5 propositions versées',
}


def scenarios(rows, fields):
    """Ferme le trou d'inventaire : les 133 scénarios du référentiel, pas seulement les 44 rattachés aux pratiques.

    Ajoute les 89 lignes préparées par Codex (même référentiel, empreinte vérifiée), puis rapproche l'audit historique
    de chaque scénario (premier passage du 24/11). Un audit de premier passage n'est pas une vérification de la source :
    aucun « oui » n'est posé.
    """
    fichier = ROOT / 'dist/data/scenarios.json'
    empreinte = hashlib.sha256(fichier.read_bytes()).hexdigest()
    entrees = {e['id']: e for e in json.loads(fichier.read_text(encoding='utf-8'))['entries']}
    nouveaux = []
    if AJOUTS_SCENARIOS.exists():
        deja = {r['objet_id'] for r in rows if r['type_objet'] == 'scenario_source'}
        for r in csv.DictReader(open(AJOUTS_SCENARIOS, encoding='utf-8')):
            # Les lignes préparées portent l'empreinte du 29/11 ; le référentiel n'a changé depuis que par décision de Clément.
            assert empreinte in REFERENTIELS_ADMIS and any('sha256=' + s in r['preuve_ou_lot'] for s in REFERENTIELS_ADMIS), 'référentiel des scénarios modifié depuis la préparation'
            assert r['objet_id'] in entrees and r['objet_id'] not in deja, r['objet_id']
            nouveaux.append({k: r.get(k, '') for k in fields})
    # Scénarios ajoutés au référentiel après la préparation (décision de Clément du 01/12 : SC-134 à SC-136).
    connus = {r['objet_id'] for r in rows if r['type_objet'] == 'scenario_source'} | {r['objet_id'] for r in nouveaux}
    ref = next((r['reference_sha256'] for r in rows if r['type_objet'] == 'scenario_source'), '')
    decides = [{**{k: '' for k in fields}, 'objet_id': i, 'type_objet': 'scenario_source', 'parent': e.get('theme', ''), 'titre': e.get('title_fr') or e.get('title', ''),
                'dimension': 'scenario', 'responsable': 'Fable', 'passage_retrouve': 'non_evalue', 'calcul_refait': 'non_evalue',
                'interpretation_relue': 'non_evalue', 'rendu_controle': 'non_evalue', 'reference_sha256': ref}
               for i, e in entrees.items() if i not in connus]
    for r in [x for x in rows if x['type_objet'] == 'scenario_source'] + nouveaux + decides:
        e = entrees[r['objet_id']]
        a = e.get('audit') or {}
        r['etat_realisation'] = 'en_cours'
        r['preuve_ou_lot'] = 'dist/data/scenarios.json ; sha256=' + empreinte + ' ; audit historique : ' + str(a.get('level', 'absent')) + ' du ' + str(a.get('date', '?')) + ' (' + str(a.get('by', '?')) + ')'
        p = e.get('probability')
        r['traitement_provisoire'] = ('Probabilité publiée par la source (' + str(p.get('as_stated')) + ', ' + str(p.get('stated_by')) + '), rattachée à son événement « ' + str(p.get('event')) + ' » ; aucune transférée aux événements.') if p else 'Aucune probabilité publiée ; aucune estimée par l’observatoire.'
        if e.get('status') != 'audited_first_pass':
            r['blocage'] = 'statut ' + str(e.get('status')) + ' : source primaire à retrouver'
        r['prochaine_action'] = 'Vérifier la source primaire, la date et l’attribution, puis le rattachement aux événements (Fable) ; l’audit de premier passage ne vaut pas vérification.'
        if r in decides:
            r['traitement_provisoire'] = 'Scénario ajouté le ' + '/'.join(reversed(str((e.get('added') or {}).get('date', '')).split('-'))) + ' sur décision de Clément (scénarios émergents de la veille). ' + r['traitement_provisoire']
    nouveaux = nouveaux + decides
    for r in rows:
        if r['objet_id'] == 'TRANS-SCENARIOS':
            r['prochaine_action'] = 'Décomposé dans cette matrice : ' + str(len(entrees)) + ' scenario_source (44 rattachés aux pratiques, ' + str(len(nouveaux)) + ' ajoutés depuis le 29/11).'
    return nouveaux


def decomposer(rows, fields):
    """Étape 4 de REPRISE : décompose les tâches transversales en objets réellement inventoriés."""
    texte = (ROOT / 'dist/atlas-v13-data.js').read_text(encoding='utf-8')
    data, _ = json.JSONDecoder().raw_decode(texte[texte.index('{'):])
    nouveaux = []

    def ligne(oid, typ, parent, titre, dim, qui, action):
        r = {k: '' for k in fields}
        r.update(DEPART)
        r.update(objet_id=oid, type_objet=typ, parent=parent, titre=titre, dimension=dim, responsable=qui,
                 prochaine_action=action, reference_sha256=REF['sha256'])
        nouveaux.append(r)

    for t in data['thematiques']:
        for b in t['chemins']:
            ligne(t['id'] + '/' + b['id'], 'chemin_thematique', t['id'], b['titre'], 'chemin', 'Fable',
                  'Qualifier chaque maillon (' + str(len(b.get('evenements', []))) + ' événements) : causal, condition, association ou hypothèse.')
    scenarios = {}
    for f in data['activity']:
        for p in f['pratiques']:
            ligne(p['id'], 'pratique', f['id'], p['titre'], 'pratique', 'Fable', 'Vérifier les chemins de la pratique et leurs événements repris.')
            for b in p['chemins']:
                ligne(b['id'], 'chemin_pratique', p['id'], p['titre'] + ' · ' + str(b.get('nature', '')), 'chemin', 'Fable',
                      ('Relier les ' + str(len(b['evenements'])) + ' événements et qualifier les liens.') if b['evenements'] else 'Aucun événement relié : afficher la lacune ou documenter.')
            for sc in p.get('scenarios_rattaches', []):
                scenarios.setdefault(sc, p['id'])
    for sc, parent in sorted(scenarios.items()):
        ligne(sc, 'scenario_source', parent, sc, 'scenario', 'Fable', 'Vérifier la source du scénario et son rattachement, sans transférer de probabilité.')
    for b in data['extension'].get('enfants', []):
        ligne(b['id'], 'extension', data['extension']['id'], b['titre'], 'chemin', 'Fable', 'Proposition transparence : documenter sans probabilité active.')
    compte = {}
    for r in nouveaux:
        compte[r['type_objet']] = compte.get(r['type_objet'], 0) + 1
    cible = {'TRANS-PRATIQUES': ('pratique', 'chemin_pratique'), 'TRANS-CHEMINS': ('chemin_thematique', 'chemin_pratique'),
             'TRANS-SCENARIOS': ('scenario_source',), 'TRANS-EXTENSION': ('extension',)}
    for r in rows:
        if r['objet_id'] in cible:
            r['etat_realisation'] = 'en_cours'
            r['prochaine_action'] = 'Décomposé dans cette matrice : ' + ', '.join(str(compte.get(t, 0)) + ' ' + t for t in cible[r['objet_id']]) + '.'
    return nouveaux


ENT = ROOT / 'echanges/entrants'
QUI_MC = 'Fable (auteur des lots), relecture du 29/11 ; non indépendante'


def recus_29(rows):
    """Lots reçus le 29/11 et jusqu'ici seulement archivés : mandat continu, différences 2, compléments, lots de 13 h 47.

    Ils documentent la provenance et les blocages ; ils ne posent aucun « oui » : la relecture est celle du producteur,
    les pièces des estimations n'ont pas été rouvertes et la pertinence des références n'est pas examinée.
    """
    def lit(rel):
        return list(csv.DictReader(open(ENT / rel, encoding='utf-8'), delimiter=';'))

    def note(r, champ, texte):
        if texte not in r[champ]:
            r[champ] = (r[champ] + ' | ' if r[champ] else '') + texte

    mc, d2, cp, l13 = 'mandat-continu-fable-20261129/', 'differences2-fable-20261129/', 'complements-fable-20261129/', 'lots-13h47-fable-20261129/'
    audit = {r['événement']: r for r in lit(mc + 'C-probabilites/AUDIT-DE-FOND-216-ESTIMATIONS.csv')}
    reex = {r['événement']: r for r in lit(cp + 'REEXAMEN-44-ESTIMATIONS/C-probabilites/REEXAMEN-DES-44-ESTIMATIONS.csv')}
    synth = {r['événement']: r for r in lit(mc + 'A-acteurs/SYNTHESE-PAR-EVENEMENT.csv')}
    refs = defaultdict(list)
    for rel in (cp + 'REFERENCES-280-ET-CHEMINS-COMPLETS/B-relecture/REFERENCES-AU-REPERE-RELUES-280.csv',
                cp + 'REFERENCES-38-RESOLUES/B-relecture/REFERENCES-NON-LOCALISEES-RESOLUES-38.csv',
                d2 + 'B-relecture/REFERENCES-HORS-REPERE-RELUES.csv'):
        for r in lit(rel):
            for e in r['événements'].replace(',', ' ').split():
                refs[e].append(r)
    chemins = {r['chemin']: r for r in lit(mc + 'chemins-119/CHEMINS-119-TABLE.csv')}
    relu87 = {r['chemin']: r for r in lit(l13 + 'RELECTURE-87-DEFINITIONS/chemins-119/RELECTURE-DES-87-DEFINITIONS.csv')}
    scen = {r['scénario']: r for r in lit(d2 + 'D-scenarios/SCENARIOS-133-ETAT-DOCUMENTAIRE.csv')}
    for r in rows:
        oid, typ, dim = r['objet_id'], r['type_objet'], r['dimension']
        if typ == 'evenement' and dim == 'probabilite' and oid in audit and r['etat_realisation'] != 'clos':
            a = audit[oid]
            note(r, 'preuve_ou_lot', 'echanges/entrants/' + mc + 'C-probabilites/AUDIT-DE-FOND-216-ESTIMATIONS.csv')
            note(r, 'traitement_provisoire', 'Audit de fond Fable 29/11 : ' + a['verdict de fond'][:160] + ' ; valeur inchangée.')
            if oid in reex:
                note(r, 'traitement_provisoire', 'Réexamen : ' + reex[oid]['conclusion'][:160])
            if 'non rouvertes' in a['profondeur de lecture']:
                note(r, 'blocage', 'pièces sources non rouvertes pour l’audit de fond (cohérence jugée par le producteur)')
            r['prochaine_action'] = 'Rouvrir les pièces (' + ('d’abord : fragile ou ambiguë' if a['code du verdict'] in ('F', 'A') else 'après les fragiles et ambiguës') + ') ; aucune nouvelle valeur sans arguments ni signaux (Opus pro, bloc A4/B2).'
        elif typ == 'evenement' and dim == 'acteur' and oid in synth:
            s = synth[oid]
            note(r, 'preuve_ou_lot', 'echanges/entrants/' + mc + 'A-acteurs/ACTEURS-PAR-EVENEMENT-QUALIFIES.csv')
            note(r, 'traitement_provisoire', 'Rôles qualifiés (' + s['classes présentes'][:120] + ') ; noms : ' + s['noms conservés après contrôle'] + ' conservés, ' + s['noms ramenés au rôle seul'] + ' au rôle seul (affichés au rôle seul : titulaires_retires).')
            if s['lacune précise']:
                note(r, 'blocage', s['lacune précise'][:160])
            if r['etat_realisation'] == 'a_evaluer':
                r['etat_realisation'] = 'en_cours'
            r['verificateur'] = r['verificateur'] or QUI_MC
            r['prochaine_action'] = 'Vérifier le maintien en fonction sur source officielle datée et les pouvoirs non recoupés (Opus pro, bloc A3/B4).'
        elif typ == 'evenement' and dim == 'consequence' and oid in refs:
            rs = refs[oid]
            infid = [x['référence'] for x in rs if not x['chiffre fidèle à la source'].startswith(('oui', 'sans objet'))]
            note(r, 'traitement_provisoire', str(len(rs)) + ' référence(s) relue(s) par Fable le 29/11 : ' + str(len(rs) - len(infid)) + ' chiffre(s) fidèle(s) ; pertinence pour l’événement et part de l’IA non examinées.')
            if infid:
                note(r, 'blocage', 'chiffre non retrouvé dans la pièce : ' + ', '.join(infid))
        elif typ == 'chemin_pratique' and oid in chemins:
            c = chemins[oid]
            note(r, 'preuve_ou_lot', 'echanges/entrants/' + l13 + 'RELECTURE-87-DEFINITIONS/chemins-119/CHEMINS-119-COMPLETS-v4.json')
            note(r, 'traitement_provisoire', 'Événement proposé par Fable : statut « ' + c['statut'] + ' »' + ((' ; relecture des définitions : ' + relu87[oid]['verdict']) if oid in relu87 else '') + ' ; non intégré, estimation suspendue.')
            if r['etat_realisation'] == 'a_evaluer':
                r['etat_realisation'] = 'en_cours'
            r['verificateur'] = r['verificateur'] or QUI_MC
            r['prochaine_action'] = 'Relecture des définitions par Clément, puis critères et seuils restants (Opus pro, bloc B1).'
        elif typ == 'scenario_source' and oid in scen:
            note(r, 'traitement_provisoire', 'État documentaire (Fable, 29/11) : ' + scen[oid]['état de la citation dans le corpus local'] + '.')
            if 'non retrouvée' in scen[oid]['état de la citation dans le corpus local']:
                note(r, 'blocage', 'citation non retrouvée dans le corpus local')


def recus_opus_29(rows):
    """Lots d'Opus pro du 29/11 (A3 titulaires, A4 et B2 revue sur pièces, A1 faits affichés).

    Aucun « oui » : Opus pro et l'intégrateur sont le même système (Claude), la relecture n'est pas indépendante.
    Les révisions de probabilité et de définition restent des propositions soumises à Clément.
    """
    op = 'opus-pro-20261129/'

    def lit(rel):
        return list(csv.DictReader(open(ENT / op / rel, encoding='utf-8'), delimiter=';'))

    def note(r, champ, texte):
        if texte not in r[champ]:
            r[champ] = (r[champ] + ' | ' if r[champ] else '') + texte

    revue = {}
    for rel in ('BASCULE-OPUS-A4-2026-11-29/REVUE-SUR-PIECES-43-ESTIMATIONS.csv', 'BASCULE-OPUS-B2-2026-11-29/REVUE-SUR-PIECES-166-DEFENDABLES.csv'):
        for x in lit(rel):
            revue[x['événement']] = (rel, x['conclusion'])
    a3 = {x['événement'] for x in lit('BASCULE-OPUS-A3-2026-11-29/PROPOSITION-PAR-LIGNE-427.csv')}
    t = (ROOT / 'dist/corrections-finales-data.js').read_text(encoding='utf-8')
    cf = json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
    faits, rechiffre = set(cf.get('faits', {})), cf.get('rechiffrage', {})
    for r in rows:
        oid, typ, dim = r['objet_id'], r['type_objet'], r['dimension']
        if typ != 'evenement':
            continue
        if dim == 'probabilite' and oid in revue:
            rel, c = revue[oid]
            note(r, 'preuve_ou_lot', 'echanges/entrants/' + op + rel)
            note(r, 'traitement_provisoire', 'Revue sur pièces Opus pro 29/11 : ' + c + ' ; valeur inchangée (non indépendant).')
            if c == 'proposition de révision séparée' and oid in rechiffre:
                v = rechiffre[oid]
                note(r, 'traitement_provisoire', ('Rechiffrée le 04/12 : ' + str(v['centrale']) + ' %' if v['fourchette'] else 'Réexaminée le 04/12 : estimation inchangée') + ' (validé par Clément ; chiffre proposé par un modèle d’IA, non indépendant).')
                r['prochaine_action'] = 'Suivre les signaux de révision ; contrôler l’aperçu hébergé (Codex).'
            elif c == 'proposition de révision séparée':
                note(r, 'traitement_provisoire', 'Réserve « estimation en réexamen » affichée (décision de Clément du 29/11).')
                r['prochaine_action'] = 'Rechiffrage argumenté par Opus pro, puis validation de Clément ; valeur affichée inchangée d’ici là.'
            elif c != 'défendable sur pièces':
                r['prochaine_action'] = 'Décision de Clément sur la proposition d’Opus pro (révision ou clarification séparée) ; aucune valeur changée sans son accord.'
        elif dim == 'acteur' and oid in a3:
            note(r, 'preuve_ou_lot', 'echanges/entrants/' + op + 'BASCULE-OPUS-A3-2026-11-29/PROPOSITION-PAR-LIGNE-427.csv')
            note(r, 'traitement_provisoire', 'Titulaires vérifiés sur source officielle datée (Opus pro, 29/11), appliqués à l’affichage ; non indépendant.')
        elif dim == 'affichage' and oid in faits:
            note(r, 'traitement_provisoire', 'Faits affichés corrigés sur pièces (Opus pro A1/A4, 29/11) ; probabilités inchangées.')


if __name__ == '__main__':
    rows = main()
    from collections import Counter
    c = Counter((r['type_objet'] + '/' + r['dimension'], r['etat_realisation']) for r in rows)
    for k in sorted(c):
        print(k[0], k[1], c[k])
