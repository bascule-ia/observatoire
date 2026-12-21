"""Installe l'hypothèse SC-182 (Clément RICHIN, 21/12/2026) dans dist : données JSON, pages FR et EN (gabarit de SC-181), liens depuis les
fiches reliées et le dossier Économie, registre actif, llms.txt, sitemap. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/hypothese-2026-12-21-production-images/installer.py"""
import html, importlib.util, json, os, re
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('d', ICI + '/donnees.py'); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
R = os.path.abspath(ICI + '/../../..') + '/dist/'
E = lambda s: html.escape(s, quote=True)
JSONP = '/data/scenarios-%s-%s.json' % (d.SLUG, d.DATE)
pct = lambda x: ('%d %%' % round(x * 100))
pcte = lambda x: ('%d%%' % round(x * 100))


def titre_sc(sid, en):
    h = open(R + ('en/' if en else '') + 'scenarios/' + sid.lower() + '.html', encoding='utf-8').read()
    return html.unescape(re.search(r'<title>([^<]*) · Bascule IA', h).group(1))


def donnees():
    e = dict(id=d.ID, theme='Économie', title=d.T_FR, title_fr=d.T_FR, title_en=d.T_EN, status='exploratoire', rank=None,
             author_type='observatory_hypothesis', reference_lead="Clément Richin, hypothèse de l'observatoire (21/12/2026)",
             mechanism=d.MECA_FR, mechanism_en=d.MECA_EN,
             pathway=[dict(step=c[0], detail=c[1], state=c[2]) for c in d.CHEMIN],
             pathway_en=[dict(step=c[3], detail=c[4], state=c[5]) for c in d.CHEMIN],
             event_proposed=d.EVT_FR, event_proposed_en=d.EVT_EN,
             probability=dict(type='jugement_claude_revisable', date=d.DATE, event_by_horizon=d.PROBA,
                              outcome_2030={k: p for k, p, _, _, _ in d.ISSUES}, why=d.POURQUOI_FR, why_en=d.POURQUOI_EN,
                              raise_if=d.MONTER_FR, raise_if_en=d.MONTER_EN, lower_if=d.BAISSER_FR, lower_if_en=d.BAISSER_EN),
             consequences=dict(favorable_non_mesure=[a for a, _ in d.FAVORABLE], defavorable_non_mesure=[a for a, _ in d.DEFAVORABLE],
                               favorable_non_mesure_en=[b for _, b in d.FAVORABLE], defavorable_non_mesure_en=[b for _, b in d.DEFAVORABLE]),
             signals=[a for a, _ in d.SIGNAUX], signals_en=[b for _, b in d.SIGNAUX],
             actors_and_decisions=[dict(acteur=a[0], levier=a[1]) for a in d.ACTEURS],
             actors_and_decisions_en=[dict(actor=a[2], lever=a[3]) for a in d.ACTEURS],
             related=[s for s, _, _ in d.LIENS], related_subjects=[s for s, _, _ in d.SUJETS], sources=[s['id'] for s in d.SOURCES],
             limitations=d.LIMITES_FR, limitations_en=d.LIMITES_EN,
             added=dict(date=d.DATE, by="Claude (Anthropic), hypothèse de Clément RICHIN du 21/12/2026, à partir de l'article sur les mannequins remplacés par l'IA"))
    data = dict(schema_version='1.0', date=d.DATE, status='hypothese_observatoire',
                rules=dict(probabilities="Règle de Clément du 17/12/2026 : chaque hypothèse porte des probabilités par horizon. Ce sont des jugements de Claude (Anthropic), révisables, pas des fréquences mesurées ; elles ne servent pas au classement.",
                           languages='FR et EN publiés ensemble.'),
                entries=[e], sources=d.SOURCES, relations=[dict(**{'from': d.ID, 'to': s, 'type': 'relie'}) for s, _, _ in d.LIENS])
    open(R + JSONP.lstrip('/'), 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')


def main_html(en):
    L = (lambda fr, eng: eng) if en else (lambda fr, eng: fr)
    p = '/en' if en else ''
    out = ['<main class="standalone"><p class="eyebrow">%s · Clément RICHIN · %s</p><h1>%s</h1><p class="intro">%s</p>' % (
        L("Hypothèse de l'observatoire", 'Observatory hypothesis'), L('21 décembre 2026', '21 December 2026'), E(L(d.T_FR, d.T_EN)), E(L(d.MECA_FR, d.MECA_EN)))]
    nav = [('chemin', 'Le chemin', 'The pathway'), ('probabilites', 'Probabilités', 'Probabilities'), ('faits', 'Faits', 'Facts'),
           ('deux-faces', 'Positif et négatif', 'Upside and downside'), ('signaux', 'Signaux', 'Signals'), ('acteurs', 'Qui peut agir', 'Who can act'),
           ('liens', 'Liens', 'Links'), ('sources', 'Sources', 'Sources')]
    out.append('<nav class="chips">' + ''.join('<a href="#%s">%s</a>' % (a, L(b, c)) for a, b, c in nav) + '<a href="%s">%s</a></nav>' % (JSONP, L('Données JSON', 'JSON data')))
    out.append('<section id="chemin"><h2>%s</h2><ol class="dx-steps">' % L('Le chemin, étape par étape', 'The pathway, step by step'))
    for c in d.CHEMIN:
        s, det, st = (c[3], c[4], c[5]) if en else (c[0], c[1], c[2])
        out.append('<li><b>%s</b><span class="dx-tag">%s</span><br>%s</li>' % (E(s), E(st), E(det)))
    out.append('</ol><p class="fnote">%s</p></section>' % E(L("Chaque étape dépend des précédentes : la probabilité de l'ensemble est plus faible que celle de chaque étape.",
                                                            'Each step depends on the previous ones: the probability of the whole is lower than that of each step.')))
    out.append('<section id="probabilites"><h2>%s</h2><div class="dx-card"><p class="eyebrow">%s · %s · 2028–2035 · %s</p><p>%s</p>' % (
        E(L('Probabilités (jugement de Claude, révisable)', "Probabilities (Claude's judgment, revisable)")), d.ID, L('Économie', 'Economy'),
        L('probabilités chiffrées (jugement)', 'quantified probabilities (judgment)'), E(L(d.EVT_FR, d.EVT_EN))))
    for k, v in d.PROBA.items():
        out.append('<div class="dx-bar"><span>%s %s</span><span class="dx-track"><span class="dx-fill" style="width:%d%%"></span></span><b>%s</b></div>' % (
            L('Fin', 'End'), k[:4], round(v * 100), (pcte if en else pct)(v)))
    out.append('</div><div class="dx-card"><p><b>%s</b></p>' % E(L("Que devient l'emploi de l'image en 2030 ? Trois issues, total 100 %", 'What happens to image jobs by 2030? Three outcomes, total 100%')))
    for k, v, cl, fr, eng in d.ISSUES:
        out.append('<div class="dx-issue"><p>%s — <b>%s</b></p><span class="dx-track" style="display:block"><span class="dx-fill %s" style="width:%d%%;display:block"></span></span></div>' % (
            E(L(fr, eng)), (pcte if en else pct)(v), cl, round(v * 100)))
    out.append('</div><p>%s</p><p>%s</p><p>%s</p></section>' % (E(L(d.POURQUOI_FR, d.POURQUOI_EN)), E(L(d.MONTER_FR, d.MONTER_EN)), E(L(d.BAISSER_FR, d.BAISSER_EN))))
    out.append('<section id="faits"><h2>%s</h2><div class="dx-grid">' % E(L("Ce qui est mesuré aujourd'hui", 'What is measured today')))
    for ch, fr, eng, ref in d.FAITS:
        chn = ch.replace('41,4 %', '41.4%').replace('82,4 %', '82.4%').replace('21,4 %', '21.4%').replace('0,1 %', '0.1%').replace(' %', '%') if en else ch
        out.append('<div class="dx-fact"><b>%s</b>%s <a href="#%s">%s</a></div>' % (E(chn), E(L(fr, eng)), ref, ref))
    out.append('</div></section><section id="deux-faces"><h2>%s</h2><div class="dx-two"><div class="dx-card dx-pos"><h3>%s</h3><ul>%s</ul></div><div class="dx-card dx-neg"><h3>%s</h3><ul>%s</ul></div></div></section>' % (
        E(L('Les deux faces, non mesurées', 'Both sides, not measured')), E(L('Possible favorable', 'Possible upside')),
        ''.join('<li>%s</li>' % E(L(a, b)) for a, b in d.FAVORABLE), E(L('Risque défavorable', 'Downside risk')),
        ''.join('<li>%s</li>' % E(L(a, b)) for a, b in d.DEFAVORABLE)))
    out.append('<section id="signaux"><h2>%s</h2><ol>%s</ol></section>' % (E(L('Signaux à surveiller', 'Signals to watch')), ''.join('<li>%s</li>' % E(L(a, b)) for a, b in d.SIGNAUX)))
    out.append('<section id="acteurs"><h2>%s</h2><div class="dx-grid">%s</div></section>' % (E(L('Qui peut agir', 'Who can act')),
        ''.join('<div class="dx-fact"><h3>%s</h3><p>%s</p></div>' % (E(L(a[0], a[2])), E(L(a[1], a[3]))) for a in d.ACTEURS)))
    out.append('<section id="liens"><h2>%s</h2><p>%s</p><ul>' % (E(L('Liens avec les autres hypothèses et sujets', 'Links with other hypotheses and subjects')),
                                                                E(L('Cette hypothèse prolonge et relie :', 'This hypothesis extends and connects:'))))
    for sid, fr, eng in d.LIENS:
        out.append('<li><a href="%s/scenarios/%s">%s — %s</a> : %s</li>' % (p, sid.lower(), sid, E(titre_sc(sid, en)), E(L(fr, eng))) if not en else
                   '<li><a href="%s/scenarios/%s">%s — %s</a>: %s</li>' % (p, sid.lower(), sid, E(titre_sc(sid, en)), E(eng)))
    out.append('</ul><div class="chips">' + ''.join('<a href="%s/sujets/%s">%s</a>' % (p, s, E(L(fr, eng))) for s, fr, eng in d.SUJETS) + '</div></section>')
    out.append('<section id="sources"><h2>%s</h2><ol>' % E(L('Sources et limites', 'Sources and limitations')))
    for s in d.SOURCES:
        lec = {'primaire': L('source primaire', 'primary source'), 'secondaire': L('source secondaire', 'secondary source')}[s['lecture']]
        out.append('<li id="%s"><a href="%s">%s</a> (%s) · %s. %s <strong>%s</strong> %s</li>' % (
            s['id'], E(s['url']), E(s['titre']), s['date'], lec, E(L(s['fr'], s['en'])), L('Limite :', 'Limitation:'), E(L(s['lim_fr'], s['lim_en']))))
    out.append('</ol><p class="fnote">%s</p></section>' % E(L(d.LIMITES_FR, d.LIMITES_EN)))
    url = 'https://bascule-ia.org%s/sujets/%s' % (p, d.SLUG)
    out.append('<div class="citation"><b>%s</b><p>Clément RICHIN · Bascule IA · %s · %s · <a href="%s">%s</a></p></div>' % (
        L('Citer cette analyse', 'Cite this analysis'), E(L(d.T_FR, d.T_EN)), d.DATE, url, L('Lien permanent', 'Permanent link')))
    out.append('<p><a href="/data/scenarios-actifs.json">%s</a> · <a href="%s">%s</a></p></main>' % (L('Registre actif', 'Active register'), JSONP, L('Données JSON', 'JSON data')))
    return ''.join(out)


def page(en):
    src = R + ('en/' if en else '') + 'sujets/dirigeants-exposes.html'
    h = open(src, encoding='utf-8').read()
    i, j = h.find('<main class="standalone">'), h.find('</main>') + len('</main>')
    tete, pied = h[:i], h[j:]
    t_old = 'Business leaders, the next to be exposed?' if en else 'Les dirigeants, prochains exposés ?'
    tete = tete.replace('dirigeants-exposes', d.SLUG).replace('<title>%s' % E(t_old), '<title>%s' % E(d.T_EN if en else d.T_FR))
    tete = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % E(d.DESC_EN if en else d.DESC_FR), tete, count=1)
    assert d.SLUG in tete and (d.T_EN if en else d.T_FR)[:10] in html.unescape(tete)
    open(R + ('en/' if en else '') + 'sujets/%s.html' % d.SLUG, 'w', encoding='utf-8').write(tete + main_html(en) + pied)


def liens():
    for sid, _, _ in d.LIENS:
        for en in (False, True):
            f = R + ('en/' if en else '') + 'scenarios/' + sid.lower() + '.html'
            h = open(f, encoding='utf-8').read()
            if '/sujets/%s"' % d.SLUG in h:
                continue
            tag = ('<h2>The other futures on this subject</h2><div class="chips">' if en else '<h2>Les autres futurs sur ce sujet</h2><div class="chips">')
            assert tag in h, f
            chip = '<a href="%s/sujets/%s">%s — %s</a>' % ('/en' if en else '', d.SLUG, d.ID, E(d.T_EN if en else d.T_FR))
            open(f, 'w', encoding='utf-8').write(h.replace(tag, tag + chip, 1))
    for en in (False, True):
        f = R + ('en/' if en else '') + 'sujets/economie.html'
        h = open(f, encoding='utf-8').read()
        if 'data-scenario="%s"' % d.ID in h:
            continue
        i = h.find('data-scenario="SC-181"'); j = h.find('</article>', i) + len('</article>')
        art = ('<article class="future-option" data-scenario="%s"><span class="outlook neg">%s</span><span class="assessment-badge status-S">%s</span><h5><a href="%s/sujets/%s">%s</a></h5><p class="fnote">%s</p><a class="text-link" href="%s/sujets/%s">%s</a></article>' % (
            d.ID, 'Risk / adverse effect' if en else 'Risque / effet défavorable', 'To watch' if en else 'À surveiller', '/en' if en else '', d.SLUG, E(d.T_EN if en else d.T_FR),
            'Clément RICHIN, observatory hypothesis' if en else "Clément RICHIN, hypothèse de l&#x27;observatoire", '/en' if en else '', d.SLUG,
            'Pathway, probabilities, who can act' if en else 'Chemin, probabilités, qui peut agir'))
        open(f, 'w', encoding='utf-8').write(h[:j] + art + h[j:])


def registres():
    f = R + 'data/scenarios-actifs.json'; t = open(f, encoding='utf-8').read()
    if '"%s"' % d.ID not in t:
        data = json.loads(t)
        data['active'].append(dict(id=d.ID, title=d.T_FR, theme='Économie', source=JSONP, page='/sujets/' + d.SLUG))
        ind = 2 if '\n  "' in t[:40] or '\n    "' in t else None
        open(f, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + ('\n' if t.endswith('\n') else ''))
    f = R + 'llms.txt'; t = open(f, encoding='utf-8').read()
    if d.SLUG not in t:
        ligne = ("Observatory hypothesis %s (%s), '%s': /en/sujets/%s (FR: /sujets/%s), data %s. Carries probabilities by horizon (Claude's revisable judgment, "
                 "not used for ranking), linked scenarios, who can act, signals and sources.\n") % (d.ID, d.DATE, d.T_EN, d.SLUG, d.SLUG, JSONP)
        i = t.find('Observatory hypothesis SC-181'); j = t.find('\n', i) + 1
        open(f, 'w', encoding='utf-8').write(t[:j] + ligne + t[j:])
    f = R + 'sitemap.xml'; t = open(f, encoding='utf-8').read()
    if '/sujets/%s<' % d.SLUG not in t:
        aj = ''.join('<url><loc>https://bascule-ia.org%s/sujets/%s</loc><lastmod>%s</lastmod></url>\n' % (p, d.SLUG, d.DATE) for p in ('', '/en'))
        a = '<url><loc>https://bascule-ia.org/en/sujets/dirigeants-exposes</loc>'; i = t.find(a); j = t.find('\n', i) + 1
        open(f, 'w', encoding='utf-8').write(t[:j] + aj + t[j:])


if __name__ == '__main__':
    donnees(); page(False); page(True); liens(); registres(); print('installé :', d.ID)
