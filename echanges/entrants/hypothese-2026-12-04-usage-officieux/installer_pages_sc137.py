"""Installe SC-137 dans le site publié (bascule-ia/dist) sans régénérer les pages en bloc.

Prérequis : ajouter_sc137.py, tools/bascule_ia_scenarios.py rank, puis docs/pro/bascule-ia/fusion/build.py
(sortie dans docs/pro/bascule-ia/fusion/dist). Même règle que le 1er décembre 2026 : seules les pages dont le gabarit
se reproduit à l'identique depuis fusion/build.py sont réécrites (vérifié : 270 fiches de scénarios sur 272, les deux
autres étant SC-112, retouchée à la main le 4/12) ; les pages personnalisées reçoivent seulement la carte de SC-137,
au format des cartes existantes. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/hypothese-2026-12-04-usage-officieux/installer_pages_sc137.py
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from gabarit_pages import transform, transform_en  # noqa: E402

CAP = os.path.abspath(os.path.join(ICI, '../../../..')) + '/'
F = CAP + 'docs/pro/bascule-ia/fusion/dist/'
L = CAP + 'bascule-ia/dist/'


def lire(p):
    with open(p, encoding='utf-8', newline='') as h:
        return h.read()


def ecrire(p, t):
    with open(p, 'w', encoding='utf-8', newline='') as h:
        h.write(t)


def site(t):
    return t.replace('https://bascule-ia-demo.kzi33.chatgpt.site', 'https://bascule-ia.org').replace(' / AI Effects', '')


def carte_live(card, en):
    if en:
        return card.replace('Probability: not quantified</p>', 'Probability: not quantified in the dataset.</p>').replace(
            'No date given</p>', 'Horizon: not dated in the dataset</p>')
    return card.replace('Probabilité : non chiffrée</p>', 'Probabilité : non chiffrée dans la base.</p>').replace(
        'Échéance non datée</p>', 'Horizon : non daté dans la base</p>').replace('Clément Richin', 'Clément RICHIN')


def carte(fus, bloc_id):
    s = fus.index('id="' + bloc_id + '"') if bloc_id else 0
    i = fus.index('<article class="future-option" data-scenario="SC-137">', s)
    return fus[i:fus.index('</article>', i) + 10]


def inserer_carte(rel, bloc_id, apres, en):
    if 'data-scenario="SC-137"' in lire(L + rel) and rel.count('/') and bloc_id is None:
        return
    h = lire(L + rel)
    c = carte_live(carte(lire(F + rel), bloc_id), en)
    s = h.index('id="' + bloc_id + '"') if bloc_id else 0
    fin_bloc = h.find('</details>', s) if bloc_id else len(h)
    if 'data-scenario="SC-137"' in h[s:fin_bloc]:
        return
    i = h.index('<article class="future-option" data-scenario="' + apres + '">', s)
    assert i < fin_bloc, (rel, bloc_id)
    j = h.index('</article>', i) + 10
    ecrire(L + rel, h[:j] + c + h[j:])


def main():
    # 1. Fiches du scénario
    for en in (False, True):
        p = 'en/' if en else ''
        rel = p + 'scenarios/sc-137.html'
        f = transform_en if en else transform
        h = f(lire(F + rel), lire(L + p + 'scenarios/sc-107.html'), rel[:-5])
        # Le gabarit date toute évaluation du 25 novembre ; celle-ci est du 4 décembre (comme SC-112).
        h = h.replace('Évaluation du dossier · 25 novembre 2026', 'Évaluation du dossier · 4 décembre 2026', 1)
        h = h.replace('Dossier assessment · 25 November 2026', 'Dossier assessment · 4 December 2026', 1)
        ecrire(L + rel, h)
    # 2. Compteur des évaluations sur toutes les pages
    for racine, _, fichiers in os.walk(L):
        for n in fichiers:
            if n.endswith('.html'):
                q = os.path.join(racine, n)
                t = lire(q)
                u = t.replace('Comparer les 136 évaluations', 'Comparer les 137 évaluations').replace(
                    'Compare all 136 assessments', 'Compare all 137 assessments')
                if u != t:
                    ecrire(q, u)
    # 3. Pages reproduites à l'identique par le gabarit : analyses d'impact et guide « premiers emplois »
    for rel in ('impacts/travail.html', 'impacts/pouvoir.html', 'decisions/premiers-emplois.html'):
        for en in (False, True):
            r = ('en/' + rel) if en else rel
            f = transform_en if en else transform
            ecrire(L + r, f(lire(F + r), lire(L + r), r[:-5]))
    # 4. Sélection : carte d'évaluation et compteurs
    for en in (False, True):
        r = ('en/' if en else '') + 'selection.html'
        h, f = lire(L + r), lire(F + r)
        if 'sc-137.html' in h:
            continue
        m = re.search(r'<article class="assessment-card"[^>]*>(?:(?!<article).)*?sc-137\.html', f, re.S)
        art = site(f[m.start():f.index('</article>', m.start()) + 10])
        ancre = 'sc-136.html#evaluation'
        k = h.index('</article>', h.index(ancre)) + 10
        h = h[:k] + art + h[k:]
        h = h.replace('<p class="intro">136 dossiers', '<p class="intro">137 dossiers', 1)
        h = h.replace('<div><strong>78</strong>', '<div><strong>79</strong>', 1)
        ecrire(L + r, h)
    # 5. Cartes dans les pages personnalisées
    for en in (False, True):
        p = 'en/' if en else ''
        inserer_carte(p + 'fiches/f-rh-et-recrutement.html', 'f-rh-et-recrutement-cas-2', 'SC-134', en)
        inserer_carte(p + 'fiches/f-rh-et-recrutement.html', 'f-rh-et-recrutement-cas-4', 'SC-130', en)
        inserer_carte(p + 'fiches/f-juridique.html', 'f-juridique-cas-1', 'SC-130', en)
        inserer_carte(p + 'sujets/economie.html', None, 'SC-136', en)
    # 6. Données et méthode
    for rel in ('data/catalog-fr.json', 'data/catalog-en.json'):
        ecrire(L + rel, site(lire(F + rel)))
    for rel in ('data/evaluations.json', 'data/impact-pathways.json', 'data/scenarios.json', 'evaluation-method.md'):
        crlf = '\r\n' in lire(L + rel)
        t = lire(F + rel).replace('\r\n', '\n')
        ecrire(L + rel, t.replace('\n', '\r\n') if crlf else t)
    sm = lire(L + 'sitemap.xml')
    for a in ('en/scenarios/sc-', 'scenarios/sc-'):
        old = '<url><loc>https://bascule-ia.org/' + a + '136</loc></url>'
        new = '<url><loc>https://bascule-ia.org/' + a + '137</loc></url>'
        if new not in sm:
            sm = sm.replace(old, old + '\n' + new, 1)
    ecrire(L + 'sitemap.xml', sm)
    print('SC-137 installé dans le site')


if __name__ == '__main__':
    main()
