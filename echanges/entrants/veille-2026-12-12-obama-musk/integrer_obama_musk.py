"""12/12/2026 : témoignage de Barack Obama (The Ezra Klein Show, New York Times, 9/12/2026) : Elon Musk l'a averti en 2015 que
l'intelligence artificielle générale pourrait détruire l'humanité ; avertissements semblables de Sam Altman et Dario Amodei.
Demande de Clément du 12/12/2026 (oui donné au coordinateur). Témoignage, pas une mesure. L'audio n'a pas été écouté : les propos
viennent des extraits cités mot pour mot par Business Insider (repris par Yahoo) et Gizmodo, contrôlés dans les deux textes.
Relie à SC-098 (perte de contrôle) et SC-097 (catastrophe existentielle). Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-12-obama-musk/integrer_obama_musk.py --article <bi.html> --second <gizmodo.html> [--ecrire]
Puis : python3 -I echanges/entrants/veille-2026-12-12-obama-musk/pages_en.py
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-12'
DATE_LONG = ('12 décembre 2026', '12 December 2026')
FAM = 'GOUVERNANCE-IA-2026-12-12'
PAR = "Claude (Anthropic), ajout demandé par Clément le 12/12/2026, par PR"
U1 = 'https://www.yahoo.com/news/politics/articles/obama-says-musk-altman-amodei-084301299.html'
U2 = 'https://gizmodo.com/obama-wants-you-to-know-the-ceos-really-do-think-ai-could-kill-us-all-2000850951'

DOCS = [
    dict(cle='article', url=U1, titre="Obama says Musk, Altman, and Amodei warned him years ago about AI's dangers: 'This is not a ruse'",
         auteurs='Natalie Musumeci', institutions='Business Insider (repris par Yahoo News)', date_publication='2026-12-09',
         type="article de presse rapportant un entretien (témoignage)", langue='anglais', perimetre_geographique='États-Unis',
         methodologie="Extraits de l'entretien de Barack Obama dans The Ezra Klein Show (New York Times), cités mot pour mot, et réponse d'Elon Musk sur X. L'épisode audio n'a pas été écouté par l'observatoire ; mêmes citations contrôlées dans l'article de Gizmodo (AJ Dellinger, 09/12/2026).",
         conclusions="[témoignage] Barack Obama raconte qu'en 2015 Elon Musk lui a demandé une rencontre à la Maison Blanche pour l'avertir que l'intelligence artificielle générale pourrait détruire l'humanité, et le juge sincère. [témoignage] Sam Altman, après la présidence d'Obama, et Dario Amodei lui ont exprimé des inquiétudes semblables ; « ce n'est pas une ruse ». [déclaration] Elon Musk répond avoir demandé une agence de régulation de la sûreté de l'IA. [constat relevé par Obama] Ceux qui alertent le plus sur les risques sont aussi ceux qui accélèrent le développement.",
         limites="Souvenir rapporté onze ans après les faits ; aucune archive publique de la rencontre consultée. Propos connus par des extraits de presse, l'épisode n'a pas été écouté. Une inquiétude déclarée n'est pas une mesure du risque.",
         acteurs='ACT-LAB-ANTHROPIC | ACT-LAB-OPENAI', statut='acquis (texte intégral de l\'article lu)',
         quanti=[],
         passages_conclusions=["AGI is coming, and it's going to, if we don't do something now, it's going to destroy humanity.",
                               'this is not a ruse.',
                               "Obama pointed out the irony that the people most vocally and publicly expressing concern about the risks of AI are also accelerating the technology's development.",
                               'to request that there be a safety regulatory agency for AI, just like there is for all matters that affect public safety.'],
         textes_autres={'second': ['And he calls and asks for a meeting in the White House.', 'And he was sincere about it.',
                                   "OpenAI had just started, and he was explaining how this thing, if we don't do something about it, is going to be out of control"]},
         scenarios=[('SC-098', 'documente', "Trois dirigeants de laboratoires ont alerté un président sur une perte de contrôle possible, selon son témoignage."),
                    ('SC-097', 'documente', "Musk aurait averti Obama dès 2015 que l'IA générale pourrait détruire l'humanité ; témoignage, pas une mesure.")]),
]

S_OBAMA = ("2026-12-12 · Témoignage, pas une mesure : Barack Obama raconte qu'en 2015, Elon Musk lui a demandé une rencontre à la Maison Blanche "
           "pour l'avertir que « l'IA générale arrive et, si nous ne faisons rien maintenant, elle va détruire l'humanité » ; il le juge « sincère ». "
           "Sam Altman, aux débuts d'OpenAI, puis Dario Amodei lui ont fait part d'inquiétudes semblables : « ce n'est pas une ruse ». Musk répond "
           "avoir demandé une agence de régulation de la sûreté de l'IA. — Barack Obama, The Ezra Klein Show (New York Times), extraits cités par "
           "Business Insider et Gizmodo (09/12/2026)")
C_OBAMA = ("2026-12-12 · Limites : souvenir rapporté onze ans après, sans archive publique de la rencontre ; propos connus par des extraits de presse, "
           "l'épisode n'a pas été écouté. Obama relève lui-même que ceux qui alertent le plus sur les risques sont aussi ceux qui accélèrent "
           "le développement : une inquiétude déclarée ne mesure pas le risque. — Business Insider (09/12/2026)")


def src(url, author, title, date, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': 'presse', 'consulted': DATE, 'note': note}


SRC1 = src(U1, 'Business Insider (Natalie Musumeci)', "Obama says Musk, Altman, and Amodei warned him years ago about AI's dangers", '2026-12-09',
           "Lu. Extraits de The Ezra Klein Show ; épisode audio non écouté. Citations recoupées dans Gizmodo (09/12/2026).")
AJOUTS = {
    'SC-098': {'signals': [S_OBAMA], 'counterevidence': [C_OBAMA], 'sources': [SRC1]},
    'SC-097': {'signals': [S_OBAMA], 'counterevidence': [C_OBAMA], 'sources': [SRC1]},
}
QUOI = "signals, counterevidence, secondary_sources (témoignage d'Obama : avertissements de Musk, Altman et Amodei)"
RESUME = ("SC-098, SC-097 : témoignage de Barack Obama (The Ezra Klein Show, 09/12/2026) : Musk l'a averti en 2015 que l'IA générale pourrait "
          "détruire l'humanité, avertissements semblables d'Altman et d'Amodei ; témoignage, pas une mesure. Aucune probabilité changée.")
OBJET = ("Témoignage de Barack Obama (The Ezra Klein Show, 09/12/2026) sur les avertissements de Musk (2015), Altman et Amodei quant aux risques "
         "de l'IA générale ; extraits de presse, épisode non écouté.")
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
        for p in [q['passage'] for q in d['quanti'] if q['passage'] not in texte(a.second)] + d.get('passages_conclusions', []):
            assert p in t, (d['cle'], p)
        for p in [q['passage'] for q in d['quanti'] if q['passage'] in texte(a.second)] + d['textes_autres']['second']:
            assert p in texte(a.second), ('second', p)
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
                note = (('Check of ' + DATE_LONG[1] + ', read in the press, interview excerpts (%s): %s the scenario. Record: exports-v13/documents.csv.' % (d, VERBES[l])) if en
                        else ('Vérification du ' + DATE_LONG[0] + ', lu dans la presse, extraits d\'entretien (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (d, l)))
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (s_['url'], html.escape(s_['author']), html.escape(s_['title']), s_['date'],
                            ('Press · Consulted: ' if en else 'Presse · Consultation : ') + DATE, note))
            h = h[:fin] + bloc + h[fin:]
            if h != h0:
                open(f, 'w', encoding='utf-8').write(h); faites.append(rel + sid.lower())
    print('pages complétées :', faites)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--article', required=True); ap.add_argument('--second', required=True)
    ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    verser(a, racine)
    relier(a, racine)
    if a.ecrire:
        completer_pages(racine)


if __name__ == '__main__':
    main()
