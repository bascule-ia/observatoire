"""Traductions des ajouts du 21/12 (mannequins générés par IA) dans traduction/memoire-en.json, puis pose dans les pages anglaises
de SC-117 et SC-078 aux mêmes endroits que les pages françaises. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-mannequins-ia/pages_en.py"""
import csv, html, importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('a', ICI + '/integrer_mannequins.py'); a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
R = os.path.abspath(ICI + '/../../..') + '/'
SB = "BFM Tech, François Boyer (21/12/2026), from a Guardian investigation (19/12/2026)"
EN = {
    a.S117: ("2026-12-21 · Online fashion: according to a Guardian investigation, Asos shows AI-generated models (five images tested, all "
             "detected as manipulated) in a project launched to cut costs; Zalando says over 90% of its campaigns are at least AI-assisted; "
             "agencies describe models as \"extremely nervous\" about their future. — " + SB),
    a.S78: ("2026-12-21 · AI-generated model images are shown to Asos customers without telling them; no UK law requires disclosure and "
            "agencies are calling for labelling. — " + SB),
    a.C: ("2026-12-21 · Brands present AI as a complement: Asos says it combines real and generated photos and checks every image, Zalando "
          "and H&M speak of a complement rather than a replacement; no figure on jobs lost has been published. — " + SB),
}
FR_SRC = 'Source secondaire · Consultation : 2026-12-21'
FR_NOTE = "Vérification du 21 décembre 2026, lu dans la reprise de BFM (enquête du Guardian non lue directement)"
EN[FR_SRC] = 'Secondary source · Consulted: 2026-12-21'
EN[FR_NOTE] = "Check of 21 December 2026, read in BFM's report (the Guardian investigation was not read directly)"
M = R + 'traduction/memoire-en.json'
mem = json.load(open(M, encoding='utf-8')); mem['fr_en'].update(EN)
open(M, 'w', encoding='utf-8').write(json.dumps(mem, ensure_ascii=False, indent=1))
E = lambda s: html.escape(EN[s], quote=True)


def avant_fin(h, debut, bloc):
    i = h.find(debut); assert i >= 0, debut
    fin = min(x for x in (h.find('<h3>', i + len(debut)), h.find('</section>', i)) if x >= 0)
    return h[:fin] + bloc + h[fin:]


for sid, aj in a.AJOUTS.items():
    f = R + 'dist/en/scenarios/' + sid.lower() + '.html'
    h = open(f, encoding='utf-8').read()
    if E(aj['signals'][0]) in h:
        continue
    h = avant_fin(h, '<h3>Signals to watch</h3>', ''.join('<p>' + E(x) + '</p>' for x in aj['signals']))
    con = ''.join('<p>' + E(x) + '</p>' for x in aj['counterevidence'])
    if '<h3>Contradictory evidence</h3>' in h:
        h = avant_fin(h, '<h3>Contradictory evidence</h3>', con)
    else:
        i = h.find('<h3>Signals to watch</h3>'); fin = h.find('</section>', i)
        h = h[:fin] + '<h3>Contradictory evidence</h3>' + con + h[fin:]
    s_ = aj['sources'][0]
    bloc = ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
            % (s_['url'], html.escape(s_['author']), html.escape("Models and their agencies fear being replaced by artificial intelligence"), s_['date'], E(FR_SRC), E(FR_NOTE)))
    i = h.find('<h2>Sources and attribution</h2>'); fin = h.find('</section>', i)
    h = h[:fin] + bloc + h[fin:]
    open(f, 'w', encoding='utf-8').write(h); print('page EN :', sid)
