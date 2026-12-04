"""Installe les scénarios nouveaux SC-143 à SC-145 (fiches bancaires Kerbl) dans le site publié sans régénérer les pages en bloc.

Même méthode que hypothese-2026-12-04-usage-officieux/installer_pages_sc137.py, généralisée : les fiches de scénario et
les analyses d'impact sont reprises du gabarit (fusion/build.py), qui les reproduit à l'identique ; les pages
personnalisées (fiches de fonction, sujets) reçoivent seulement les cartes nouvelles, placées comme dans le gabarit ;
la sélection reçoit les cartes d'évaluation et ses compteurs. Idempotent.
Usage, depuis la racine de CAP :
  python3 -I bascule-ia/echanges/entrants/kerbl-2026-12-04-integration/installer_pages.py <sortie de fusion/build.py>
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from gabarit_pages import transform, transform_en  # noqa: E402

CAP = os.path.abspath(os.path.join(ICI, '../../../..')) + '/'
L = CAP + 'bascule-ia/dist/'
NOUVEAUX = ['SC-143', 'SC-144', 'SC-145']
DATE_FR, DATE_EN = '4 décembre 2026', '4 December 2026'
ENRICHIS = ['SC-114']
IMPACTS = ['impacts/finance.html']
PERSO = ['fiches/f-direction.html', 'fiches/f-finance-et-comptabilite.html', 'sujets/civilisation.html']


def lire(p):
    with open(p, encoding='utf-8', newline='') as h:
        return h.read()


def ecrire(p, t):
    with open(p, 'w', encoding='utf-8', newline='') as h:
        h.write(t)


def site(t):
    return t.replace('https://bascule-ia-demo.kzi33.chatgpt.site', 'https://bascule-ia.org').replace(' / AI Effects', '')


def carte_live(c, en):
    c = re.sub(r'(Échéance : |Timing: )(\d{4})</p>', lambda m: m.group(1) + m.group(2) + ' – ' + m.group(2) + '</p>', c)
    if en:
        return c.replace('Probability: not quantified</p>', 'Probability: not quantified in the dataset.</p>').replace(
            'No date given</p>', 'Horizon: not dated in the dataset</p>').replace('Timing: ', 'Horizon: ')
    return c.replace('Probabilité : non chiffrée</p>', 'Probabilité : non chiffrée dans la base.</p>').replace(
        'Échéance non datée</p>', 'Horizon : non daté dans la base</p>').replace('Échéance : ', 'Horizon : ').replace(
        'Clément Richin', 'Clément RICHIN')


ART = re.compile(r'<article class="future-option" data-scenario="(SC-\d+)">.*?</article>', re.S)


def blocs(h):
    """Découpe en blocs <details class="rung" id=…> (ou la page entière)."""
    ids = [m.group(1) for m in re.finditer(r'<details class="rung" id="([^"]+)"', h)]
    return ids or [None]


def zone(h, bid):
    if bid is None:
        return 0, len(h)
    s = h.index('id="' + bid + '"')
    e = h.find('<details class="rung"', s + 1)
    return s, (e if e >= 0 else len(h))


def cartes(rel, F, en):
    f, h = lire(F + rel), lire(L + rel)
    for bid in blocs(f):
        s, e = zone(f, bid)
        arts = [(m.group(1), m.group(0)) for m in ART.finditer(f, s, e)]
        for k, (sid, html) in enumerate(arts):
            if sid not in NOUVEAUX:
                continue
            hs, he = zone(h, bid)
            if 'data-scenario="' + sid + '"' in h[hs:he]:
                continue
            avant = next((a for a, _ in reversed(arts[:k]) if a not in NOUVEAUX or 'data-scenario="' + a + '"' in h[hs:he]), None)
            if avant:
                i = h.index('<article class="future-option" data-scenario="' + avant + '">', hs)
                j = h.index('</article>', i) + 10
            else:
                apres = next(a for a, _ in arts[k + 1:] if a not in NOUVEAUX)
                j = h.index('<article class="future-option" data-scenario="' + apres + '">', hs)
            assert j <= he, (rel, bid, sid)
            h = h[:j] + carte_live(html, en) + h[j:]
    ecrire(L + rel, h)


def main(F):
    F = F.rstrip('/') + '/'
    n = len(json.load(open(CAP + 'docs/pro/bascule-ia/scenarios-top100.json', encoding='utf-8'))['entries'])
    for en in (False, True):
        p = 'en/' if en else ''
        f = transform_en if en else transform
        for sid in NOUVEAUX:
            rel = p + 'scenarios/' + sid.lower() + '.html'
            h = f(lire(F + rel), lire(L + p + 'scenarios/sc-107.html'), rel[:-5])
            h = h.replace('Évaluation du dossier · 25 novembre 2026', 'Évaluation du dossier · ' + DATE_FR, 1)
            h = h.replace('Dossier assessment · 25 November 2026', 'Dossier assessment · ' + DATE_EN, 1)
            ecrire(L + rel, h)
        # SC-114 enrichi (source et signal du § 3.4) : la page du gabarit ne diffère de la page publiée que par ces ajouts.
        for sid in ENRICHIS:
            rel = p + 'scenarios/' + sid.lower() + '.html'
            ecrire(L + rel, f(lire(F + rel), lire(L + p + 'scenarios/sc-107.html'), rel[:-5]))
        for rel in IMPACTS:
            r = p + rel
            ecrire(L + r, f(lire(F + r), lire(L + r), r[:-5]))
        for rel in PERSO:
            cartes(p + rel, F, en)
        # Sélection
        r = p + 'selection.html'
        h, g = lire(L + r), lire(F + r)
        for sid in NOUVEAUX:
            lien = '/' + p + 'scenarios/' + sid.lower() + '.html#evaluation'
            if lien in h:
                continue
            m = re.search(r'<article class="assessment-card"[^>]*>(?:(?!<article).)*?' + re.escape(lien), g, re.S)
            art = site(g[m.start():g.index('</article>', m.start()) + 10])
            prec = re.findall(r'href="(/' + re.escape(p) + r'scenarios/sc-\d+\.html#evaluation)"', g[:m.start()])[-1]
            k = h.index('</article>', h.index(prec)) + 10
            h = h[:k] + art + h[k:]
        cnt = json.load(open(CAP + 'docs/pro/bascule-ia/evaluation/assessments.json', encoding='utf-8'))['counts']
        h = re.sub(r'<p class="intro">\d+ dossiers', '<p class="intro">%d dossiers' % n, h, count=1)
        h = re.sub(r'(<div class="assessment-counts"><div><strong>)\d+(</strong>.*?<div><strong>)\d+(</strong>.*?<div><strong>)\d+(</strong>)',
                   lambda m: m.group(1) + str(cnt['D']) + m.group(2) + str(cnt['S']) + m.group(3) + str(cnt['A']) + m.group(4), h, count=1, flags=re.S)
        ecrire(L + r, h)
    # Compteur sur toutes les pages
    for racine, _, fichiers in os.walk(L):
        for nom in fichiers:
            if nom.endswith('.html'):
                q = os.path.join(racine, nom)
                t = lire(q)
                u = re.sub(r'Comparer les \d+ évaluations', 'Comparer les %d évaluations' % n, t)
                u = re.sub(r'Compare all \d+ assessments', 'Compare all %d assessments' % n, u)
                if u != t:
                    ecrire(q, u)
    # Données et méthode
    for rel in ('data/catalog-fr.json', 'data/catalog-en.json'):
        ecrire(L + rel, site(lire(F + rel)))
    for rel in ('data/evaluations.json', 'data/impact-pathways.json', 'data/scenarios.json', 'evaluation-method.md'):
        crlf = '\r\n' in lire(L + rel)
        t = lire(F + rel).replace('\r\n', '\n')
        ecrire(L + rel, t.replace('\n', '\r\n') if crlf else t)
    sm = lire(L + 'sitemap.xml')
    for a in ('en/scenarios/sc-', 'scenarios/sc-'):
        for sid in NOUVEAUX:
            num = int(sid[3:])
            new = '<url><loc>https://bascule-ia.org/%s%03d</loc></url>' % (a, num)
            old = '<url><loc>https://bascule-ia.org/%s%03d</loc></url>' % (a, num - 1)
            if new not in sm:
                sm = sm.replace(old, old + '\n' + new, 1)
    ecrire(L + 'sitemap.xml', sm)
    print('installé :', NOUVEAUX)


if __name__ == '__main__':
    main(sys.argv[1])
