"""10/12/2026 : notation algorithmique des allocataires par la Cnaf (score de suspicion), contestée devant le Conseil d'État.
Point de départ : intervention d'Hubert Guillaud à AGINUM (Bordeaux Métropole, 10/12/2026), enregistrée par Clément.
Rien n'est repris du transcript : seuls les textes primaires lus sont cités (La Quadrature du Net, requérante ; Sénat ; Assemblée
nationale). Le chiffre de surreprésentation des parents isolés dans les contrôles est une affirmation relayée (enquête du Monde,
association), non une mesure de l'observatoire : il est marqué comme tel, avec à côté le chiffre cité dans le rapport de l'Assemblée.
Passages contrôlés mot pour mot ; empreinte SHA-256 dans CONTROLE.json. Repris de veille-2026-12-10-open-weight.
Usage, depuis la racine de l'observatoire :
  python3 -I echanges/entrants/veille-2026-12-10-caf-notation/integrer_caf_notation.py --lqdn2024 <page.html> --lqdn2026 <page.html> --senat <r23-485-21.txt> --an <l17b2121.txt> [--ecrire]
Puis : python3 -B echanges/outils/langues_en.py dist (traductions dans traduction/memoire-en.json).
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-10'
FAM = 'DROITS-ALGORITHMES-2026-12-10'
PAR = "Claude (Anthropic), vérification demandée par Clément le 10/12/2026, par PR"
U1 = 'https://www.laquadrature.net/en/2024/10/16/french-family-welfare-scoring-algorithm-challenged-in-court-by-15-organisations/'
U2 = 'https://www.laquadrature.net/en/2026/01/20/cnafs-discriminatory-scoring-algorithm-10-new-organisations-join-the-case-before-the-conseil-detat-in-france/'
U3 = 'https://www.senat.fr/rap/r23-485-2/r23-485-21.pdf'
U4 = 'https://www.assemblee-nationale.fr/dyn/17/rapports/cion-soc/l17b2121_rapport-fond.pdf'
PARTIE = "Source partie au procès (La Quadrature du Net est requérante) ; chiffres non publiés par la Cnaf elle-même."

DOCS = [
    dict(cle='lqdn2024', url=U1, titre='French family welfare scoring algorithm challenged in court by 15 organisations',
         auteurs='La Quadrature du Net', institutions='La Quadrature du Net', date_publication='2024-10-16',
         type="communiqué d'une association requérante", langue='anglais', perimetre_geographique='France',
         methodologie="Communiqué annonçant le recours de 15 organisations devant le Conseil d'État contre l'algorithme de notation des allocataires des CAF ; s'appuie sur l'analyse du code source obtenu par l'association.",
         conclusions="[affirmé par la requérante] Chaque mois, l'algorithme analyse les données de plus de 32 millions de personnes vivant dans un foyer allocataire et calcule plus de 13 millions de scores de suspicion ; un faible revenu, le chômage, le RSA ou l'AAH augmentent le score. Recours fondé sur la protection des données et la non-discrimination, présenté comme une première en France.",
         limites=PARTIE, acteurs='', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Personnes dont les données sont analysées chaque mois par l'algorithme de notation de la Cnaf", valeur='plus de 32 millions', unite='personnes', territoire='France',
                      periode='2024', nature='affirmé par la requérante', passage='Every month, the algorithm analyses the personal data of more than 32 million people living in a household receiving CAF benefits and calculates more than 13 million scores.')],
         passages_conclusions=['Factors that increase a suspicion score include having a low income, being unemployed, receiving the minimum income benefit',
                               'This legal action against a social scoring algorithm used by a public authority is a first in France.'],
         scenarios=[('SC-067', 'documente', "Un organisme social note chaque mois des millions d'allocataires pour cibler ses contrôles ; les critères visent les plus précaires.")]),
    dict(cle='lqdn2026', url=U2, titre="CNAF's discriminatory scoring algorithm: 10 new organisations join the case before the Conseil d'État in France",
         auteurs='La Quadrature du Net', institutions='La Quadrature du Net', date_publication='2026-01-20',
         type="communiqué d'une association requérante", langue='anglais', perimetre_geographique='France',
         methodologie="Communiqué sur l'élargissement du recours ; cite un avis du Défenseur des droits (octobre 2025), une étude interne de la Cnaf de 2025 et la publication du code source le 15/01/2026.",
         conclusions="[affirmé par la requérante] 25 organisations demandent l'interdiction de l'algorithme, dont le Mouvement des mères isolées, la CGT, Solidaires, EDRi et AlgorithmWatch. Le Défenseur des droits a confirmé une discrimination grave dans un avis transmis au Conseil d'État en octobre 2025 ; une étude interne de la Cnaf de 2025 reconnaît des effets discriminatoires. La Cnaf a publié le code source de l'algorithme en vigueur le 15/01/2026. Audience publique attendue au printemps 2026 ; demande de renvoi à la CJUE.",
         limites=PARTIE + " L'avis du Défenseur des droits et l'étude interne de la Cnaf ne sont pas lus ici.", acteurs='', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Organisations requérantes contre l'algorithme de notation de la Cnaf devant le Conseil d'État", valeur='25 (15 en octobre 2024)', unite='organisations', territoire='France',
                      periode='janvier 2026', nature='déclaré par la requérante', passage='We are now 25 asking for a ban of the CNAF')],
         passages_conclusions=['has been confirmed by the Défenseur des Droits',
                               "on 15 January 2026, the CNAF released the source code of its current algorithm.",
                               "a 2025 internal CNAF study we obtained recognised the algorithm's discriminatory effects",
                               'We expect the public hearing to take place next spring'],
         scenarios=[('SC-067', 'renforce', "L'autorité indépendante (Défenseur des droits) et une étude interne de la Cnaf reconnaîtraient l'effet discriminatoire ; 25 organisations demandent l'interdiction.")]),
    dict(cle='senat', url=U3, titre='Rapport d\'information sur les familles monoparentales, tome II (comptes rendus)',
         auteurs='Colombe Brossel | Béatrice Gosselin', institutions="Sénat, délégation aux droits des femmes", date_publication='2024-03-28',
         type="rapport parlementaire (compte rendu d'audition)", langue='français', perimetre_geographique='France',
         methodologie="Question posée en audition, reprenant une enquête du Monde ; ce n'est pas une mesure du Sénat.",
         conclusions="[affirmation relayée] D'après une enquête du Monde citée en audition, les parents isolés subissent 36 % des contrôles à domicile des CAF alors qu'ils ne représentent que 16 % des foyers recevant des aides.",
         limites="Chiffre de presse repris dans une question, non vérifié par le Sénat ni par l'observatoire ; porte sur les contrôles à domicile et sur les parents isolés (pas seulement les mères).", acteurs='', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Part des contrôles à domicile des CAF visant des parents isolés (part des foyers allocataires : 16 %)", valeur='36', unite='%', territoire='France',
                      periode='vers 2023', nature='affirmation relayée (enquête du Monde)', passage="subissent 36 % des contrôles à domicile alors qu'ils ne représentent que 16 % des foyers recevant des aides")],
         passages_conclusions=["une enquête récemment publiée par Le Monde a mis en avant le ciblage des mères isolées dans les contrôles de la Cnaf"],
         scenarios=[('SC-067', 'documente', "Surreprésentation des parents isolés dans les contrôles des CAF, chiffre de presse relayé au Sénat.")]),
    dict(cle='an', url=U4, titre='Rapport sur la proposition de loi pour défiscaliser les pensions alimentaires perçues et lutter contre la précarité des familles monoparentales (n° 2121)',
         auteurs='Sophia Chikirou', institutions="Assemblée nationale, commission des affaires sociales", date_publication='2025-11-19',
         type="rapport parlementaire", langue='français', perimetre_geographique='France',
         methodologie="Reprend ce que l'association Les Mères Déters a dit en audition (12/11/2025) ; ce n'est pas une mesure de l'Assemblée.",
         conclusions="[affirmation associative relayée] Les mères isolées représenteraient plus d'un tiers des contrôles des CAF alors qu'elles ne représentent que 12 % des foyers allocataires.",
         limites="Affirmation d'une association, au conditionnel dans le rapport, non vérifiée par l'observatoire.", acteurs='', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Part des contrôles des CAF visant des mères isolées (part des foyers allocataires : 12 %)", valeur="plus d'un tiers", unite='part', territoire='France',
                      periode='2025', nature='affirmation associative relayée', passage="isolées représenteraient plus d'un tiers des contrôles effectués par les caisses d'allocations familiales, alors qu'elles ne représentent que 12 % des foyers allocataires.")],
         passages_conclusions=["comme le rappelait au cours de son audition l'association des Mères Déters"],
         scenarios=[('SC-067', 'documente', "Surreprésentation des mères isolées dans les contrôles des CAF, affirmation associative relayée à l'Assemblée.")]),
]

S_SCORE = ("2026-12-10 · Notation des allocataires : chaque mois, l'algorithme de la Cnaf analyse les données de plus de 32 millions de personnes "
           "et calcule plus de 13 millions de scores de suspicion qui choisissent qui sera contrôlé ; un faible revenu, le chômage, le RSA ou "
           "l'AAH font monter le score. 25 organisations (15 en octobre 2024, 10 de plus en janvier 2026, dont le Mouvement des mères isolées) "
           "en demandent l'interdiction devant le Conseil d'État. — La Quadrature du Net, requérante (16/10/2024 et 20/01/2026)")
S_DDD = ("2026-12-10 · D'après les requérants, le Défenseur des droits a confirmé une discrimination grave dans un avis transmis au Conseil d'État "
         "en octobre 2025, et une étude interne de la Cnaf de 2025 reconnaît des effets discriminatoires. Aucune décision du Conseil d'État "
         "n'est trouvée au 10/12/2026. — La Quadrature du Net (20/01/2026)")
S_MERES = ("2026-12-10 · Affirmation relayée, non mesurée par l'observatoire : les parents isolés subiraient 36 % des contrôles à domicile des CAF "
           "pour 16 % des foyers (enquête du Monde citée au Sénat, 2024). Le rapport de l'Assemblée du 19/11/2025 cite, d'après l'association "
           "Les Mères Déters, plus d'un tiers des contrôles pour 12 % des foyers allocataires (mères isolées). — Sénat, rapport n° 485 (2024) ; "
           "Assemblée nationale, rapport n° 2121 (2025)")
C_CODE = ("2026-12-10 · Transparence partielle : la Cnaf a publié le code source de son algorithme en vigueur le 15/01/2026, après l'avoir "
          "longtemps refusé ; le score désigne des dossiers à contrôler, des agents font ensuite le contrôle. — La Quadrature du Net (20/01/2026)")
C_PARTIE = ("2026-12-10 · Limite : les chiffres sur l'algorithme viennent de La Quadrature du Net, partie au procès, et la surreprésentation "
            "des parents isolés d'une enquête de presse et d'une association ; aucun n'est publié par la Cnaf ni jugé à ce jour. "
            "— Limite relevée par l'observatoire")


def src(url, author, title, date, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': 'primaire', 'consulted': DATE, 'note': note}


SRC1 = src(U1, 'La Quadrature du Net', 'French family welfare scoring algorithm challenged in court by 15 organisations', '2024-10-16', "Lu. Communiqué de la requérante.")
SRC2 = src(U2, 'La Quadrature du Net', "CNAF's discriminatory scoring algorithm: 10 new organisations join the case", '2026-01-20', "Lu. Communiqué de la requérante.")
SRC3 = src(U3, 'Sénat', 'Rapport d\'information n° 485 sur les familles monoparentales, tome II', '2024-03-28', "Lu. Chiffre du Monde repris dans une question d'audition.")
SRC4 = src(U4, 'Assemblée nationale', 'Rapport n° 2121 (familles monoparentales)', '2025-11-19', "Lu. Affirmation de l'association Les Mères Déters.")
AJOUTS = {
    'SC-067': {'signals': [S_SCORE, S_DDD, S_MERES], 'counterevidence': [C_CODE, C_PARTIE], 'sources': [SRC1, SRC2, SRC3, SRC4]},
}
QUOI = 'signals, counterevidence, secondary_sources (notation algorithmique des allocataires par la Cnaf, recours devant le Conseil d\'État)'
RESUME = ("SC-067 : notation des allocataires par la Cnaf (32 millions de personnes, 13 millions de scores par mois), 25 organisations devant "
          "le Conseil d'État, surreprésentation des parents isolés dans les contrôles (affirmation relayée), limite de source. Aucune probabilité changée.")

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
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': "Notation algorithmique des allocataires par la Cnaf, contestée devant le Conseil d'État (sources de la requérante, du Sénat et de l'Assemblée) ; surreprésentation des parents isolés marquée comme affirmation relayée.",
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
    """Ajoute le bloc « Éléments contradictoires » quand la page n'en avait pas (SC-067) et les sources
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
    for c in ('--lqdn2024', '--lqdn2026', '--senat', '--an'):
        ap.add_argument(c, required=True)
    ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    verser(a, racine)
    relier(a, racine)
    if a.ecrire:
        completer_pages(racine)


if __name__ == '__main__':
    main()
