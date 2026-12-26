"""26/12/2026 (ai) : quatre cartes de référence restées à 2025 sur les pages anglaises après le lot (ag)
(le script cherchait « 15.0% », les pages écrivent « 15,0% »). Mêmes textes que le français et la mémoire
de traduction. Aucune probabilité, estimation, seuil ni état changé. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../..')
CAVEAT = ' 2026: NACE Rev. 2.1 scope; compare with 2025 with caution.'
VALEURS = {
    '15,0% in 2025': '27.5% in 2026 (15.0% in 2025)',
    '3,7% in 2025': '5.6% in 2026 (3.7% in 2025)',
    '2,9% in 2025': '5.1% in 2026 (2.9% in 2025)',
    '25,0% in 2025': '30.7% in 2026 (25.0% in 2025)',
}
PAGES = ['evenements/evt-org-a1', 'evenements/evp-ppo2-a1', 'evenements/evp-ppo3-a1', 'evenements/evp-pd5-a1', 'parcours']


def carte(m):
    bloc = m[0]
    for a, b in VALEURS.items():
        if re.match(r'(<p>Eurostat · |<li>)' + re.escape(a) + r'[ <]', bloc):
            bloc = bloc.replace(a, b, 1)
            bloc = bloc.replace('EU-27: 3.14% in 2025.', 'EU-27: 5.4% in 2026 (3.14% in 2025). French 2025 value estimated by Eurostat in the 2026 dataset.')
            bloc = bloc.replace('for all 10+: 4.48% (', 'for all 10+: 4.48% in 2025 (')
            k = max(bloc.rfind('</p>'), bloc.rfind('</span>'))
            avant = bloc[:k] if bloc[:k].endswith('.') else bloc[:k] + '.'
            return avant + CAVEAT + bloc[k:]
    return bloc


for p in PAGES:
    f = 'dist/en/%s.html' % p
    t = open(f, encoding='utf-8', newline='').read()
    n = re.sub(r'(?:<p>Eurostat · |<li>)(?:15,0|3,7|2,9|25,0)% in 2025[ <].*?(?:</p></div>|</li>)', carte, t)
    open(f, 'w', encoding='utf-8', newline='').write(n)
    print(f, 'modifiée' if n != t else 'inchangée')
