"""Passe ciblée sur l'Afrique du 5/12/2026 (Clément, 14 h 55 : l'absence de l'Afrique, « ce grand trou dans la donnée », mérite-t-elle d'être creusée ?).
Copie de veille-2026-12-05-monde/integrer_monde.py. Deuxième passe mondiale du 5/12/2026 (demande de Clément, 12 h 34).
Première passe : chasse Chine et Asie du 5/12/2026 (demande de Clément, 12 h 11) : publications chinoises, japonaises, coréennes, indiennes, singapouriennes
et régionales sur la bascule du code, l'emploi et la politique de l'IA. Trois lots (A Chine code, B Chine travail et politique, C reste de l'Asie),
lus en source primaire par des agents de recherche ; passages contrôlés mot pour mot dans pieces/.
Copie de veille-2026-12-05-nuit7/integrer_nuit7.py (fusion des trois lots, chemins des pièces par lot, liens « documente/contredit » acceptés).
Idempotent. Aucune probabilité, aucun rang ni verdict modifié (contrôlé par assertion).
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-05-afrique/integrer_afrique.py --cap . [--ecrire]
"""
import argparse, collections, csv, html, importlib.util, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
DATE = '2026-12-05'
FAM = 'AFRIQUE-2026-12-05'
LOTS = ('lot-H', 'lot-I')
# Déjà versés par la passe MONDE2 du même jour sous une autre URL : non réintégrés, cités sous leur numéro existant.
DOUBLONS = {'DOC-AFR-I1': 'DOC-VEI-0355', 'DOC-AFR-H1': 'DOC-VEI-0360'}
COUVERT = ['CESAO-OIT', 'ITCEQ Tunisie', 'ITIDA Égypte', 'Stratégie IA de l\'Égypte', 'BCEAO', 'Bank Al-Maghrib', 'Policy Center for the New South', 'OIF',
           'Banque mondiale (Africa Economic Update)', 'Harambee', 'GIZ-Briter', 'Stratégie IA du Nigeria', 'GSMA', 'CIPIT Strathmore']
LIMITES = ('Passe Afrique du 05/12/2026 : aucun institut statistique ni banque centrale africains lus ne publient de mesure de l\'usage de l\'IA ou de son effet '
           'sur l\'emploi (HCP, INS Tunisie, ANSD, Stats SA, SARB, NBS et CBN Nigeria) ; Afrobarometer sans question IA ; premier module IA de Research ICT Africa non publié ; '
           'FMI (21/07/2026), CEA, KNBS, BAD (novembre 2026) bloqués ; usage de l\'IA générative mesuré seulement par la télémétrie de Microsoft reprise par la Banque mondiale.')
LIEN = {'documente': 'renforce', 'contredit': 'fragilise'}
# Ressources attendues que ce lot rend acquises (titre exact -> nouveau statut)
ACQUISES = {}
spec = importlib.util.spec_from_file_location('base', ICI + '../veille-2026-12-01/integrer.py')
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
norm, cle_url, cle_nom, slug, j = B.norm, B.cle_url, B.cle_nom, B.slug, B.j


def lire(path):
    src = open(path, encoding='utf-8', newline='').read()
    r = list(csv.DictReader(io.StringIO(src), delimiter=';'))
    return src, next(csv.reader(io.StringIO(src), delimiter=';')), r


def ecrire_csv(path, champs, rows, src):
    nl = '\r\n' if '\r\n' in src else '\n'
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=';', extrasaction='ignore', lineterminator=nl); w.writeheader(); w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--cap', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    CAP = os.path.abspath(a.cap) + '/'; EXP = CAP + 'bascule-ia/dist/exports-v13/'
    R = {'documents': [], 'acteurs': [], 'relations': [], 'ressources_attendues': [], 'canaux_veille': [], 'inaccessibles': [], 'contradictions': [], 'suivi': [], 'bilan': []}
    for lot in LOTS:
        f = ICI + lot + '/resultats/' + lot + '.json'
        if not os.path.exists(f):
            print('absent :', lot); continue
        r = json.load(open(f, encoding='utf-8'))
        r['documents'] = [d for d in r.get('documents') or [] if d['id'] not in DOUBLONS]
        for c in r.get('contradictions') or []:
            c['sources'] = [DOUBLONS.get(x, x) for x in c.get('sources') or []]
        for d in r.get('documents') or []:
            for x in (d.get('donnees_quantitatives') or []) + (d.get('conclusions_principales') or []):
                x['fichier_local'] = lot + '/' + (x.get('fichier_local') or 'pieces/absent')
            for s in d.get('scenarios_associes') or []:
                s['lien'] = LIEN.get(s['lien'], s['lien'])
        for k in R:
            v = r.get(k) or []
            R[k] += v if isinstance(v, list) else [v]
    R['bilan'] = ' '.join(R['bilan'])
    sc_ids = {s['id'] for s in json.load(open(CAP + 'docs/pro/bascule-ia/scenarios-top100.json', encoding='utf-8'))['entries']}
    cache = {}

    def passage_ok(p, f):
        if not p or len(p.strip()) < 6:
            return None
        chemin = ICI + f
        if chemin not in cache:
            cache[chemin] = norm(open(chemin, encoding='utf-8').read()) if os.path.isfile(chemin) else ''
        return bool(cache[chemin]) and norm(p) in cache[chemin]

    T = {}
    for t in ('documents', 'donnees_quantitatives', 'documents_scenarios', 'acteurs_connaissances', 'acteurs_relations', 'veille_ressources_attendues', 'veille_canaux', 'veille_inaccessibles', 'contradictions', 'acteurs'):
        T[t] = lire(EXP + t + '.csv')
    act_exist = {r['acteur']: r for r in T['acteurs'][2]}
    urls = {cle_url(r['url']) for r in T['documents'][2] if r['url']}
    n = max(int(r['document'].split('-')[-1]) for r in T['documents'][2])
    controle = collections.Counter(); rejets = []; alias = {}; ajout = collections.defaultdict(list)
    # acteurs nouveaux
    for x in R['acteurs']:
        cid = 'ACT-VEI-' + slug(x['nom'])
        assert cid not in act_exist, cid
        alias[x['id']] = cid
        ajout['acteurs'].append({'acteur': cid, 'role': x['nom'], 'institution': x.get('rattachement') or x['nom'], 'niveau': x.get('nature', ''),
            'competence_formelle': '', 'levier_ou_decision_disponible': x.get('role_ecosysteme_ia', ''), 'pouvoir_reel_et_contraintes': '',
            'actes_documentes': j([c.get('titre_intervention') or c.get('evenement') for c in x.get('conferences_interventions') or []]),
            'personnes_affectees_non_representees': '', 'ce_qui_n_est_pas_etabli': 'Fiche issue de la passe Afrique du 5 décembre 2026 : compétence formelle et pouvoir réel non examinés.',
            'date_de_verification': DATE})
        src = x.get('source_identification') or {}
        ajout['acteurs_connaissances'].append({'acteur': cid, 'nom': x['nom'], 'deja_au_registre': 'non', 'nature': x.get('nature', ''), 'pays_perimetre': x.get('pays_perimetre', ''),
            'rattachement': x.get('rattachement', ''), 'role_ecosysteme_ia': x.get('role_ecosysteme_ia', ''), 'domaines_expertise': j(x.get('domaines_expertise')),
            'publications_principales': j(['%s (%s) %s' % (p['titre'], p['date'], p['url']) for p in x.get('publications_principales') or []]), 'donnees_produites': '',
            'conferences_interventions': j(['%s, %s : %s' % (c['evenement'], c['date'], c['titre_intervention']) for c in x.get('conferences_interventions') or []]),
            'financement_documente': '', 'positions_publiques': '', 'desaccords_documentes': '', 'scenarios_associes': '', 'site_officiel': x.get('site_officiel', ''),
            'canaux_suivi': j(['%s : %s' % (c['type'], c['url']) for c in x.get('canaux_suivi') or []]), 'source_identification': src.get('url', ''), 'date_source': src.get('date', ''),
            'familles_de_veille': FAM, 'date_de_verification': DATE})
    act = lambda i: alias.get(i) or (i if i in act_exist else '')
    for d in R['documents']:
        if d['url'] and cle_url(d['url']) in urls:
            controle['document déjà présent, ignoré'] += 1; continue
        n += 1; did = 'DOC-VEI-%04d' % n; alias[d['id']] = did
        for qd in d.get('donnees_quantitatives') or []:
            ok = passage_ok(qd['passage'], qd['fichier_local']); controle['donnée : passage ' + ('retrouvé' if ok else 'non retrouvé')] += 1
            if not ok:
                rejets.append((did, qd['passage'])); continue
            ajout['donnees_quantitatives'].append({'document': did, 'grandeur': qd['grandeur'], 'valeur': qd['valeur'], 'unite': qd['unite'], 'territoire': qd['territoire'],
                'periode': qd['periode'], 'nature': qd['nature'], 'passage': qd['passage'], 'passage_verifie': 'oui'})
        concl = []
        for c in d.get('conclusions_principales') or []:
            ok = passage_ok(c['passage'], c['fichier_local']); controle['conclusion : passage ' + ('retrouvé' if ok else 'non retrouvé')] += 1
            if not ok:
                rejets.append((did, c['passage'])); continue
            concl.append('[%s] %s' % (c['nature'], c['texte']))
        liens = [s for s in d.get('scenarios_associes') or [] if s['id'] in sc_ids]
        for s in liens:
            ajout['documents_scenarios'].append({'document': did, 'scenario': s['id'], 'lien': s['lien'], 'explication': s['explication']})
        ajout['documents'].append({'document': did, 'titre': d['titre'], 'auteurs': j(d.get('auteurs')), 'institutions': j(d.get('institutions')), 'date_publication': d.get('date_publication', ''),
            'url': d.get('url', ''), 'doi': d.get('doi', ''), 'type': d.get('type', ''), 'langue': d.get('langue', ''), 'perimetre_geographique': d.get('perimetre_geographique', ''),
            'methodologie': d.get('methodologie', ''), 'population_etudiee': d.get('population_etudiee', ''), 'conclusions_principales': j(concl),
            'limites_methodologiques': d.get('limites_methodologiques', ''), 'incertitudes': d.get('incertitudes', ''), 'sources_contradictoires': '',
            'acteurs_associes': j(sorted({act(x) for x in d.get('acteurs_associes') or [] if act(x)})), 'scenarios_associes': j(sorted({s['id'] for s in liens})),
            'statut_acces': d.get('statut_acces', ''), 'transcription': d.get('transcription', ''), 'conditions_reutilisation': d.get('conditions_reutilisation', ''),
            'date_derniere_verification': DATE, 'familles_de_veille': FAM, 'sha256_piece': ''})
    for r in R.get('relations') or []:
        ajout['acteurs_relations'].append({'de': act(r['de']), 'type': r['type'], 'vers': act(r['vers']), 'source': r['source'], 'passage': r['passage'], 'date_de_verification': DATE})
    for x in R.get('ressources_attendues') or []:
        ajout['veille_ressources_attendues'].append({'titre': x['titre'], 'date_attendue': x['date_attendue'], 'canal': x['canal'], 'url_a_surveiller': x['url_a_surveiller'],
            'statut': 'attendue (non acquise)', 'famille_de_veille': FAM, 'date_de_verification': DATE})
    for x in R.get('canaux_veille') or []:
        ajout['veille_canaux'].append({'acteur': act(x['acteur']) or x['acteur'], 'type': x['type'], 'url': x['url'], 'famille_de_veille': FAM})
    for x in R.get('inaccessibles') or []:
        ajout['veille_inaccessibles'].append({'url': x['url'], 'cause': x.get('cause') or x.get('raison', ''), 'famille_de_veille': FAM, 'date': DATE})
    for x in R.get('contradictions') or []:
        ajout['contradictions'].append({'hypothese': x.get('hypothese') or x['texte'], 'pour': j(x.get('pour') or []), 'contre': j(x.get('contre') or []), 'sources': j([alias.get(s, s) for s in x['sources'] if s in alias or not s.startswith('DOC-ASIE')]), 'famille_de_veille': FAM})
    print(json.dumps({'ajouts': {k: len(v) for k, v in ajout.items()}, 'controle': controle, 'rejets': rejets}, ensure_ascii=False, indent=1))
    if not a.ecrire:
        return
    if not ajout['documents']:
        print('Lot déjà intégré : rien à écrire.'); return
    assert not rejets
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8'), delimiter=';'))
    for t, rows in ajout.items():
        src, champs, anciens = T[t]
        tout = anciens + rows
        ecrire_csv(EXP + t + '.csv', champs, tout, src)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';').writerows(dico)
    src, champs, anciens = lire(EXP + 'veille_ressources_attendues.csv')
    for r in anciens:
        if r['titre'] in ACQUISES:
            r['statut'] = ACQUISES[r['titre']]; r['date_de_verification'] = DATE
    ecrire_csv(EXP + 'veille_ressources_attendues.csv', champs, anciens, src)
    # JSON pour les agents
    K = CAP + 'bascule-ia/dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for r in k.get('veille_ressources_attendues', []):
        if r.get('titre') in ACQUISES:
            r['statut'] = ACQUISES[r['titre']]; r['date_de_verification'] = DATE
    for t, rows in ajout.items():
        cle = 'acteurs_nouveaux' if t == 'acteurs' else t
        k[cle] = k.get(cle, []) + rows
    k['meta']['familles'] = sorted(set(k['meta']['familles']) | {FAM})
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': R['bilan'], 'controle_des_passages': controle})
    k.setdefault('trois_echelles', {})[FAM] = R.get('trois_echelles')
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=list)
    enrichir(CAP, ajout, R.get('suivi') or [])
    json.dump({'controle': controle, 'rejets': rejets, 'alias': alias}, open(ICI + 'CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def enrichir(CAP, ajout, suivi):
    docs = {d['document']: d for d in ajout['documents']}
    P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    suivis = {x['scenario'] for x in suivi}
    verdict = lambda e: [t.get('verdict') for t in e.get('tracking') or []][-1:]
    rangs = {e['id']: (e.get('rank'), e.get('status'), json.dumps(verdict(e)), json.dumps(e.get('probability', None)), '' if e['id'] in suivis else json.dumps(e.get('tracking', None))) for e in data['entries']}
    enrichis = {}
    for e in data['entries']:
        L = [(l, docs[l['document']]) for l in ajout['documents_scenarios'] if l['scenario'] == e['id'] and docs[l['document']]['statut_acces'].startswith('acquis')]
        if not L:
            continue
        connus = {s.get('url') for s in (e.get('primary_sources') or []) + (e.get('secondary_sources') or [])}
        aj = {'secondary_sources': [], 'signals': [], 'counterevidence': []}
        for l, d in L:
            ref = '%s (%s, %s ; %s)' % (d['titre'], d['auteurs'] or d['institutions'] or 'auteur non précisé', d['date_publication'] or 'date non précisée', d['document'])
            txt = '%s · %s — %s' % (DATE, l['explication'], ref)
            if l['lien'] == 'renforce':
                aj['signals'].append(txt)
            elif l['lien'] == 'fragilise':
                aj['counterevidence'].append(txt)
            elif l['lien'] == 'nuance':
                aj['counterevidence'].append('%s · Nuance : %s — %s' % (DATE, l['explication'], ref))
            if d['url'] and d['url'] not in connus:
                connus.add(d['url'])
                aj['secondary_sources'].append({'url': d['url'], 'author': d['auteurs'] or d['institutions'], 'title': d['titre'], 'date': d['date_publication'],
                    'reading': 'primaire', 'consulted': DATE,
                    'note': 'Passe Afrique du 5 décembre 2026, lu en source primaire (%s) : %s. Fiche : exports-v13/documents.csv.' % (d['document'], {'renforce': 'renforce le scénario', 'fragilise': 'fragilise le scénario', 'nuance': 'nuance le scénario'}.get(l['lien'], 'documente le scénario'))})
        for kk, v in aj.items():
            if v:
                e[kk] = (e.get(kk) or []) + v
        if any(aj.values()):
            enrichis[e['id']] = aj
    E = {e['id']: e for e in data['entries']}
    for x in suivi:
        e = E[x['scenario']]
        if any(t.get('date') == x['date'] and t.get('source') == x['source'] for t in e.get('tracking') or []):
            continue
        assert x['verdict'] == verdict(e)[0], (x['scenario'], 'le verdict ne doit pas changer')
        e['tracking'] = (e.get('tracking') or []) + [{'date': x['date'], 'verdict': x['verdict'], 'observation': x['observation'], 'cap_indicator': None, 'source': x['source']}]
    resume = ('Passe Afrique du 5 décembre 2026 (' + ', '.join(COUVERT) + ')'
              ', lu en source primaire : %d scénarios enrichis, %d sources secondaires, %d signaux, '
              '%d éléments contradictoires ou nuances, %d lignes de suivi datées. Aucun verdict, rang ni probabilité modifié.') % (
        len(enrichis), sum(len(v['secondary_sources']) for v in enrichis.values()), sum(len(v['signals']) for v in enrichis.values()), sum(len(v['counterevidence']) for v in enrichis.values()), len(suivi))
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': 'Claude (Anthropic), passe Afrique du 5/12/2026 (demande de Clément) par PR', 'summary': resume})
    sw = data.get('sweep') or {}
    data['sweep'] = {**sw, 'date': DATE, 'by': 'Claude (Anthropic), passe Afrique du 5/12/2026 (demande de Clément) par PR',
                     'covered': sorted(set(sw.get('covered') or []) | set(COUVERT)),
                     'result': resume,
                     'limits': (sw.get('limits') or '') + ' ' + LIMITES}
    assert {e['id']: (e.get('rank'), e.get('status'), json.dumps(verdict(e)), json.dumps(e.get('probability', None)), '' if e['id'] in suivis else json.dumps(e.get('tracking', None))) for e in data['entries']} == rangs
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = 0
    for sid, aj in enrichis.items():
        for rel in ('bascule-ia/dist/scenarios/', 'bascule-ia/dist/en/scenarios/'):
            f = CAP + rel + sid.lower() + '.html'
            if not os.path.exists(f):
                continue
            h = open(f, encoding='utf-8').read(); h0 = h
            for titre, champ in (('Signaux à surveiller', 'signals'), ('Signals to watch', 'signals'), ('Éléments contradictoires', 'counterevidence'), ('Counterevidence', 'counterevidence')):
                if not aj[champ] or ('<h3>%s</h3>' % titre) not in h:
                    continue
                bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in aj[champ])
                h2 = re.sub(r'(<h3>' + re.escape(titre) + r'</h3>)<p class="fnote">[^<]*</p>', lambda m: m.group(1) + bloc, h, count=1)
                if h2 == h:
                    # bloc déjà rempli : ajouter après le dernier paragraphe de la section
                    i = h.find('<h3>%s</h3>' % titre) + len('<h3>%s</h3>' % titre)
                    fin = min([x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0])
                    h2 = h[:fin] + bloc + h[fin:]
                h = h2
            src = ''.join('<div class="tracking"><p><a href="' + html.escape(s['url'], quote=True) + '" target="_blank" rel="noopener">' + html.escape(' · '.join(str(s[k]) for k in ('author', 'title', 'date') if s.get(k)), quote=True) + '</a></p><p class="fnote">'
                          + ('Reading status: ' if '/en/' in f else 'Lecture : ') + html.escape(s['reading']) + ' · ' + ('Consulted: ' if '/en/' in f else 'Consultation : ') + DATE + '</p><p class="fnote">' + html.escape(s['note'], quote=True) + '</p></div>'
                          for s in aj['secondary_sources'])
            if src:
                for h2t in ('<h2>Sources et attribution</h2>', '<h2>Sources and attribution</h2>'):
                    i = h.find(h2t)
                    if i >= 0:
                        jj = h.find('</section>', i); kk = h.rfind('<p class="notice">Detailed source observations', i, jj)
                        cut = kk if kk >= 0 else jj
                        h = h[:cut] + src + h[cut:]
                        break
            if h != h0:
                open(f, 'w', encoding='utf-8').write(h); pages += 1
    print(json.dumps({'scenarios_enrichis': sorted(enrichis), 'pages_modifiees': pages}, ensure_ascii=False))


if __name__ == '__main__':
    main()
