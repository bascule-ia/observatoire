"""10/12/2026 : bascule des jetons vers les modèles à poids ouverts sur OpenRouter (données primaires d'OpenRouter).
Point de départ : une capture Reddit (r/EconomyCharts, « Share of tokens by model type », source OpenRouter) partagée par Clément.
Les valeurs lues seulement sur ce graphique (environ 78 % de jetons ouverts en fin de période) ne sont pas reprises ; seuls les
chiffres écrits par OpenRouter le sont. Passages contrôlés mot pour mot ; empreinte SHA-256 dans CONTROLE.json.
Fait deux choses, idempotentes : 1) verse les deux documents dans la veille (exports-v13, connaissances.json) ; 2) relie les chiffres
à SC-027, SC-007, SC-061 et SC-066 (signaux, éléments contradictoires, sources) dans le référentiel et les pages FR ;
les pages EN sont recréées ensuite par langues_en.py (toutes les phrases sont dans traduction/memoire-en.json).
Aucune probabilité, aucun rang ni verdict modifié (assertion). Repris de veille-2026-12-08-prix-capacite et veille-2026-12-08-abc.
Usage, depuis la racine de l'observatoire :
  python3 -I echanges/entrants/veille-2026-12-10-open-weight/integrer_open_weight.py --inferred <the-token-state-of-play.html> --octobre <october-2026.html> [--ecrire]
Puis : python3 -B echanges/outils/langues_en.py dist (traductions dans traduction/memoire-en.json).
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-10'
FAM = 'ECONOMIE-IA-2026-12-10'
PAR = "Claude (Anthropic), vérification demandée par Clément le 10/12/2026, par PR"
U1 = 'https://openrouter.ai/data/newsletter/the-token-state-of-play'
U2 = 'https://openrouter.ai/data/october-2026'
PERIM = ("Périmètre : une seule plateforme d'accès aux modèles par API. Ne couvre ni les API directes des laboratoires, ni les abonnements "
         "(ChatGPT, Claude, Copilot…), ni les modèles hébergés en interne. Une part de jetons n'est pas une part de marché : un jeton de petit "
         "modèle bon marché pèse autant qu'un jeton de modèle de pointe.")

DOCS = [
    dict(cle='inferred', url=U1, titre='Inferred 01 : The token state of play',
         auteurs='Peter (OpenRouter)', institutions='OpenRouter', date_publication='2026-09-22',
         type="lettre de données d'une plateforme (non relue par des pairs)", langue='anglais', perimetre_geographique='mondial (clients d\'OpenRouter)',
         methodologie="Totaux hebdomadaires des données d'usage d'OpenRouter du 1/1/2025 au 20/9/2026, hors revendeurs. Parts calculées dans le segment indiqué sous chaque graphique.",
         conclusions="[mesuré par la plateforme] Les modèles à poids ouverts dépassent 50 % des jetons brièvement en février 2026, durablement en avril ; pic à 79 % début juillet, au-dessus de 62 % depuis. Les modèles fermés gardent 73 % de la dépense (2e semaine de septembre), contre 89 % la semaine du 5 janvier. 69 % des jetons de la dernière semaine vont à des laboratoires chinois (72 % aux modèles ouverts). Les laboratoires hors États-Unis et Chine passent de près de 12 % des jetons hebdomadaires début 2025 à 2 %.",
         limites=PERIM + " Source intéressée (la plateforme publie ses propres chiffres). Pas de définition écrite de « poids ouverts ».",
         acteurs='ACT-LAB-ANTHROPIC | ACT-LAB-OPENAI | ACT-LAB-GDM', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Part des jetons d'OpenRouter traitée par des modèles à poids ouverts, au plus haut", valeur='79', unite='%', territoire='mondial (OpenRouter)',
                      periode='début juillet 2026', nature='mesuré par la plateforme', passage='It reached 79% in early July, its high point, and has held above 62% since.'),
                 dict(grandeur="Part de la dépense sur OpenRouter allant aux modèles fermés", valeur='73 (89 la semaine du 5 janvier)', unite='%', territoire='mondial (OpenRouter)',
                      periode='2e semaine de septembre 2026', nature='mesuré par la plateforme', passage='saw 73% of spend in the second week of September as opposed to 89% the week of Jan 5.'),
                 dict(grandeur="Part des jetons d'OpenRouter allant à des laboratoires chinois", valeur='69', unite='%', territoire='mondial (OpenRouter)',
                      periode='semaine précédant le 22/09/2026', nature='mesuré par la plateforme', passage='69% of tokens on OpenRouter last week were from Chinese labs (vs 72% being open-weight overall).'),
                 dict(grandeur="Part des jetons d'OpenRouter allant à des laboratoires hors États-Unis et Chine", valeur='2 (près de 12 début 2025)', unite='%', territoire='mondial (OpenRouter)',
                      periode='septembre 2026', nature='mesuré par la plateforme', passage='The rest of the world saw nearly 12% of weekly tokens to being 2025 and now makes do with only 2%.')],
         passages_conclusions=['Open-weight model token share crossed 50% of tokens briefly in February and more permanently in April of this year',
                               'All figures are weekly totals from OpenRouter usage data, Jan 1, 2025 through Sep 20, 2026.',
                               'All charts exclude reseller activity.'],
         scenarios=[('SC-027', 'renforce', "La majorité des jetons d'une grande plateforme d'accès passe aux modèles à poids ouverts en 2026."),
                    ('SC-061', 'documente', "Modèles ouverts et laboratoires chinois se recouvrent presque entièrement sur OpenRouter (69 % contre 72 %)."),
                    ('SC-066', 'documente', "Les laboratoires hors États-Unis et Chine tombent à 2 % des jetons : l'ouverture des poids ne profite pas d'abord à l'Europe.")]),
    dict(cle='octobre', url=U2, titre='October 2026 data recap',
         auteurs='OpenRouter', institutions='OpenRouter', date_publication='2026-11-12',
         type="bilan mensuel de données d'une plateforme (non relu par des pairs)", langue='anglais', perimetre_geographique='mondial (clients d\'OpenRouter)',
         methodologie="Données d'usage d'OpenRouter de janvier au 31/10/2026 ; parts des jetons et de la dépense sur le trafic payant seulement (hors variantes gratuites).",
         conclusions="[mesuré par la plateforme] La part des modèles ouverts dans les jetons payants tombe à 52 % la semaine du 28/9 (sortie de Claude Opus 5.5, Sonnet 5.5 et GPT-6.1 Sol), puis repasse au-dessus de 70 % deux semaines plus tard (DeepSeek V4.1 Flash). Les modèles ouverts prennent environ un quart de la dépense payante, contre 11 % en janvier, part presque stable depuis un trimestre. Prix effectif du million de jetons : de 1,21 $ à 0,52 $ (fermés) et de 0,28 $ à 0,084 $ (ouverts) ; écart de 4,3 à 6,2 fois.",
         limites=PERIM + " Trafic payant seulement. Le prix effectif dépend aussi du mélange des modèles utilisés, pas seulement des prix affichés.",
         acteurs='ACT-LAB-ANTHROPIC | ACT-LAB-OPENAI | ACT-LAB-GDM', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Part de la dépense payante sur OpenRouter allant aux modèles à poids ouverts", valeur='environ 25 (11 en janvier)', unite='%', territoire='mondial (OpenRouter)',
                      periode='octobre 2026', nature='mesuré par la plateforme', passage='Open weights take about a quarter of paid spend, up from 11% in January'),
                 dict(grandeur="Prix effectif du million de jetons, modèles à poids ouverts (janvier → octobre 2026)", valeur='0,28 → 0,084', unite='dollars', territoire='mondial (OpenRouter)',
                      periode='janvier-octobre 2026', nature='mesuré par la plateforme', passage='The blended price per million tokens fell from $1.21 to $0.52 for closed-weight models and from $0.28 to $0.084 for open weights.')],
         passages_conclusions=['The open-weight share of paid tokens fell to 52% in the week of September 28',
                               'Two weeks later it was back above 70%, primarily due to DeepSeek V4.1 Flash.',
                               'The gap between them widened from 4.3× to 6.2×.',
                               'Paid traffic only; excludes free variants.'],
         scenarios=[('SC-027', 'nuance', "Les modèles ouverts prennent la majorité des jetons mais seulement un quart de la dépense : l'argent reste aux modèles fermés."),
                    ('SC-007', 'renforce', "Le prix effectif du million de jetons baisse de 57 % (fermés) à 70 % (ouverts) en dix mois sur OpenRouter.")]),
]

S_TOK = ("2026-12-10 · Mesuré sur une plateforme : sur OpenRouter, place de marché d'accès aux modèles par API, les modèles à poids ouverts "
         "dépassent la moitié des jetons brièvement en février 2026, durablement en avril, culminent à 79 % début juillet et restent au-dessus "
         "de 62 % ensuite. À la sortie de Claude Opus 5.5, Sonnet 5.5 et GPT-6.1 Sol, leur part des jetons payants retombe à 52 % (semaine du 28/09), "
         "puis repasse au-dessus de 70 % deux semaines plus tard avec DeepSeek V4.1 Flash. — OpenRouter, Inferred 01 (22/09/2026) et bilan d'octobre 2026 (12/11/2026)")
S_PRIX = ("2026-12-10 · Prix effectif du million de jetons sur OpenRouter, de janvier à octobre 2026 : de 1,21 $ à 0,52 $ pour les modèles fermés, "
          "de 0,28 $ à 0,084 $ pour les modèles à poids ouverts ; l'écart passe de 4,3 à 6,2 fois. — OpenRouter, bilan d'octobre 2026 (12/11/2026)")
C_ARGENT = ("2026-12-10 · Les jetons ne sont pas l'argent : sur OpenRouter, les modèles fermés gardent 73 % de la dépense mi-septembre 2026 "
            "(89 % début janvier) ; les modèles à poids ouverts plafonnent à environ un quart de la dépense payante, part presque stable depuis l'été. "
            "— OpenRouter (22/09/2026 et 12/11/2026)")
C_PERIM = ("2026-12-10 · Périmètre limité : OpenRouter ne couvre ni les API directes des laboratoires, ni les abonnements (ChatGPT, Claude, Copilot…), "
           "ni les modèles hébergés en interne. Une part de jetons n'est pas une part de marché : un jeton de petit modèle bon marché pèse autant "
           "qu'un jeton de modèle de pointe. — Limite relevée par l'observatoire")
S_CHINE = ("2026-12-10 · Sur OpenRouter, 69 % des jetons de la semaine précédant le 22/09/2026 vont à des laboratoires chinois, contre 72 % aux "
           "modèles à poids ouverts : les deux se recouvrent presque entièrement. Les modèles fermés, dominés par deux laboratoires américains "
           "et Google, gardent 73 % de la dépense. — OpenRouter, Inferred 01 (22/09/2026)")
S_SOUV = ("2026-12-10 · Hors États-Unis et Chine, les laboratoires passent de près de 12 % des jetons hebdomadaires d'OpenRouter début 2025 "
          "à 2 % en septembre 2026 : l'ouverture des poids profite d'abord aux laboratoires chinois, pas à l'Europe. En contrepartie, un modèle "
          "à poids ouverts peut être hébergé chez soi, ce qu'un modèle fermé ne permet pas. — OpenRouter, Inferred 01 (22/09/2026)")


def src(url, author, title, date, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': 'primaire', 'consulted': DATE, 'note': note}


SRC1 = src(U1, 'OpenRouter', 'Inferred 01 : The token state of play', '2026-09-22', "Lu. Données d'usage du 1/1/2025 au 20/9/2026, hors revendeurs.")
SRC2 = src(U2, 'OpenRouter', 'October 2026 data recap', '2026-11-12', "Lu. Trafic payant seulement, hors variantes gratuites.")
AJOUTS = {
    'SC-027': {'signals': [S_TOK, S_PRIX], 'counterevidence': [C_ARGENT, C_PERIM], 'sources': [SRC1, SRC2]},
    'SC-007': {'signals': [S_PRIX], 'counterevidence': [C_PERIM], 'sources': [SRC2]},
    'SC-061': {'signals': [S_CHINE], 'counterevidence': [C_PERIM], 'sources': [SRC1]},
    'SC-066': {'signals': [S_SOUV], 'counterevidence': [C_PERIM], 'sources': [SRC1]},
}
QUOI = 'signals, counterevidence, secondary_sources (bascule des jetons vers les modèles à poids ouverts sur OpenRouter)'
RESUME = ("SC-027, SC-007, SC-061, SC-066 : part des jetons et de la dépense des modèles à poids ouverts sur OpenRouter (pic 79 % des jetons, "
          "environ un quart de la dépense), prix effectif, poids des laboratoires chinois, limite de périmètre. Aucune probabilité changée.")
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
        for p in [q['passage'] for q in d['quanti']] + d.get('passages_conclusions', []):
            assert p in t, (d['cle'], p)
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
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': "Bascule des jetons vers les modèles à poids ouverts sur OpenRouter (22/09 et 12/11/2026) : pic à 79 % des jetons, environ un quart de la dépense, 69 % des jetons à des laboratoires chinois ; une seule plateforme.",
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
    """Ajoute le bloc « Éléments contradictoires » quand la page n'en avait pas (SC-027) et les deux sources OpenRouter
    dans « Sources et attribution », en FR et en EN. Idempotent."""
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
            if tc not in h:
                ts = '<h3>%s</h3>' % TITRES['signals'][1 if en else 0]
                i = h.find(ts); fin = h.find('</section>', i)
                vals = [m[v] if en else v for v in aj['counterevidence']]
                h = h[:fin] + tc + ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in vals) + h[fin:]
            tsrc = '<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution')
            i = h.find(tsrc); fin = h.find('</section>', i)
            bloc = ''
            for s_ in aj['sources']:
                if 'href="%s"' % s_['url'] in h:
                    continue
                d = did[s_['url']]; l = lien[(d, sid)]
                note = (('Check of 10 December 2026, read in the primary source (%s): %s the scenario. Record: exports-v13/documents.csv.' % (d, VERBES[l])) if en
                        else ('Vérification du 10 décembre 2026, lu en source primaire (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (d, l)))
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (s_['url'], html.escape(s_['author']), html.escape(s_['title']), s_['date'],
                            ('Primary source · Consulted: ' if en else 'Source primaire · Consultation : ') + DATE, note))
            h = h[:fin] + bloc + h[fin:]
            if h != h0:
                open(f, 'w', encoding='utf-8').write(h); faites.append(rel + sid.lower())
    print('pages complétées :', faites)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--inferred', required=True); ap.add_argument('--octobre', required=True)
    ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    verser(a, racine)
    relier(a, racine)
    if a.ecrire:
        completer_pages(racine)


if __name__ == '__main__':
    main()
