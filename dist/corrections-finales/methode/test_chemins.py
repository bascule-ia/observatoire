# -*- coding: utf-8 -*-
"""Contrôle ciblé des deux écritures de chemin (barres obliques et antislashs).
Les chemins de type Windows sont fabriqués avec le module ntpath de Python, qui applique les règles de Windows sur n'importe quel système.
Ce test n'a pas été exécuté sous Windows : il vérifie la normalisation, pas le comportement d'un système Windows réel.
Usage : python3 methode/test_chemins.py"""
import sys, os, ntpath, posixpath, tempfile, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import chemins as C
ok = True
def t(n, c):
    global ok; ok &= bool(c); print(('OK       ' if c else 'ANOMALIE ') + n)
t('antislashs et barres obliques donnent le même chemin', C.normaliser('donnees\\extraits\\algo_lot0.txt') == C.normaliser('donnees/extraits/algo_lot0.txt') == 'donnees/extraits/algo_lot0.txt')
t('le préfixe « ./ » ou « .\\ » est retiré', C.normaliser('./registres/a.csv') == C.normaliser('.\\registres\\a.csv') == 'registres/a.csv')
w = ntpath.relpath(ntpath.join('C:\\paquet', 'decisifs', 'CAS-DECISIFS.csv'), 'C:\\paquet'); p = posixpath.relpath(posixpath.join('/paquet', 'decisifs', 'CAS-DECISIFS.csv'), '/paquet')
t(f'chemin relatif calculé selon les règles de Windows ({w!r}) et selon celles de Linux ({p!r}) : même forme normalisée', C.normaliser(w) == C.normaliser(p) == 'decisifs/CAS-DECISIFS.csv')
t('deux fichiers différents restent différents', C.normaliser('a\\b.txt') != C.normaliser('a\\c.txt') and C.normaliser('a/b.txt') != C.normaliser('ab.txt'))
with tempfile.TemporaryDirectory() as d:
    os.makedirs(os.path.join(d, 'x', 'y')); open(os.path.join(d, 'x', 'y', 'f.txt'), 'w').write('contenu'); open(os.path.join(d, 'g.txt'), 'w').write('autre')
    h1 = hashlib.sha256(b'contenu').hexdigest(); h2 = hashlib.sha256(b'autre').hexdigest()
    for nom, lignes in (('manifeste écrit avec des barres obliques', [f'{h1}  x/y/f.txt', f'{h2}  g.txt']), ('manifeste écrit avec des antislashs', [f'{h1}  x\\y\\f.txt', f'{h2}  .\\g.txt']), ('manifeste avec fins de ligne Windows', [f'{h1}  x/y/f.txt\r', f'{h2}  g.txt\r'])):
        open(os.path.join(d, 'MANIFESTE-SHA256.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lignes) + '\n'); t(nom + ' : conforme', C.controler(d) == ([], [], []))
    open(os.path.join(d, 'MANIFESTE-SHA256.txt'), 'w', encoding='utf-8').write(f'{h2}  x\\y\\f.txt\n{h2}  g.txt\n'); t('une empreinte fausse est détectée, quelle que soit l’écriture du chemin', C.controler(d) == ([], [], ['x/y/f.txt']))
    open(os.path.join(d, 'MANIFESTE-SHA256.txt'), 'w', encoding='utf-8').write(f'{h1}  x/y/f.txt\n'); t('un fichier hors manifeste est détecté', C.controler(d) == ([], ['g.txt'], []))
    open(os.path.join(d, 'MANIFESTE-SHA256.txt'), 'w', encoding='utf-8').write(f'{h1}  x/y/f.txt\n{h2}  g.txt\n{h2}  absent\\h.txt\n'); t('un fichier manquant est détecté', C.controler(d) == (['absent/h.txt'], [], []))
print('système d’exécution :', sys.platform, '— séparateur local :', repr(os.sep))
print('BILAN :', 'conforme' if ok else 'ANOMALIE'); sys.exit(0 if ok else 1)
