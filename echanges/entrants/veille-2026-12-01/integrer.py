"""Intègre les résultats de la veille de décembre 2026 dans Bascule IA (dépôt CAP).

Lit /home/user/bascule_paquet/veille-2026-12/resultats/*.json, vérifie chaque passage dans sa pièce,
déduplique documents et acteurs, attribue des identifiants stables, puis écrit :
  - bascule-ia/dist/exports-v13/ : documents.csv, donnees_quantitatives.csv, documents_scenarios.csv,
    acteurs.csv (lignes ajoutées), acteurs_connaissances.csv, acteurs_relations.csv,
    veille_ressources_attendues.csv, veille_canaux.csv ; RELATIONS.csv, DICTIONNAIRE-DES-CHAMPS.csv et _fichiers.json mis à jour ;
  - bascule-ia/dist/data/connaissances.json (tout, pour les agents) ;
  - bascule-ia/echanges/entrants/veille-2026-12-01/ : résultats bruts, contrôle, pieces/ (non exportées au dépôt public).
Usage : python3 -I integrer.py --cap <dépôt de travail> [--ecrire]
"""
import argparse, csv, glob, hashlib, io, json, os, re, shutil, sys, unicodedata, collections

V = '/home/user/bascule_paquet/veille-2026-12/'
# Fusions décidées à la relecture (clé de nom normalisée -> clé canonique ou acteur existant)
FUSIONS = [
    ('laboratoire de l innovation et du futur du travail', 'lift laboratoire de l innovation et du futur du travail'),
    ('lift laboratoire de l innovation', 'lift laboratoire de l innovation et du futur du travail'),
    ('fmi departement europe', 'fonds monetaire international fmi'),
    ('fonds monetaire international', 'fonds monetaire international fmi'),
    ('banque des reglements internationaux', 'ACT-FIN-BRI'),
    ('organisation de cooperation et de developpement economiques', 'ocde organisation de cooperation et de developpement economiques'),
    ('ocde', 'ocde organisation de cooperation et de developpement economiques'),
]
DATE = '2026-12-01'


def norm(s):
    s = unicodedata.normalize('NFKC', s or '').replace('’', "'").replace(' ', ' ').replace('«', '"').replace('»', '"').replace('“', '"').replace('”', '"')
    return re.sub(r'[\s\-­]+', '', s).lower()


_cache = {}
def texte(chemin):
    if not chemin:
        return ''
    c = str(chemin).split(' (')[0].strip()
    cands = [c] if c.startswith('/') else glob.glob(V + 'sources/**/' + os.path.basename(c), recursive=True)
    out = ''
    for p in cands:
        for q in (p, re.sub(r'\.(pdf|html?|json|xml)$', '.txt', p)):
            if q in _cache:
                out += _cache[q]
            elif os.path.isfile(q) and q.endswith(('.txt', '.csv', '.json', '.md', '.vtt', '.srt', '.xml', '.html', '.htm')):
                _cache[q] = norm(open(q, encoding='utf-8', errors='replace').read())
                out += _cache[q]
    return out


def passage_ok(passage, fichier):
    if not passage or len(passage.strip()) < 6:
        return None
    t = texte(fichier)
    if not t:
        return False
    fr = [x for x in re.split(r'\s*\[…\]\s*|\s*\[\.\.\.\]\s*|\s*…\s*|\s*\.\.\.\s*', passage) if len(x.strip()) > 5]
    return bool(fr) and all(norm(x) in t for x in fr)


def cle_url(u):
    u = (u or '').strip().lower()
    u = re.sub(r'^https?://(www\.)?', '', u).rstrip('/')
    return re.sub(r'[?#].*$', '', u)


def cle_nom(n):
    n = unicodedata.normalize('NFKD', n or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', n).strip()


def slug(n, k=40):
    n = unicodedata.normalize('NFKD', n or '').encode('ascii', 'ignore').decode().upper()
    n = re.sub(r'[^A-Z0-9]+', '-', n).strip('-')
    return n[:k].strip('-')


def j(x):
    if x is None:
        return ''
    if isinstance(x, (list, tuple)):
        return ' | '.join(j(v) for v in x if v not in (None, ''))
    if isinstance(x, dict):
        return ' ; '.join('%s : %s' % (k, j(v)) for k, v in x.items() if v not in (None, '', []))
    return re.sub(r'\s+', ' ', str(x)).strip()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--cap', required=True); ap.add_argument('--ecrire', action='store_true')
    a = ap.parse_args()
    CAP = a.cap.rstrip('/') + '/'
    EXP = CAP + 'bascule-ia/dist/exports-v13/'
    R = {}
    for f in sorted(glob.glob(V + 'resultats/*.json')):
        try:
            R[os.path.basename(f)[:-5]] = json.load(open(f, encoding='utf-8'))
        except Exception as e:
            print('ILLISIBLE', f, e); continue
    sc_ids = {s['id'] for s in json.load(open(CAP + 'docs/pro/bascule-ia/scenarios-top100.json', encoding='utf-8'))['entries']}
    act_exist = {r['acteur']: r for r in csv.DictReader(open(EXP + 'acteurs.csv', encoding='utf-8'), delimiter=';')}
    controle = collections.Counter(); rejets = []

    # ---------- documents ----------
    docs = {}; alias_doc = {}
    for fam, r in R.items():
        for d in r.get('documents') or []:
            k = cle_url(d.get('url')) or ('titre:' + cle_nom(d.get('titre')))
            if k in docs:
                alias_doc[d.get('id')] = docs[k]['id']; docs[k]['familles'].add(fam)
                for champ in ('donnees_quantitatives', 'conclusions_principales', 'scenarios_associes', 'acteurs_associes'):
                    docs[k][champ] = (docs[k].get(champ) or []) + (d.get(champ) or [])
                continue
            d = dict(d); d['familles'] = {fam}; d['id_origine'] = d.get('id'); docs[k] = d
    docs = list(docs.values())
    docs.sort(key=lambda d: (sorted(d['familles'])[0], d.get('id_origine') or ''))
    for i, d in enumerate(docs, 1):
        d['id'] = 'DOC-VEI-%04d' % i
        alias_doc[d['id_origine']] = d['id']

    # ---------- acteurs ----------
    nomidx = {cle_nom(v['role']): k for k, v in act_exist.items()}
    nomidx.update({cle_nom(v['institution']): k for k, v in act_exist.items() if v.get('institution')})
    acteurs = {}; alias_act = {}
    for fam, r in R.items():
        for x in r.get('acteurs') or []:
            xid = x.get('id') or ''
            if xid in act_exist:
                cible = xid
            else:
                cible = nomidx.get(cle_nom(x.get('nom')))
            if cible:  # acteur déjà au registre : la fiche de connaissance s'y rattache
                alias_act[xid] = cible
                f = acteurs.setdefault(cible, {'id': cible, 'existant': True, 'nom': act_exist[cible]['role'], 'familles': set(), 'fiches': []})
                f['familles'].add(fam); f['fiches'].append(x); continue
            k = cle_nom(x.get('nom'))
            if not k:
                continue
            for motif, vers in FUSIONS:
                if k.startswith(motif):
                    if vers.startswith('ACT-') and vers in act_exist:
                        cible = vers; break
                    k = vers; break
            else:
                cible = None
            if cible:
                alias_act[xid] = cible
                f = acteurs.setdefault(cible, {'id': cible, 'existant': True, 'nom': act_exist[cible]['role'], 'familles': set(), 'fiches': []})
                f['familles'].add(fam); f['fiches'].append(x); continue
            f = acteurs.setdefault('nom:' + k, {'id': None, 'existant': False, 'nom': x.get('nom'), 'familles': set(), 'fiches': []})
            f['familles'].add(fam); f['fiches'].append(x); alias_act[xid] = 'nom:' + k
    pris = set(act_exist)
    for k, f in acteurs.items():
        if f['existant']:
            continue
        for x in f['fiches']:
            if 'nom:' + cle_nom(x.get('nom')) == k:
                f['nom'] = x.get('nom'); break
        base = 'ACT-VEI-' + slug(f['nom'])
        i, cid = 2, base
        while cid in pris:
            cid = '%s-%d' % (base, i); i += 1
        pris.add(cid); f['id'] = cid
    for k, v in list(alias_act.items()):
        if v.startswith('nom:'):
            alias_act[k] = acteurs[v]['id']

    def act_id(x):
        if x in act_exist:
            return x
        return alias_act.get(x) or (acteurs.get('nom:' + cle_nom(x)) or {}).get('id') or ''

    # ---------- tables ----------
    T = collections.defaultdict(list)
    for d in docs:
        for q in d.get('donnees_quantitatives') or []:
            ok = passage_ok(q.get('passage'), q.get('fichier_local') or d.get('fichier_local'))
            controle['donnée : passage ' + {True: 'retrouvé', False: 'non retrouvé', None: 'absent'}[ok]] += 1
            if ok is False:
                rejets.append((d['id'], 'donnée', q.get('passage', '')[:80])); continue
            T['donnees_quantitatives'].append({'document': d['id'], 'grandeur': j(q.get('grandeur')), 'valeur': j(q.get('valeur')), 'unite': j(q.get('unite')),
                'territoire': j(q.get('territoire')), 'periode': j(q.get('periode')), 'nature': j(q.get('nature')),
                'passage': j(q.get('passage')), 'passage_verifie': 'oui' if ok else 'non (aucun passage fourni)'})
        concl = []
        for c in d.get('conclusions_principales') or []:
            ok = passage_ok(c.get('passage'), c.get('fichier_local') or d.get('fichier_local'))
            controle['conclusion : passage ' + {True: 'retrouvé', False: 'non retrouvé', None: 'absent'}[ok]] += 1
            if ok is False:
                rejets.append((d['id'], 'conclusion', c.get('passage', '')[:80])); continue
            concl.append('[%s] %s' % (c.get('nature', 'nature non précisée'), j(c.get('texte'))))
        d['_concl'] = concl
        for s in d.get('scenarios_associes') or []:
            if s.get('id') in sc_ids:
                T['documents_scenarios'].append({'document': d['id'], 'scenario': s['id'], 'lien': j(s.get('lien')), 'explication': j(s.get('explication'))})
        T['documents'].append({'document': d['id'], 'titre': j(d.get('titre')), 'auteurs': j(d.get('auteurs')), 'institutions': j(d.get('institutions')),
            'date_publication': j(d.get('date_publication')), 'url': j(d.get('url')), 'doi': j(d.get('doi')), 'type': j(d.get('type')),
            'langue': j(d.get('langue')), 'perimetre_geographique': j(d.get('perimetre_geographique')), 'methodologie': j(d.get('methodologie')),
            'population_etudiee': j(d.get('population_etudiee')), 'conclusions_principales': j(concl), 'limites_methodologiques': j(d.get('limites_methodologiques')),
            'incertitudes': j(d.get('incertitudes')), 'sources_contradictoires': j(d.get('sources_contradictoires')),
            'acteurs_associes': j(sorted({act_id(x) for x in d.get('acteurs_associes') or [] if act_id(x)})),
            'scenarios_associes': j(sorted({s.get('id') for s in d.get('scenarios_associes') or [] if s.get('id') in sc_ids})),
            'statut_acces': j(d.get('statut_acces')), 'transcription': j(d.get('transcription')), 'conditions_reutilisation': j(d.get('conditions_reutilisation')),
            'date_derniere_verification': j(d.get('date_derniere_verification') or DATE), 'familles_de_veille': j(sorted(d['familles'])), 'sha256_piece': j(d.get('sha256'))})
    for f in acteurs.values():
        x0 = f['fiches'][0]
        fusion = lambda champ: [v for x in f['fiches'] for v in (x.get(champ) or [])]
        def un(champ):
            for x in f['fiches']:
                if x.get(champ):
                    return x.get(champ)
            return ''
        if not f['existant']:
            nat = un('nature')
            T['acteurs_nouveaux'].append({'acteur': f['id'], 'role': j(f['nom']), 'institution': j(un('rattachement') or f['nom']), 'niveau': j(nat),
                'competence_formelle': '', 'levier_ou_decision_disponible': j(un('role_ecosysteme_ia')), 'pouvoir_reel_et_contraintes': '',
                'actes_documentes': j([c.get('titre_intervention') or c.get('evenement') for c in fusion('conferences_interventions')][:6]),
                'personnes_affectees_non_representees': '', 'ce_qui_n_est_pas_etabli': 'Fiche issue de la veille du 1er décembre 2026 : compétence formelle et pouvoir réel non examinés.',
                'date_de_verification': DATE})
        src = un('source_identification') or {}
        T['acteurs_connaissances'].append({'acteur': f['id'], 'nom': j(f['nom']), 'deja_au_registre': 'oui' if f['existant'] else 'non', 'nature': j(un('nature')),
            'pays_perimetre': j(un('pays_perimetre')), 'rattachement': j(un('rattachement')), 'role_ecosysteme_ia': j(un('role_ecosysteme_ia')),
            'domaines_expertise': j(sorted(set(map(str, fusion('domaines_expertise'))))), 'publications_principales': j([('%s (%s) %s' % (p.get('titre'), p.get('date'), p.get('url'))) for p in fusion('publications_principales')][:8]),
            'donnees_produites': j(fusion('donnees_produites')[:8]), 'conferences_interventions': j([('%s, %s : %s' % (c.get('evenement'), c.get('date'), c.get('titre_intervention'))) for c in fusion('conferences_interventions')][:8]),
            'financement_documente': j(un('financement_documente')), 'positions_publiques': j([p.get('texte') for p in fusion('positions_publiques')][:5]),
            'desaccords_documentes': j(fusion('desaccords_documentes')), 'scenarios_associes': j(sorted({s for s in fusion('scenarios_associes') if isinstance(s, str) and s in sc_ids})),
            'site_officiel': j(un('site_officiel')), 'canaux_suivi': j([('%s : %s' % (c.get('type'), c.get('url'))) for c in fusion('canaux_suivi')]),
            'source_identification': j(src.get('url') if isinstance(src, dict) else src), 'date_source': j(src.get('date') if isinstance(src, dict) else ''),
            'familles_de_veille': j(sorted(f['familles'])), 'date_de_verification': DATE})
    vus = set()
    for fam, r in R.items():
        for rel in r.get('relations') or []:
            de, vers = act_id(rel.get('de')), act_id(rel.get('vers'))
            if not de or not vers or de == vers or not rel.get('source'):
                controle['relation écartée (acteur inconnu ou sans source)'] += 1; continue
            k = (de, rel.get('type'), vers)
            if k in vus:
                continue
            vus.add(k)
            T['acteurs_relations'].append({'de': de, 'type': j(rel.get('type')), 'vers': vers, 'source': j(rel.get('source')), 'passage': j(rel.get('passage')), 'date_de_verification': DATE})
        for x in r.get('ressources_attendues') or []:
            T['veille_ressources_attendues'].append({'titre': j(x.get('titre')), 'date_attendue': j(x.get('date_attendue')), 'canal': j(x.get('canal')),
                'url_a_surveiller': j(x.get('url_a_surveiller')), 'statut': 'attendue (non acquise)', 'famille_de_veille': fam, 'date_de_verification': DATE})
        for x in r.get('canaux_veille') or []:
            T['veille_canaux'].append({'acteur': act_id(x.get('acteur')) or j(x.get('acteur')), 'type': j(x.get('type')), 'url': j(x.get('url')), 'famille_de_veille': fam})
        for x in r.get('inaccessibles') or []:
            T['veille_inaccessibles'].append({'url': j(x.get('url')), 'cause': j(x.get('cause')), 'famille_de_veille': fam, 'date': DATE})
        for x in r.get('contradictions') or []:
            T['contradictions'].append({'hypothese': j(x.get('hypothese')), 'pour': j(x.get('pour')), 'contre': j(x.get('contre')), 'sources': j(x.get('sources')), 'famille_de_veille': fam})
        for x in r.get('scenarios_emergents') or []:
            T['scenarios_emergents'].append({'titre': j(x.get('titre')), 'description': j(x.get('description')), 'pourquoi_absent': j(x.get('pourquoi_absent_du_referentiel')),
                'sources': j(x.get('sources')), 'scenarios_voisins': j(x.get('scenarios_voisins')), 'famille_de_veille': fam, 'statut': 'proposé, non intégré au référentiel'})
    # dédoublonnage simple
    for t, cle in (('veille_canaux', ('url',)), ('veille_ressources_attendues', ('titre', 'url_a_surveiller'))):
        seen = set(); out = []
        for row in T[t]:
            k = tuple(cle_url(row[c]) if c.startswith('url') else cle_nom(row[c]) for c in cle)
            if k in seen:
                continue
            seen.add(k); out.append(row)
        T[t] = out
    print(json.dumps({'familles': list(R), 'documents': len(T['documents']), 'donnees': len(T['donnees_quantitatives']), 'liens_doc_sc': len(T['documents_scenarios']),
        'acteurs_nouveaux': len(T['acteurs_nouveaux']), 'fiches_connaissance': len(T['acteurs_connaissances']), 'relations': len(T['acteurs_relations']),
        'attendues': len(T['veille_ressources_attendues']), 'canaux': len(T['veille_canaux']), 'inaccessibles': len(T['veille_inaccessibles']),
        'contradictions': len(T['contradictions']), 'emergents': len(T['scenarios_emergents']), 'controle': controle, 'rejets': len(rejets)}, ensure_ascii=False, indent=1, default=list))
    json.dump({'tables': T, 'controle': controle, 'rejets': rejets, 'alias_doc': alias_doc, 'alias_act': alias_act}, open(V + '_integration.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=list)
    if not a.ecrire:
        return
    ecrire(CAP, T, R, controle, rejets)


def wcsv(path, rows, champs):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=';', extrasaction='ignore'); w.writeheader(); w.writerows(rows)


def ecrire(CAP, T, R, controle, rejets):
    EXP = CAP + 'bascule-ia/dist/exports-v13/'
    # acteurs.csv : ajout des nouveaux, sans toucher aux lignes existantes
    src = open(EXP + 'acteurs.csv', encoding='utf-8', newline='').read()
    champs = next(csv.reader(io.StringIO(src), delimiter=';'))
    buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=champs, delimiter=';', extrasaction='ignore', lineterminator='\n' if src.endswith('\n') and '\r\n' not in src else '\r\n')
    w.writerows(T['acteurs_nouveaux'])
    open(EXP + 'acteurs.csv', 'w', encoding='utf-8', newline='').write(src + ('' if src.endswith('\n') else '\n') + buf.getvalue())
    TABLES = {
        'documents.csv': ('documents', 'Base documentaire de la veille : une ligne par ressource (rapport, article, vidéo, programme…), avec provenance, nature, accès et liens.'),
        'donnees_quantitatives.csv': ('donnees_quantitatives', 'Données quantitatives extraites des documents, avec nature (statistique, expérimentation, projection) et passage vérifié.'),
        'documents_scenarios.csv': ('documents_scenarios', 'Liens entre documents et scénarios prospectifs (renforce, fragilise, documente).'),
        'acteurs_connaissances.csv': ('acteurs_connaissances', 'Fiche de connaissance des acteurs : nature, rattachement, expertise, publications, interventions, canaux de suivi.'),
        'acteurs_relations.csv': ('acteurs_relations', 'Relations sourcées entre acteurs (affiliation, copublication, programme commun…). Une participation commune ne vaut ni proximité ni influence.'),
        'veille_ressources_attendues.csv': ('veille_ressources_attendues', 'Ressources annoncées mais non encore acquises (replays, rapports, transcriptions).'),
        'veille_canaux.csv': ('veille_canaux', 'Canaux permettant une veille durable (flux, pages de publications, chaînes, dépôts, calendriers).'),
        'veille_inaccessibles.csv': ('veille_inaccessibles', 'Sources inaccessibles lors de la veille et cause (accès refusé, payant, introuvable).'),
        'contradictions.csv': ('contradictions', 'Hypothèses confrontées aux sources : éléments pour et contre.'),
        'scenarios_emergents.csv': ('scenarios_emergents', 'Scénarios émergents proposés par la veille, non intégrés au référentiel tant qu’ils ne sont pas instruits.'),
    }
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8'), delimiter=';'))
    entete, lignes = dico[0], [l for l in dico[1:] if l and l[0] not in TABLES]
    for fichier, (t, desc) in TABLES.items():
        rows = T[t]; champs_t = list(rows[0]) if rows else ['vide']
        wcsv(EXP + fichier, rows, champs_t)
        fichiers[fichier] = {'champs': champs_t, 'lignes': len(rows), 'description': desc}
        for c in champs_t:
            lignes.append([fichier, desc, c, c.replace('_', ' '), str(len(rows))] + [''] * (len(entete) - 5))
    # nombre de lignes d'acteurs.csv
    n_act = sum(1 for _ in csv.DictReader(open(EXP + 'acteurs.csv', encoding='utf-8'), delimiter=';'))
    for l in lignes:
        if l[0] == 'acteurs.csv' and len(l) > 4:
            l[4] = str(n_act)
    if 'acteurs.csv' in fichiers and isinstance(fichiers['acteurs.csv'], dict) and 'lignes' in fichiers['acteurs.csv']:
        fichiers['acteurs.csv']['lignes'] = n_act
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(entete); w.writerows(lignes)
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rel = list(csv.reader(open(EXP + 'RELATIONS.csv', encoding='utf-8'), delimiter=';'))
    neuves = [
        ['documents.csv', 'acteurs_associes', 'plusieurs pour plusieurs', 'acteurs.csv', 'acteur', 'Liste séparée par « | ».'],
        ['documents.csv', 'scenarios_associes', 'plusieurs pour plusieurs', 'referentiel/scenarios-top100.json', 'id', 'Liste séparée par « | ».'],
        ['donnees_quantitatives.csv', 'document', 'plusieurs pour un', 'documents.csv', 'document', ''],
        ['documents_scenarios.csv', 'document', 'plusieurs pour un', 'documents.csv', 'document', ''],
        ['documents_scenarios.csv', 'scenario', 'plusieurs pour un', 'referentiel/scenarios-top100.json', 'id', ''],
        ['acteurs_connaissances.csv', 'acteur', 'un pour un', 'acteurs.csv', 'acteur', 'Fiche de connaissance, pour les acteurs existants comme pour les nouveaux (ACT-VEI-…).'],
        ['acteurs_relations.csv', 'de', 'plusieurs pour un', 'acteurs.csv', 'acteur', ''],
        ['acteurs_relations.csv', 'vers', 'plusieurs pour un', 'acteurs.csv', 'acteur', ''],
        ['veille_canaux.csv', 'acteur', 'plusieurs pour un', 'acteurs.csv', 'acteur', 'Vide ou nom libre si l’acteur n’est pas au registre.'],
    ]
    ent = rel[0]; corps = [l for l in rel[1:] if l and l[0] not in TABLES]
    corps += [n + [''] * (len(ent) - len(n)) for n in neuves]
    with open(EXP + 'RELATIONS.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(ent); w.writerows(corps)
    # JSON complet pour les agents
    meta = {'nom': 'Base de connaissances de la veille Bascule IA', 'date': DATE, 'familles': sorted(R),
            'regles': ['Une ressource attendue n’est pas acquise.', 'Une prédiction n’est pas un fait : chaque conclusion porte sa nature.',
                       'Exposition, automatisation de tâches et disparition d’emplois sont distinctes.', 'Une relation entre acteurs est sourcée ; une participation commune ne vaut ni proximité ni influence.',
                       'Les textes intégraux de tiers ne sont pas republiés : suivre leur URL.', 'Recherche déléguée à des agents Claude, contrôlée par Claude Opus : relecture non indépendante.'],
            'controle_des_passages': controle, 'passages_non_retrouves_ecartes': len(rejets), 'tables': {k: 'exports-v13/' + k for k in TABLES}}
    os.makedirs(CAP + 'bascule-ia/dist/data', exist_ok=True)
    json.dump({'meta': meta, **{t: T[t] for t, _ in TABLES.values()}, 'acteurs_nouveaux': T['acteurs_nouveaux'], 'trois_echelles': {f: r.get('trois_echelles') for f, r in R.items()}},
              open(CAP + 'bascule-ia/dist/data/connaissances.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=list)
    # entrants (privé pour les pièces)
    E = CAP + 'bascule-ia/echanges/entrants/veille-2026-12-01/'
    os.makedirs(E + 'resultats', exist_ok=True)
    for f in glob.glob(V + 'resultats/*.json'):
        shutil.copy2(f, E + 'resultats/')
    for f in glob.glob(V + 'briefs/*.md'):
        shutil.copy2(f, E)
    shutil.copy2(__file__, E + 'integrer.py')
    if os.path.isdir(E + 'pieces'):
        shutil.rmtree(E + 'pieces')
    man = []
    for f in sorted(glob.glob(V + 'sources/**/*', recursive=True)):
        if not os.path.isfile(f):
            continue
        rel = os.path.relpath(f, V + 'sources'); taille = os.path.getsize(f)
        joint = f.endswith('.txt')
        if joint:
            os.makedirs(os.path.dirname(E + 'pieces/' + rel), exist_ok=True); shutil.copy2(f, E + 'pieces/' + rel)
        man.append({'fichier': rel, 'octets': taille, 'sha256': hashlib.sha256(open(f, 'rb').read()).hexdigest(), 'joint': 'oui' if joint else 'non (original consulté à son URL ; seule son extraction texte est jointe)'})
    wcsv(E + 'MANIFESTE-PIECES.csv', man, ['fichier', 'octets', 'sha256', 'joint'])
    json.dump({'controle': controle, 'rejets': rejets}, open(E + 'CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=list)
    print('écrit')


if __name__ == '__main__':
    main()
