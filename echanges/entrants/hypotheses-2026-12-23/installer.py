"""Installe les hypothèses de l'observatoire SC-183 à SC-186 (approuvées par Clément le 23/12/2026) : données JSON, pages FR et EN
(gabarit de SC-182), liens retour depuis les fiches et les sujets, documents de veille, registre actif, llms.txt, sitemap, et correction
d'une phrase de EVT-RES-B4. Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/hypotheses-2026-12-23/installer.py
Ensuite : python3 -B echanges/outils/accueil_vivant.py"""
import csv, html, importlib.util, io, json, os, pathlib, re
ICI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('d', ICI / 'donnees.py'); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
RACINE = ICI.parents[2]; D = RACINE / 'dist'
E = lambda s: html.escape(s, quote=True)
lire = lambda p: p.read_bytes().decode('utf-8')


def ecrire(p, s):
    if not p.exists() or lire(p) != s:
        p.write_bytes(s.encode('utf-8'))


THEMES = {'IA': 'AI', 'Économie': 'Economy', 'Entreprise': 'Business', 'Ressources': 'Resources'}
chemin_json = lambda h: '/data/scenarios-%s-%s.json' % (h['slug'], d.DATE)


def titre_sc(sid, en):
    h = lire(D / (('en/' if en else '') + 'scenarios/' + sid.lower() + '.html'))
    return html.unescape(re.search(r'<title>([^<]*) · Bascule IA', h).group(1))


def donnees(h):
    i = lambda en: (lambda x: x[1 if en else 0])
    fr, en = i(False), i(True)
    e = dict(id=h['id'], theme=h['theme'], title=fr(h['t']), title_fr=fr(h['t']), title_en=en(h['t']), status='exploratoire', rank=None,
             author_type='observatory_hypothesis', reference_lead="Bascule IA, hypothèse de l'observatoire (23/12/2026)",
             mechanism=fr(h['meca']), mechanism_en=en(h['meca']),
             pathway=[dict(step=c[0], detail=c[1], state=c[2]) for c in h['chemin']],
             pathway_en=[dict(step=c[3], detail=c[4], state=c[5]) for c in h['chemin']],
             event_proposed=fr(h['evt']), event_proposed_en=en(h['evt']),
             probability=dict(type='jugement_claude_revisable', date=d.DATE, event_by_horizon=h['proba'], why=fr(h['why']), why_en=en(h['why']),
                              raise_if=fr(h['up']), raise_if_en=en(h['up']), lower_if=fr(h['down']), lower_if_en=en(h['down'])),
             consequences=dict(favorable_non_mesure=[fr(x) for x in h['pos']], defavorable_non_mesure=[fr(x) for x in h['neg']],
                               favorable_non_mesure_en=[en(x) for x in h['pos']], defavorable_non_mesure_en=[en(x) for x in h['neg']]),
             signals=[fr(x) for x in h['signaux']], signals_en=[en(x) for x in h['signaux']],
             actors_and_decisions=[dict(acteur=a[0], levier=a[1]) for a in h['acteurs']],
             actors_and_decisions_en=[dict(actor=a[2], lever=a[3]) for a in h['acteurs']],
             related=[x[0] for x in h['liens']], related_subjects=[x[0] for x in h['sujets']], sources=[s['id'] for s in h['sources']],
             documents=[s['doc'] for s in h['sources'] if s['doc']],
             objection=fr(h['objection']), objection_en=en(h['objection']), overlap=fr(h['doublon']), overlap_en=en(h['doublon']),
             limitations=fr(h['limites']), limitations_en=en(h['limites']),
             added=dict(date=d.DATE, by="Claude (Anthropic), à partir de la veille du 23/12/2026 ; ajout approuvé par Clément RICHIN"))
    data = dict(schema_version='1.0', date=d.DATE, status='hypothese_observatoire',
                rules=dict(probabilities="Probabilités par horizon : jugements de Claude (Anthropic), révisables, pas des fréquences mesurées ; elles ne servent pas au classement.",
                           languages='FR et EN publiés ensemble.'),
                entries=[e], sources=[{k: v for k, v in s.items() if k != 'doc'} for s in h['sources']],
                relations=[{'from': h['id'], 'to': x[0], 'type': 'relie'} for x in h['liens']])
    ecrire(D / chemin_json(h).lstrip('/'), json.dumps(data, ensure_ascii=False, indent=1) + '\n')


def main_html(h, en):
    T = lambda x: x[1 if en else 0]
    L = lambda a, b: b if en else a
    p = '/en' if en else ''
    pc = lambda x: ('%d%%' if en else '%d %%') % round(x * 100)
    ans = sorted(k[:4] for k in h['proba'])
    o = ['<main class="standalone"><p class="eyebrow">%s · Bascule IA · %s</p><h1>%s</h1><p class="intro">%s</p>' % (
        L("Hypothèse de l'observatoire", 'Observatory hypothesis'), L('23 décembre 2026', '23 December 2026'), E(T(h['t'])), E(T(h['meca'])))]
    nav = [('chemin', 'Le chemin', 'The pathway'), ('probabilites', 'Probabilités', 'Probabilities'), ('faits', 'Faits', 'Facts'),
           ('deux-faces', 'Positif et négatif', 'Upside and downside'), ('signaux', 'Signaux', 'Signals'), ('acteurs', 'Qui peut agir', 'Who can act'),
           ('liens', 'Liens', 'Links'), ('sources', 'Sources', 'Sources')]
    o.append('<nav class="chips">' + ''.join('<a href="#%s">%s</a>' % (a, L(b, c)) for a, b, c in nav) + '<a href="%s">%s</a></nav>' % (chemin_json(h), L('Données JSON', 'JSON data')))
    o.append('<section id="chemin"><h2>%s</h2><ol class="dx-steps">' % L('Le chemin, étape par étape', 'The pathway, step by step'))
    for c in h['chemin']:
        s, det, st = c[3:] if en else c[:3]
        o.append('<li><b>%s</b><span class="dx-tag">%s</span><br>%s</li>' % (E(s), E(st), E(det)))
    o.append('</ol><p class="fnote">%s</p></section>' % E(L("Chaque étape dépend des précédentes : la probabilité de l'ensemble est plus faible que celle de chaque étape.",
                                                          'Each step depends on the previous ones: the probability of the whole is lower than that of each step.')))
    o.append('<section id="probabilites"><h2>%s</h2><div class="dx-card"><p class="eyebrow">%s · %s · %s–%s</p><p>%s</p>' % (
        E(L('Probabilités (jugement de Claude, révisable)', "Probabilities (Claude's judgment, revisable)")), h['id'],
        L(h['theme'], THEMES[h['theme']]), ans[0], ans[-1], E(T(h['evt']))))
    for k, v in h['proba'].items():
        o.append('<div class="dx-bar"><span>%s %s</span><span class="dx-track"><span class="dx-fill" style="width:%d%%"></span></span><b>%s</b></div>' % (
            L('Fin', 'End'), k[:4], round(v * 100), pc(v)))
    o.append('</div><p>%s</p><p>%s</p><p>%s</p></section>' % (E(T(h['why'])), E(T(h['up'])), E(T(h['down']))))
    o.append('<section id="faits"><h2>%s</h2><div class="dx-grid">' % E(L("Ce qui est mesuré aujourd'hui", 'What is measured today')))
    for ch, fr, eng, ref in h['faits']:
        o.append('<div class="dx-fact"><b>%s</b>%s <a href="#%s">%s</a></div>' % (E(T(ch)), E(L(fr, eng)), ref, ref))
    liste = lambda l: ''.join('<li>%s</li>' % E(T(x)) for x in l)
    o.append('</div></section><section id="deux-faces"><h2>%s</h2><div class="dx-two"><div class="dx-card dx-pos"><h3>%s</h3><ul>%s</ul></div><div class="dx-card dx-neg"><h3>%s</h3><ul>%s</ul></div></div><p>%s</p></section>' % (
        E(L('Les deux faces, non mesurées', 'Both sides, not measured')), E(L('Possible favorable', 'Possible upside')), liste(h['pos']),
        E(L('Risque défavorable', 'Downside risk')), liste(h['neg']), E(T(h['objection']))))
    o.append('<section id="signaux"><h2>%s</h2><ol>%s</ol></section>' % (E(L('Signaux à surveiller', 'Signals to watch')), liste(h['signaux'])))
    o.append('<section id="acteurs"><h2>%s</h2><div class="dx-grid">%s</div></section>' % (E(L('Qui peut agir', 'Who can act')),
             ''.join('<div class="dx-fact"><h3>%s</h3><p>%s</p></div>' % (E(L(a[0], a[2])), E(L(a[1], a[3]))) for a in h['acteurs'])))
    o.append('<section id="liens"><h2>%s</h2><p>%s</p><ul>' % (E(L('Liens avec les autres hypothèses et sujets', 'Links with other hypotheses and subjects')), E(T(h['doublon']))))
    for sid, fr, eng in h['liens']:
        o.append('<li><a href="%s/scenarios/%s">%s — %s</a>%s%s</li>' % (p, sid.lower(), sid, E(titre_sc(sid, en)), L(' : ', ': '), E(L(fr, eng))))
    o.append('</ul><div class="chips">' + ''.join('<a href="%s/sujets/%s">%s</a>' % (p, s, E(L(fr, eng))) for s, fr, eng in h['sujets']) + '</div></section>')
    o.append('<section id="sources"><h2>%s</h2><ol>' % E(L('Sources et limites', 'Sources and limitations')))
    for s in h['sources']:
        lec = {'primaire': L('source primaire', 'primary source'), 'secondaire': L('source secondaire', 'secondary source')}[s['lecture']]
        fiche = (L(' Fiche : ', ' Record: ') + s['doc'] + '.') if s['doc'] else ''
        o.append('<li id="%s"><a href="%s">%s</a> (%s) · %s. %s <strong>%s</strong> %s%s</li>' % (
            s['id'], E(s['url']), E(s['titre']), s['date'], lec, E(L(s['fr'], s['en'])), L('Limite :', 'Limitation:'), E(L(s['lim_fr'], s['lim_en'])), fiche))
    o.append('</ol><p class="fnote">%s</p></section>' % E(T(h['limites'])))
    url = 'https://bascule-ia.org%s/sujets/%s' % (p, h['slug'])
    o.append('<div class="citation"><b>%s</b><p>Clément RICHIN · Bascule IA · %s · %s · <a href="%s">%s</a></p></div>' % (
        L('Citer cette analyse', 'Cite this analysis'), E(T(h['t'])), d.DATE, url, L('Lien permanent', 'Permanent link')))
    o.append('<p><a href="/data/scenarios-actifs.json">%s</a> · <a href="%s">%s</a></p></main>' % (L('Registre actif', 'Active register'), chemin_json(h), L('Données JSON', 'JSON data')))
    return ''.join(o)


def page(h, en):
    pre = 'en/' if en else ''
    s = lire(D / (pre + 'sujets/production-images.html'))
    i, j = s.find('<main class="standalone">'), s.find('</main>') + len('</main>')
    tete, pied = s[:i].replace('production-images', h['slug']), s[j:].replace('production-images', h['slug'])
    tete, n = re.subn(r'<title>[^<]*</title>', lambda m: '<title>%s · Bascule IA</title>' % E(h['t'][en]), tete, count=1)
    tete, m = re.subn(r'<meta name="description" content="[^"]*">', lambda g: '<meta name="description" content="%s">' % E(h['desc'][en]), tete, count=1)
    assert n == m == 1
    ecrire(D / (pre + 'sujets/%s.html' % h['slug']), tete + main_html(h, en) + pied)


def liens(h):
    for en in (False, True):
        pre, p = ('en/', '/en') if en else ('', '')
        href = '%s/sujets/%s' % (p, h['slug'])
        for sid, _, _ in h['liens']:
            f = D / (pre + 'scenarios/%s.html' % sid.lower()); s = lire(f)
            if href + '"' in s:
                continue
            tag = ('<h2>The other futures on this subject</h2><div class="chips">' if en else '<h2>Les autres futurs sur ce sujet</h2><div class="chips">')
            assert tag in s, f
            ecrire(f, s.replace(tag, tag + '<a href="%s">%s — %s</a>' % (href, h['id'], E(h['t'][en])), 1))
        for sujet, _, _ in h['sujets']:
            f = D / (pre + 'sujets/%s.html' % sujet); s = lire(f)
            if 'data-scenario="%s"' % h['id'] in s:
                continue
            i = s.find('id="choices"'); j = s.rfind('</article>', 0, i if i > 0 else len(s)) + len('</article>')
            assert j > len('</article>'), f
            art = ('<article class="future-option" data-scenario="%s"><span class="outlook neg">%s</span><span class="assessment-badge status-S">%s</span><h5><a href="%s">%s</a></h5><p class="fnote">%s</p><a class="text-link" href="%s">%s</a></article>' % (
                h['id'], 'Risk / adverse effect' if en else 'Risque / effet défavorable', 'To watch' if en else 'À surveiller', href, E(h['t'][en]),
                'Observatory hypothesis' if en else "Hypothèse de l&#x27;observatoire", href,
                'Pathway, probabilities, who can act' if en else 'Chemin, probabilités, qui peut agir'))
            ecrire(f, s[:j] + art + s[j:])


def registres():
    f = D / 'data/scenarios-actifs.json'; t = lire(f); data = json.loads(t)
    ids = {x['id'] for x in data['active']}
    for h in d.H:
        if h['id'] not in ids:
            data['active'].append(dict(id=h['id'], title=h['t'][0], theme=h['theme'], source=chemin_json(h), page='/sujets/' + h['slug']))
    ecrire(f, json.dumps(data, ensure_ascii=False, indent=2) + ('\n' if t.endswith('\n') else ''))
    f = D / 'llms.txt'; t = lire(f)
    aj = ''.join(("Observatory hypothesis %s (%s), '%s': /en/sujets/%s (FR: /sujets/%s), data %s. Carries probabilities by horizon (Claude's revisable judgment, "
                  "not used for ranking), linked scenarios, who can act, signals and sources.\n") % (h['id'], d.DATE, h['t'][1], h['slug'], h['slug'], chemin_json(h))
                 for h in d.H if '/en/sujets/%s ' % h['slug'] not in t)
    j = t.find('\n', t.find('Observatory hypothesis SC-182')) + 1
    assert j > 0
    ecrire(f, t[:j] + aj + t[j:])
    f = D / 'sitemap.xml'; t = lire(f)
    aj = ''.join('<url><loc>https://bascule-ia.org%s/sujets/%s</loc><lastmod>%s</lastmod></url>\n' % (p, h['slug'], d.DATE)
                 for h in d.H for p in ('', '/en') if '.org%s/sujets/%s<' % (p, h['slug']) not in t)
    j = t.rfind('</urlset>')
    ecrire(f, t[:j] + aj + t[j:])
    # Fiches de veille reliées aux nouveaux scénarios.
    liens_doc = [(s['doc'], h['id'], s['fr']) for h in d.H for s in h['sources'] if s['doc']]
    f = D / 'exports-v13/documents_scenarios.csv'; t = lire(f); eol = '\r\n' if '\r\n' in t else '\n'
    tampon = io.StringIO(); w = csv.writer(tampon, delimiter=';', lineterminator=eol)
    for doc, sid, texte in liens_doc:
        if '%s;%s;' % (doc, sid) not in t:
            w.writerow([doc, sid, 'nuance' if doc in ('DOC-VEI-0465', 'DOC-VEI-0476') else 'renforce', texte])
    ecrire(f, t.rstrip('\r\n') + eol + tampon.getvalue())
    f = D / 'exports-v13/documents.csv'; t = lire(f)
    for doc, sid, _ in liens_doc:
        m = re.search(r'(?m)^%s;.*?(?=^DOC-|\Z)' % doc, t, re.S)
        ligne = next(csv.reader(io.StringIO(m[0]), delimiter=';'))
        ancien = ligne[17]
        if sid not in ancien:
            assert ancien.startswith('SC-') and m[0].count(';' + ancien + ';') == 1, (doc, ancien)
            t = t[:m.start()] + m[0].replace(';' + ancien + ';', ';%s | %s;' % (ancien, sid)) + t[m.end():]
    ecrire(f, t)


def corriger_b4():
    """Une seule phrase de EVT-RES-B4 (couche affichée ; la référence V13 et atlas-v13-data.js restent tels quels, check-v13 l'exige). La puce RTE du 23/12, devenue redondante, y est fondue."""
    paires = [("Même au seuil haut, les centres de données ajouteraient moins de 10 TWh.",
               "Dans la projection haute de RTE du 2 décembre 2026, les centres de données ajouteraient environ 16 TWh d’ici 2030 (21 TWh, contre environ 5 en 2025).",
               "La projection de RTE du 2 décembre 2026 est plus haute (jusqu’à 21 TWh en 2030, soit environ 16 de plus qu’en 2025)."),
              ("Even at the high threshold, data centres would add less than 10 TWh.",
               "In RTE’s high projection of 2 December 2026, data centres would add about 16 TWh by 2030 (21 TWh, against about 5 in 2025).",
               "RTE’s projection of 2 December 2026 is higher (up to 21 TWh in 2030, about 16 more than in 2025).")]
    fichiers = ['index.html', 'en.html', 'evenements/evt-res-b4.html', 'en/evenements/evt-res-b4.html', 
                'explorateur-horizontal-data.json', 'explorateur-horizontal-data-en.json', 'explorateur-horizontal-data.js']
    for f in [D / x for x in fichiers] + [RACINE / 'variantes/claude-2026-11-29/donnees.json', RACINE / 'variantes/claude-2026-11-29/donnees.js', RACINE / 'traduction/memoire-en.json']:
        s = lire(f)
        for vieux, neuf, doublon in paires:
            if f.name != 'memoire-en.json':
                for forme in ('<li>%s</li>' % doublon, '<li>%s</li>' % E(doublon), ',"%s"' % doublon, ', "%s"' % doublon):
                    s = s.replace(forme, '')
            s = s.replace(vieux, neuf)
        # Même phrase, sous sa forme dans le bloc « Énergie » de l'accueil.
        s = s.replace("même au seuil haut, les centres de données ajouteraient moins de 10 TWh (la projection haute de RTE, 21 TWh en 2030, en ajouterait environ 16).",
                      "dans la projection haute de RTE (21 TWh en 2030), les centres de données en ajouteraient environ 16.")
        s = s.replace("even at the high threshold, data centres would add less than 10 TWh (RTE’s high projection, 21 TWh in 2030, would add about 16).",
                      "in RTE’s high projection (21 TWh in 2030), data centres would add about 16 TWh.")
        ecrire(f, s)

    # Versions de cache : seulement les pages qui chargent les données retouchées.
    for x in ['index.html', 'en.html', 'arbre.html', 'exploration-detaillee.html', 'parcours.html', 'en/parcours.html']:
        f = D / x
        s = lire(f).replace("'.js?v=20261223b'", "'.js?v=20261223c'").replace('explorateur-horizontal-data.js?v=20261223b', 'explorateur-horizontal-data.js?v=20261223c')
        ecrire(f, s)
    f = RACINE / 'echanges/outils/accueil_vivant_bloc.html'
    ecrire(f, lire(f).replace("'.js?v=20261223b'", "'.js?v=20261223c'"))


if __name__ == '__main__':
    for h in d.H:
        donnees(h); page(h, False); page(h, True); liens(h)
    registres(); corriger_b4(); print('installé :', ', '.join(h['id'] for h in d.H))
