"""Installe SC-181 « Les dirigeants, prochains exposés » dans un dossier dist de Bascule IA (dépôt public ou copie CAP). Idempotent.
Usage : python3 -I installer.py <chemin/vers/dist>
Crée la page FR et EN, le fichier de données, l'entrée du registre actif, et relie SC-181 aux pages des scénarios liés
(rubrique « Les autres futurs sur ce sujet ») et au dossier Économie, en FR et en EN.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu import D, FAITS, LIENS, S, SOURCES  # noqa: E402

E = html.escape
SID = 'SC-181'
DATA = 'scenarios-dirigeants-exposes-2026-12-17.json'
CSS = """<style>.dx-card{padding:1rem 1.1rem;border:1px solid #e2dccf;border-radius:12px;margin:1rem 0;background:#fff}
.dx-steps{list-style:none;padding:0;counter-reset:s}.dx-steps li{counter-increment:s;position:relative;padding:.7rem .9rem .7rem 3rem;border-left:3px solid #17959b;margin:.5rem 0;background:#fff;border-radius:0 10px 10px 0}
.dx-steps li:before{content:counter(s);position:absolute;left:.8rem;top:.65rem;width:1.6rem;height:1.6rem;border-radius:50%;background:#17959b;color:#fff;text-align:center;font-weight:700;line-height:1.6rem}
.dx-tag{display:inline-block;font-size:.8em;padding:.05rem .5rem;border-radius:99px;background:#eef6f6;color:#0f6c70;margin-left:.4rem}
.dx-bar{display:grid;grid-template-columns:7.5rem 1fr 3rem;gap:.6rem;align-items:center;margin:.45rem 0}.dx-track{display:block;background:#efeae0;border-radius:99px;height:.9rem;overflow:hidden}
.dx-fill{display:block;height:100%;background:#17959b}.dx-fill.neg{background:#b5523b}.dx-fill.pos{background:#3f8f4f}.dx-fill.neutre{background:#8a8172}
.dx-issue{margin:.6rem 0}.dx-issue p{margin:.1rem 0 .25rem}
.dx-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:.8rem}.dx-fact{padding:.8rem;border:1px solid #e2dccf;border-radius:10px;background:#fff}
.dx-fact b{display:block;font-size:1.5em;color:#17959b}.dx-two{display:grid;grid-template-columns:repeat(auto-fit,minmax(16rem,1fr));gap:.8rem}
.dx-pos{border-left:4px solid #3f8f4f}.dx-neg{border-left:4px solid #b5523b}main section{scroll-margin-top:6rem}</style>"""


def h1_de(dist, sid, en):
    p = os.path.join(dist, ('en/' if en else '') + 'scenarios/' + sid.lower() + '.html')
    m = re.search(r'<h1>(.*?)</h1>', open(p, encoding='utf-8').read(), re.S)
    return html.unescape(m.group(1)).strip()


def gabarit(dist, en):
    ref = open(os.path.join(dist, ('en/' if en else '') + 'sujets/economie.html'), encoding='utf-8').read()
    tete = ref[:ref.index('<main')]
    return tete, ref[ref.index('</main>'):]


def page(dist, lg):
    T = S[lg]; en = lg == 'en'
    tete, pied = gabarit(dist, en)
    tete = re.sub(r'<title>.*?</title>', '<title>' + E(T['title']) + ' · Bascule IA</title>', tete, count=1)
    tete = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + E(T['meta']) + '">', tete, count=1)
    tete = tete.replace('sujets/economie', 'sujets/dirigeants-exposes')
    tete = tete.replace(' aria-current="page"', '')
    tete = tete.replace('</head>', CSS + '</head>', 1)
    src = {s['id']: s for s in SOURCES}
    o = ['<main class="standalone"><p class="eyebrow">' + E(T['eyebrow']) + '</p><h1>' + E(T['title']) + '</h1><p class="intro">' + E(T['intro']) + '</p>']
    o.append('<nav class="chips">' + ''.join('<a href="%s">%s</a>' % (h, E(t)) for h, t in T['chips']) + '</nav>')
    o.append('<section id="chemin"><h2>' + E(T['h_chemin']) + '</h2><ol class="dx-steps">')
    for t, d, tag in T['chemin']:
        o.append('<li><b>' + E(t) + '</b><span class="dx-tag">' + E(tag) + '</span><br>' + E(d) + '</li>')
    o.append('</ol><p class="fnote">' + E(T['note_chemin']) + '</p></section>')
    o.append('<section id="probabilites"><h2>' + E(T['h_proba']) + '</h2><div class="dx-card"><p class="eyebrow">' + E(T['sc_lbl']) + '</p><p>' + E(T['q_event']) + '</p>')
    for lab, v in T['horizons']:
        o.append('<div class="dx-bar"><span>' + E(lab) + '</span><span class="dx-track"><span class="dx-fill" style="width:%d%%"></span></span><b>%d %%</b></div>' % (v, v) if not en else
                 '<div class="dx-bar"><span>' + E(lab) + '</span><span class="dx-track"><span class="dx-fill" style="width:%d%%"></span></span><b>%d%%</b></div>' % (v, v))
    o.append('</div><div class="dx-card"><p><b>' + E(T['q_rente']) + '</b></p>')
    for t, v, c in T['issues']:
        o.append('<div class="dx-issue"><p>' + E(t) + ' — <b>' + (('%d%%' % v) if en else ('%d %%' % v)) + '</b></p><span class="dx-track" style="display:block"><span class="dx-fill %s" style="width:%d%%;display:block"></span></span></div>' % (c, v))
    o.append('</div><p>' + E(T['pourquoi']) + '</p><p>' + E(T['monter']) + '</p><p>' + E(T['baisser']) + '</p></section>')
    o.append('<section id="faits"><h2>' + E(T['h_faits']) + '</h2><div class="dx-grid">')
    for chiffre, txt, ref in FAITS[lg]:
        o.append('<div class="dx-fact"><b>' + E(chiffre) + '</b>' + E(txt) + ' <a href="#' + ref + '">' + ref + '</a></div>')
    o.append('</div></section>')
    o.append('<section id="deux-faces"><h2>' + E(T['h_deux']) + '</h2><div class="dx-two"><div class="dx-card dx-pos"><h3>' + ('Possible upside' if en else 'Possible favorable') + '</h3><ul>' +
             ''.join('<li>' + E(x) + '</li>' for x in T['pos']) + '</ul></div><div class="dx-card dx-neg"><h3>' + ('Possible downside' if en else 'Risque défavorable') + '</h3><ul>' +
             ''.join('<li>' + E(x) + '</li>' for x in T['neg']) + '</ul></div></div></section>')
    o.append('<section id="signaux"><h2>' + E(T['h_signaux']) + '</h2><ol>' + ''.join('<li>' + E(x) + '</li>' for x in T['signaux']) + '</ol></section>')
    o.append('<section id="acteurs"><h2>' + E(T['h_acteurs']) + '</h2><div class="dx-grid">' +
             ''.join('<div class="dx-fact"><h3>' + E(a) + '</h3><p>' + E(b) + '</p></div>' for a, b in T['acteurs']) + '</div></section>')
    p = '/en' if en else ''
    o.append('<section id="liens"><h2>' + E(T['h_liens']) + '</h2><p>' + E(T['liens_intro']) + '</p><ul>')
    for sid, tf, te, rf, re_ in LIENS:
        o.append('<li><a href="%s/scenarios/%s">%s — %s</a> : %s</li>' % (p, sid.lower(), sid, E(h1_de(dist, sid, en)), E(re_ if en else rf)))
    o.append('</ul><div class="chips">' + ''.join('<a href="%s">%s</a>' % (h, E(t)) for h, t in T['sujets']) + '</div></section>')
    o.append('<section id="sources"><h2>' + E(T['h_sources']) + '</h2><ol>')
    for s in SOURCES:
        lec = {'primaire': ('source primaire', 'primary source'), 'secondaire': ('source secondaire', 'secondary source'), 'a_relire': ('à relire', 'to be checked')}[s['lecture']][1 if en else 0]
        o.append('<li id="%s"><a href="%s">%s</a> (%s) · %s. %s <strong>%s :</strong> %s</li>' % (
            s['id'], E(s['url']), E(s.get('titre_en', s['titre']) if en else s['titre']), s['date'], lec, E(s['en' if en else 'fr']), E(T['limite']), E(s['lim_en' if en else 'lim_fr'])))
    o.append('</ol></section>')
    o.append('<div class="citation"><b>' + E(T['cite']) + '</b><p>Clément RICHIN · Bascule IA · ' + E(T['title']) + ' · ' + D +
             ' · <a href="https://bascule-ia.org' + T['path'] + '">' + ('Permanent link' if en else 'Lien permanent') + '</a></p></div>')
    o.append('<p><a href="/data/scenarios-actifs.json">' + E(T['registre']) + '</a> · <a href="/data/' + DATA + '">' + ('JSON data' if en else 'Données JSON') + '</a></p>')
    return tete + ''.join(o) + pied


def donnees():
    F, N = S['fr'], S['en']
    return {
        'schema_version': '1.0', 'date': D, 'status': 'hypothese_observatoire',
        'rules': {'probabilities': "Règle de Clément du 17/12/2026 : chaque hypothèse porte des probabilités par horizon. Ce sont des jugements de Claude (Anthropic), révisables, pas des fréquences mesurées ; elles ne servent pas au classement.",
                  'languages': 'FR et EN publiés ensemble.'},
        'entries': [{
            'id': SID, 'theme': 'Économie', 'title': F['title'], 'title_fr': F['title'], 'title_en': N['title'],
            'status': 'exploratoire', 'rank': None, 'author_type': 'observatory_hypothesis',
            'reference_lead': "Clément Richin, hypothèse de l'observatoire (17/12/2026)",
            'mechanism': F['intro'], 'mechanism_en': N['intro'],
            'pathway': [{'step': t, 'detail': d, 'state': s} for t, d, s in F['chemin']],
            'pathway_en': [{'step': t, 'detail': d, 'state': s} for t, d, s in N['chemin']],
            'event_proposed': F['q_event'], 'event_proposed_en': N['q_event'],
            'probability': {'type': 'jugement_claude_revisable', 'date': D,
                            'event_by_horizon': {h: v / 100 for (h, v) in [('2030-12-31', 10), ('2035-12-31', 30), ('2040-12-31', 50)]},
                            'rent_capture_2035': {'dirigeants_renforces': 0.45, 'detenteurs_du_calcul': 0.35, 'diffusion': 0.20},
                            'why': F['pourquoi'], 'raise_if': F['monter'], 'lower_if': F['baisser']},
            'consequences': {'favorable_non_mesure': F['pos'], 'defavorable_non_mesure': F['neg']},
            'signals': F['signaux'], 'signals_en': N['signaux'],
            'actors_and_decisions': [{'acteur': a, 'levier': b} for a, b in F['acteurs']],
            'actors_and_decisions_en': [{'actor': a, 'lever': b} for a, b in N['acteurs']],
            'related': [l[0] for l in LIENS], 'related_subjects': ['economie', 'industrie', 'organisations', 'capacites'],
            'sources': [s['id'] for s in SOURCES],
            'limitations': "Aucune mesure directe de l'exposition des dirigeants ; plusieurs chiffres sont des anticipations déclarées ; l'extrait d'Altman qui circule en décembre 2026 date de juillet 2025.",
            'added': {'date': D, 'by': "Claude (Anthropic), hypothèse de Clément du 17/12/2026, versée sur sa demande"}}],
        'sources': SOURCES,
        'relations': [{'from': SID, 'to': l[0], 'type': 'relie'} for l in LIENS],
    }


def lire(p):
    with open(p, encoding='utf-8', newline='') as h:
        return h.read()


def ecrire(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='') as h:
        h.write(t)


def relier(dist):
    for en in (False, True):
        p = '/en' if en else ''
        lab = SID + ' — ' + S['en' if en else 'fr']['title']
        chip = '<a href="%s/sujets/dirigeants-exposes">%s</a>' % (p, E(lab))
        h2 = 'The other futures on this subject</h2><div class="chips">' if en else 'Les autres futurs sur ce sujet</h2><div class="chips">'
        for sid, *_ in LIENS:
            f = os.path.join(dist, ('en/' if en else '') + 'scenarios/' + sid.lower() + '.html')
            t = lire(f)
            if 'sujets/dirigeants-exposes' in t:
                continue
            assert h2 in t, f
            ecrire(f, t.replace(h2, h2 + chip, 1))
        # Dossier Économie : carte après SC-150
        f = os.path.join(dist, ('en/' if en else '') + 'sujets/economie.html')
        t = lire(f)
        if 'data-scenario="' + SID + '"' not in t:
            i = t.index('<article class="future-option" data-scenario="SC-150">')
            j = t.index('</article>', i) + 10
            carte = ('<article class="future-option" data-scenario="%s"><span class="outlook neg">%s</span><span class="assessment-badge status-S">%s</span>'
                     '<h5><a href="%s/sujets/dirigeants-exposes">%s</a></h5><p class="fnote">%s</p><a class="text-link" href="%s/sujets/dirigeants-exposes">%s</a></article>') % (
                SID, 'Risk / adverse effect' if en else 'Risque / effet défavorable', 'To watch' if en else 'À surveiller', p, E(S['en' if en else 'fr']['title']),
                "Clément RICHIN, observatory hypothesis" if en else "Clément RICHIN, hypothèse de l&#x27;observatoire", p,
                'Pathway, probabilities, who can act' if en else 'Chemin, probabilités, qui peut agir')
            ecrire(f, t[:j] + carte + t[j:])


def registre(dist):
    f = os.path.join(dist, 'data/scenarios-actifs.json')
    if not os.path.exists(f):
        return
    t = lire(f)
    d = json.loads(t)
    if any(a['id'] == SID for a in d['active']):
        return
    d['active'].append({'id': SID, 'title': S['fr']['title'], 'theme': 'Économie', 'source': '/data/' + DATA, 'page': '/sujets/dirigeants-exposes'})
    d['rules']['probabilities_sc181'] = ("Depuis la règle de Clément du 17/12/2026, une hypothèse nouvelle porte des probabilités par horizon "
                                         "(jugement de Claude, révisable), sans effet sur le classement. Premier cas : SC-181.")
    s = json.dumps(d, ensure_ascii=False, indent=2) + '\n'
    ecrire(f, s.replace('\n', '\r\n') if '\r\n' in t else s)


def plan(dist):
    f = os.path.join(dist, 'sitemap.xml')
    if not os.path.exists(f):
        return
    t = lire(f)
    if 'sujets/dirigeants-exposes' in t:
        return
    lignes = ''.join('<url><loc>https://bascule-ia.org%s</loc><lastmod>%s</lastmod></url>\n' % (u, D) for u in ('/sujets/dirigeants-exposes', '/en/sujets/dirigeants-exposes'))
    ecrire(f, t.replace('</urlset>', lignes + '</urlset>', 1))


def main(dist):
    ecrire(os.path.join(dist, 'data', DATA), json.dumps(donnees(), ensure_ascii=False, indent=2) + '\n')
    ecrire(os.path.join(dist, 'sujets/dirigeants-exposes.html'), page(dist, 'fr'))
    ecrire(os.path.join(dist, 'en/sujets/dirigeants-exposes.html'), page(dist, 'en'))
    relier(dist)
    registre(dist)
    plan(dist)
    print('installé :', SID, dist)


if __name__ == '__main__':
    main(sys.argv[1])
