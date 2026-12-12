"""12/12/2026 : le « goût de recherche » expérimental des modèles mesuré contre des experts humains (TasteVal, P-Zero Research).
Point de départ : une capture Reddit (r/accelerate, « "Unverifiable" tasks won't stop AI progress - Benjamin Todd ») partagée par Clément.
Le graphique vient de TasteVal (page P-Zero Research mise à jour le 24/11/2026, article arXiv 2610.06824 d'octobre 2026). Les valeurs lues
seulement sur le graphique (GPT-6.2 Astra vers 5 fois, Fable 5.2, GPT-6 Astra…) ne sont pas reprises ; seuls les chiffres écrits par les
auteurs le sont. Passages contrôlés mot pour mot ; empreinte SHA-256 dans CONTROLE.json.
Fait deux choses, idempotentes : 1) verse le document dans la veille (exports-v13, connaissances.json) ; 2) relie les chiffres à SC-001 et
SC-005 (signaux, éléments contradictoires, sources) dans le référentiel et les pages FR ; les pages EN sont recréées ensuite par langues_en.py.
Aucune probabilité, aucun rang ni verdict modifié (assertion). Repris de veille-2026-12-10-open-weight.
Usage, depuis la racine de l'observatoire :
  python3 -I echanges/entrants/veille-2026-12-12-gout-recherche/integrer_gout_recherche.py --page <tasteval.html> --arxiv <abs-2610.06824.html> [--ecrire]
Puis : python3 -B echanges/outils/langues_en.py dist (traductions dans traduction/memoire-en.json).
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-12'
DATE_LONG = ('12 décembre 2026', '12 December 2026')
FAM = 'CAPACITES-IA-2026-12-12'
PAR = "Claude (Anthropic), vérification demandée par Clément le 12/12/2026, par PR"
U1 = 'https://pzeroresearch.com/work/tasteval/'
U2 = 'https://arxiv.org/abs/2610.06824'
LIM = ("8 tâches d'apprentissage automatique, rapides et peu coûteuses à vérifier, donc les plus faciles à optimiser pour les laboratoires ; "
       "référence humaine = meilleure tentative de 24 experts (au moins deux par tâche), sans chercheurs de tout premier rang ; ne mesure pas "
       "le choix des problèmes à étudier ; tâches non publiées (impossible à rejouer de l'extérieur) ; article non relu par des pairs ; "
       "sollicitation des modèles limitée, ce qui peut au contraire sous-estimer leur niveau.")

DOCS = [
    dict(cle='page', url=U1, titre="TasteVal: Measuring the Experimental Research Taste of AI Systems Against Human Experts",
         auteurs='Oliver Jaffe | Dane Sherburn', institutions='P-Zero Research', date_publication='2026-10-05',
         type="prépublication et page de résultats d'un organisme d'évaluation (non relue par des pairs)", langue='anglais', perimetre_geographique='mondial (modèles de pointe)',
         methodologie=("Banc d'essai de 8 tâches inédites de R&D en IA (curation de données de préentraînement, préentraînement et ajustement, modélisation "
                       "des préférences, robustesse aux requêtes adverses). Le modèle évalué conçoit les expériences et interprète les résultats ; un agent "
                       "de code fixe les exécute sur un GPU H100 (40 heures de GPU ou 120 heures au plus). Le « goût » est mesuré en efficacité de calcul : "
                       "un modèle qui atteint le score des experts avec deux fois moins de calcul expérimental a un multiplicateur de 2. 20 modèles sortis "
                       "de 2023 à 2026 ; référence = meilleure tentative de 24 experts récemment passés par OpenAI, Google DeepMind, NVIDIA, Microsoft Research."),
         conclusions=("[mesuré] Opus 5.5 dépasse la référence experte : multiplicateur de calcul de 2,3 (intervalle de confiance à 95 % : 1,15 à 4,37), "
                      "pour environ 1/30 du coût moyen d'une tentative d'expert. [mesuré] Le multiplicateur des modèles de pointe double environ tous les "
                      "3,0 mois depuis décembre 2025 (1,7 à 5,0), contre tous les 14 mois de 2023 à décembre 2025. [mesuré] Mesurée en performance finale "
                      "normalisée, la progression ne montre pas de rupture de tendance (doublement en 14,6 mois). [extrapolation des auteurs, pas une "
                      "prévision] Dans le modèle de l'AI Futures Project, la probabilité d'une singularité par le seul goût de recherche passerait de 51 % à 88 %."),
         limites=LIM, acteurs='ACT-LAB-ANTHROPIC | ACT-LAB-OPENAI | ACT-LAB-GDM', statut='acquis (page et résumé lus ; article complet non relu)',
         quanti=[dict(grandeur="Multiplicateur de calcul expérimental du meilleur modèle (Opus 5.5) par rapport à la meilleure tentative d'expert humain",
                      valeur='2,3 (IC 95 % : 1,15 à 4,37)', unite='fois', territoire='mondial (8 tâches de R&D en IA)', periode='octobre 2026',
                      nature='mesuré (banc d\'essai)', passage='Opus 5.5, significantly exceeds our human baseline with a compute multiplier of 2.30x (95% CI 1.15-4.37x)'),
                 dict(grandeur="Temps de doublement du goût de recherche expérimental des modèles de pointe",
                      valeur='3,0 depuis décembre 2025 (IC 95 % : 1,7 à 5,0) ; 14 de 2023 à décembre 2025', unite='mois', territoire='mondial (8 tâches de R&D en IA)',
                      periode='2023-2026', nature='mesuré (banc d\'essai)', passage='doubled approximately every 3.0 months since December 2025 (95% CI 1.7-5.0), up from every 14 months between 2023 and December 2025'),
                 dict(grandeur="Temps de doublement de la performance finale normalisée des modèles de pointe (sans rupture de tendance)",
                      valeur='14,6', unite='mois', territoire='mondial (8 tâches de R&D en IA)', periode='2023-2026',
                      nature='mesuré (banc d\'essai)', passage='Measured by final normalized performance, frontier models show no trend break, doubling every 14.6 months.')],
         passages_conclusions=['at roughly 1/30 of our expert baseliners\' average cost per attempt',
                               'Our tasks are fast and cheap to verify, which frontier labs find easiest to hill-climb, and our human baseline doesn\'t include top researchers',
                               'TasteVal also doesn\'t measure a model\'s ability to choose which problems are most fruitful to work on.',
                               'the probability of a taste-only singularity rises from 51% to 88%'],
         textes_autres={'arxiv': ['We evaluate 20 models released between 2023 and 2026.', 'To keep TasteVal uncontaminated, we do not release the tasks.']},
         scenarios=[('SC-001', 'renforce', "Le goût de recherche expérimental, jugé jusqu'ici en retrait des experts, est mesuré au-dessus d'eux sur 8 tâches, avec une accélération depuis décembre 2025."),
                    ('SC-005', 'renforce', "Le goût de recherche, goulot attendu une fois le code automatisé, double tous les 3 mois depuis décembre 2025 sur ce banc d'essai.")]),
]

S_GOUT = ("2026-12-12 · Mesuré sur un banc d'essai : sur 8 tâches de R&D en IA, Opus 5.5 atteint le score de la meilleure tentative d'expert humain "
          "avec 2,3 fois moins de calcul expérimental (intervalle de confiance : 1,15 à 4,37), pour environ 1/30 du coût d'un expert. Ce « goût de "
          "recherche » expérimental (concevoir les expériences, en tirer les conclusions) double tous les 3 mois depuis décembre 2025 (1,7 à 5), "
          "contre tous les 14 mois avant. — TasteVal, P-Zero Research (arXiv 2610.06824, octobre 2026 ; page du 24/11/2026)")
C_GOUT = ("2026-12-12 · Limites de cette mesure : tâches rapides et faciles à vérifier, donc les plus simples à optimiser pour les laboratoires ; "
          "référence humaine sans chercheurs de tout premier rang ; le choix des problèmes à étudier n'est pas mesuré ; tâches non publiées ; "
          "article non relu par des pairs. En performance finale normalisée, les mêmes auteurs ne trouvent aucune rupture de tendance (doublement "
          "en 14,6 mois). — TasteVal, P-Zero Research (octobre 2026)")
S_RSI = ("2026-12-12 · Le goulot attendu une fois le code automatisé, le « goût de recherche » expérimental, progresse vite sur un banc d'essai : "
         "multiplicateur doublé tous les 3 mois depuis décembre 2025 (14 mois avant), Opus 5.5 à 2,3 fois la meilleure tentative d'expert sur "
         "8 tâches. Extrapolation naïve des auteurs, pas une prévision : la probabilité d'une singularité par le seul goût de recherche passerait "
         "de 51 % à 88 % dans le modèle de l'AI Futures Project. — TasteVal, P-Zero Research (octobre et 24/11/2026)")


def src(url, author, title, date, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': 'primaire', 'consulted': DATE, 'note': note}


SRC1 = src(U1, 'P-Zero Research (Oliver Jaffe, Dane Sherburn)', 'TasteVal', '2026-11-24',
           "Lu (page et résumé arXiv 2610.06824). Les valeurs des modèles évalués après l'article, visibles seulement sur le graphique, ne sont pas reprises.")
AJOUTS = {
    'SC-001': {'signals': [S_GOUT], 'counterevidence': [C_GOUT], 'sources': [SRC1]},
    'SC-005': {'signals': [S_RSI], 'counterevidence': [C_GOUT], 'sources': [SRC1]},
}
QUOI = 'signals, counterevidence, secondary_sources (goût de recherche expérimental mesuré contre des experts : TasteVal)'
RESUME = ("SC-001, SC-005 : goût de recherche expérimental des modèles mesuré contre des experts humains (TasteVal : Opus 5.5 à 2,3 fois, "
          "doublement en 3 mois depuis décembre 2025), avec ses limites (8 tâches faciles à vérifier, pas de rupture en performance finale). Aucune probabilité changée.")
OBJET = ("Goût de recherche expérimental des modèles mesuré contre des experts humains (TasteVal, P-Zero Research, octobre et 24/11/2026) : Opus 5.5 "
         "à 2,3 fois la meilleure tentative d'expert, doublement en 3 mois depuis décembre 2025 ; 8 tâches faciles à vérifier.")
VIDE = '<p class="fnote">Non renseignés. Cette absence ne confirme pas le scénario.</p>'
TITRES = {'signals': ('Signaux à surveiller', 'Signals to watch'), 'counterevidence': ('Éléments contradictoires', 'Counterevidence')}


def texte(p):
    t = open(p, encoding='utf-8', errors='ignore').read().replace('\\/', '/')
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t.replace('’', "'").replace('“', '"').replace('”', '"'))


def lire(path):
    src_ = open(path, encoding='utf-8', newline='').read()
    return src_, next(csv.reader(io.StringIO(src_), delimiter=';')), list(csv.DictReader(io.StringIO(src_), delimiter=';'))


def verser(a, racine):
    EXP = racine + 'dist/exports-v13/'
    T = {t: lire(EXP + t + '.csv') for t in ('documents', 'donnees_quantitatives', 'documents_scenarios')}
    sc_ids = {s['id'] for s in json.load(open(racine + 'referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
    urls = {r['url'] for r in T['documents'][2]}
    n = max(int(r['document'].split('-')[-1]) for r in T['documents'][2])
    ajout = {t: [] for t in T}; controle = []
    for d in DOCS:
        t = texte(getattr(a, d['cle']))
        for p in [q['passage'] for q in d['quanti'] if q['passage'] not in texte(a.arxiv)] + d.get('passages_conclusions', []):
            assert p in t, (d['cle'], p)
        for p in [q['passage'] for q in d['quanti'] if q['passage'] in texte(a.arxiv)] + d['textes_autres']['arxiv']:
            assert p in texte(a.arxiv), ('arxiv', p)
        controle.append({'url': d['url'], 'lue_le': DATE, 'sha256_texte_extrait': hashlib.sha256(t.encode('utf-8')).hexdigest(),
                         'passages_retrouves': [q['passage'] for q in d['quanti']] + d.get('passages_conclusions', [])})
        if d['url'] in urls:
            print('déjà présent :', d['url']); continue
        n += 1; did = 'DOC-VEI-%04d' % n
        for s, lien, ex in d['scenarios']:
            assert s in sc_ids, s
            ajout['documents_scenarios'].append(dict(document=did, scenario=s, lien=lien, explication=ex))
        for q in d['quanti']:
            ajout['donnees_quantitatives'].append(dict(document=did, territoire=q['territoire'], passage_verifie='oui',
                **{k: q[k] for k in ('grandeur', 'valeur', 'unite', 'periode', 'nature', 'passage')}))
        ajout['documents'].append(dict(document=did, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'], date_publication=d['date_publication'],
            url=d['url'], type=d['type'], langue=d['langue'], perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'],
            conclusions_principales=d['conclusions'], limites_methodologiques=d['limites'], acteurs_associes=d['acteurs'],
            scenarios_associes=' | '.join(sorted({s for s, _, _ in d['scenarios']})), statut_acces=d['statut'],
            date_derniere_verification=DATE, familles_de_veille=FAM))
    print(json.dumps({k: len(v) for k, v in ajout.items()}, ensure_ascii=False))
    if not a.ecrire or not ajout['documents']:
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t, rows in ajout.items():
        src_, champs, anciens = T[t]
        tout = anciens + [{c: r.get(c, '') for c in champs} for r in rows]
        with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src_ else '\n'); w.writeheader(); w.writerows(tout)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    K = racine + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items():
        champs = T[t][1]
        k[t] = k.get(t, []) + [{c: r.get(c, '') for c in champs} for r in rows]
    if FAM not in k['meta']['familles']:
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': OBJET,
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def page(f, aj, en):
    if not os.path.exists(f):
        return False
    h = open(f, encoding='utf-8').read(); h0 = h
    for champ, titres in TITRES.items():
        t = titres[1] if en else titres[0]
        tag = '<h3>%s</h3>' % t
        if tag not in h:
            continue
        vals = [en.get(v, v) for v in aj[champ]] if en else aj[champ]
        bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in vals if html.escape(v, quote=True) not in h)
        if not bloc:
            continue
        i = h.find(tag) + len(tag)
        if h.startswith(VIDE, i):
            h = h[:i] + h[i + len(VIDE):]
        fin = min([x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0])
        h = h[:fin] + bloc + h[fin:]
    if h != h0:
        open(f, 'w', encoding='utf-8').write(h)
    return h != h0


def relier(a, racine):
    P = racine + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    avant = {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
    fait = []
    for sid, aj in AJOUTS.items():
        e = E[sid]
        if aj['signals'][0] in e['signals']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(s for s in aj['sources'] if s['url'] not in urls)
        e['changes'].append({'date': DATE, 'by': PAR, 'what': QUOI})
        fait.append(sid)
    print('scénarios :', fait)
    if not a.ecrire:
        return
    if fait:
        data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary': RESUME})
        assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(racine + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    m = json.load(open(racine + 'traduction/memoire-en.json', encoding='utf-8'))['fr_en']
    pages = []
    for sid, aj in AJOUTS.items():
        for rel, en in (('scenarios/', None),):  # pages EN : recréées par langues_en.py depuis la page FR
            if en is not None:
                manque = [v for c in TITRES for v in aj[c] if v not in m]
                assert not manque, manque
            if page(racine + 'dist/' + rel + sid.lower() + '.html', aj, en):
                pages.append(rel + sid.lower())
    print('pages :', pages)


VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}


def completer_pages(racine):
    """Ajoute le bloc « Éléments contradictoires » quand la page n'en avait pas et la source TasteVal
    dans « Sources et attribution ». Idempotent."""
    rows = list(csv.DictReader(open(racine + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
    did = {r['url']: r['document'] for r in rows}
    liens = list(csv.DictReader(open(racine + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';'))
    lien = {(l['document'], l['scenario']): l['lien'] for l in liens}
    m = json.load(open(racine + 'traduction/memoire-en.json', encoding='utf-8'))['fr_en']
    faites = []
    for sid, aj in AJOUTS.items():
        for rel, en in (('scenarios/', False),):  # pages EN : recréées par langues_en.py
            f = racine + 'dist/' + rel + sid.lower() + '.html'
            h = open(f, encoding='utf-8').read(); h0 = h
            tc = '<h3>%s</h3>' % TITRES['counterevidence'][1 if en else 0]
            ts = '<h3>%s</h3>' % TITRES['signals'][1 if en else 0]
            suivi = '<h2>%s</h2>' % ('Tracking, signals and counterevidence' if en else 'Suivi, signaux et contradictions')
            if tc not in h and ts in h:
                i = h.find(ts); fin = h.find('</section>', i)
                vals = [m[v] if en else v for v in aj['counterevidence']]
                h = h[:fin] + tc + ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in vals) + h[fin:]
            elif ts not in h and suivi in h:
                # gabarit sans sous-titres (SC-005) : signaux puis contradictions à la suite, comme les ajouts du 7/12
                i = h.find(suivi); fin = h.find('</section>', i)
                vals = [m[v] if en else v for v in aj['signals'] + aj['counterevidence']]
                bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in vals if html.escape(v, quote=True) not in h)
                h = h[:fin] + bloc + h[fin:]
            tsrc = '<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution')
            i = h.find(tsrc); fin = h.find('</section>', i)
            bloc = ''
            for s_ in aj['sources']:
                if 'href="%s"' % s_['url'] in h:
                    continue
                d = did[s_['url']]; l = lien[(d, sid)]
                note = (('Check of ' + DATE_LONG[1] + ', read in the primary source (%s): %s the scenario. Record: exports-v13/documents.csv.' % (d, VERBES[l])) if en
                        else ('Vérification du ' + DATE_LONG[0] + ', lu en source primaire (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (d, l)))
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (s_['url'], html.escape(s_['author']), html.escape(s_['title']), s_['date'],
                            ('Primary source · Consulted: ' if en else 'Source primaire · Consultation : ') + DATE, note))
            h = h[:fin] + bloc + h[fin:]
            if h != h0:
                open(f, 'w', encoding='utf-8').write(h); faites.append(rel + sid.lower())
    print('pages complétées :', faites)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--page', required=True); ap.add_argument('--arxiv', required=True)
    ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    verser(a, racine)
    relier(a, racine)
    if a.ecrire:
        completer_pages(racine)


if __name__ == '__main__':
    main()
