"""Construit l'instantané du dépôt public de Bascule IA depuis bascule-ia/ (décision de Clément du 30/11/2026).

Usage, depuis la racine de CAP :
    python3 -B bascule-ia/echanges/outils/exporter_depot_public.py <dossier_de_sortie> [--depot https://github.com/<compte>/<depot>]

Copie le site, les outils de reconstruction, les lots et la recherche ; ne republie pas les
textes intégraux d'études de tiers (dossiers « pieces ») ; remplace les liens vers le dépôt
privé et les chemins locaux ; puis refuse l'export si un marqueur de données personnelles
de CAP est trouvé. Rejouable : le dossier de sortie est vidé, sauf son dossier .git.
"""
import argparse
import pathlib
import re
import shutil
import sys

BASCULE = pathlib.Path(__file__).resolve().parents[2]
CAP = BASCULE.parent
A_COPIER = ['dist', 'variantes', 'echanges', 'recherche', 'check-v13.cjs', 'check-horizontal.cjs', 'PROVENANCE.json']
TEXTE = {'.html', '.js', '.cjs', '.css', '.json', '.md', '.txt', '.csv', '.py', '.xml', '.svg'}
# Marqueurs de la vie privée de CAP : leur présence bloque l'export.
INTERDITS = [r'isybuy', r'clement\.richin@', r'C:[\\/]+Users[\\/]+cleme', r'/home/user/cap-framework',
             r'github\.com/Kzi3/cap-framework', r'docs/perso', r'docs/pro/contrat', r'arr[êe]t maladie de Cl[ée]ment']


def ignorer(dossier, noms):
    return [n for n in noms if n.startswith('pieces') and (pathlib.Path(dossier) / n).is_dir()
            and 'echanges' in pathlib.Path(dossier).parts] + [n for n in noms if n in ('__pycache__', 'node_modules')]


def main():
    raise SystemExit('Désactivé le 21/12/2026 : ce dépôt est la seule source, un export écraserait le travail récent (VEILLE.md).')
    ap = argparse.ArgumentParser()
    ap.add_argument('sortie')
    ap.add_argument('--depot', default='https://github.com/bascule-ia/observatoire')
    a = ap.parse_args()
    depot = a.depot.rstrip('/')
    out = pathlib.Path(a.sortie).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for p in out.iterdir():
        if p.name != '.git':
            shutil.rmtree(p) if p.is_dir() else p.unlink()

    for nom in A_COPIER:
        src = BASCULE / nom
        shutil.copytree(src, out / nom, ignore=ignorer) if src.is_dir() else shutil.copy2(src, out / nom)
    shutil.copytree(BASCULE / 'depot-public', out, dirs_exist_ok=True)
    for nom in ('LICENSE', 'LICENCE-CONTENUS.md'):
        shutil.copy2(BASCULE / 'dist' / nom, out / nom)
    (out / 'referentiel').mkdir()
    shutil.copy2(CAP / 'docs/pro/bascule-ia/scenarios-top100.json', out / 'referentiel/scenarios-top100.json')

    remplacements = [
        (re.compile(r'https://github\.com/Kzi3/cap-framework/blob/main/docs/pro/bascule-ia/'), depot + '/blob/main/referentiel/'),
        (re.compile(r'https://github\.com/Kzi3/bascule-ia'), depot),
        (re.compile(r'C:(?:\\\\|\\|/)Users(?:\\\\|\\|/)cleme(?:(?:\\\\|\\|/)[^"\'\s,;)]*)?'), '<archive locale>'),
        (re.compile(r'/home/user/cap-framework'), '<dépôt de travail>'),
    ]
    alertes = []
    for f in out.rglob('*'):
        if not f.is_file() or '.git' in f.parts or f.suffix.lower() not in TEXTE or f.name == pathlib.Path(__file__).name:
            continue
        try:
            s = f.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            continue
        t = s
        for rx, rep in remplacements:
            t = rx.sub(rep, t)
        if t != s:
            f.write_text(t, encoding='utf-8')
        for motif in INTERDITS:
            for m in re.finditer(motif, t, re.I):
                alertes.append(f'{f.relative_to(out)} : {t[max(0, m.start()-40):m.end()+40]!r}')
    if alertes:
        print('EXPORT REFUSÉ, marqueurs de données privées :', *alertes[:30], sep='\n')
        sys.exit(1)
    n = sum(1 for f in out.rglob('*') if f.is_file() and '.git' not in f.parts)
    print(f'Dépôt public prêt : {n} fichiers dans {out} ; aucun marqueur de données privées.')


if __name__ == '__main__':
    main()
