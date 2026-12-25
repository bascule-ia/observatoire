#!/usr/bin/env python3
"""Refuse de publier des données personnelles, des données de client ou des secrets. Ce dépôt est PUBLIC.

  python3 -B echanges/outils/controle_donnees.py [base] [lot]   ce que le lot ajoute (par défaut origin/main HEAD)
  python3 -B echanges/outils/controle_donnees.py --tout         tous les fichiers suivis (état des lieux)
  … --reperes FICHIER                                           ajoute une liste privée (une expression par ligne)

La liste privée (noms de clients, de proches) ne doit JAMAIS être dans ce dépôt : elle vient de --reperes
ou de la variable REPERES_PRIVES. La valeur trouvée n'est jamais affichée : les journaux sont publics.
Filet, pas une preuve : les noms et les situations se relisent aussi à l'œil.
"""
import io, os, re, subprocess, sys, zipfile

PUBLIQUES = re.compile(r'@(exemple\.com|example\.(com|org)|bascule-ia\.org|users\.noreply\.github\.com)$'
                       r'|^noreply@|[.@]gouv\.fr$|@(senat|assemblee-nationale)\.fr$', re.I)
REGLES = {
    'adresse e-mail': re.compile(r'(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]{1,64}@(?:[A-Za-z0-9-]{1,63}\.){1,8}[A-Za-z]{2,24}'),
    'numéro de téléphone': re.compile(r'(?<![\w.,/-])(?:\+33[ .-]?[1-9](?:[ .-]?\d{2}){4}|0[1-9]([ .-]?)\d{2}(?:\1\d{2}){3})(?![\w,-]|\.\d)'),
    'IBAN': re.compile(r'\bFR\d{2}(?: ?[0-9A-Z]{4}){5} ?[0-9A-Z]{3}\b'),
    'numéro de sécurité sociale': re.compile(r'(?<![\w.,-])[12] ?\d{2} ?(?:0[1-9]|1[0-2]) ?(?:\d{2}|2[AB]) ?\d{3} ?\d{3} ?\d{2}(?![\w,]|\.\d)'),
    'clé ou jeton': re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{40,}'
                              r'|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xkeysib-[0-9a-f]{40,})'),
    'chemin d\'un poste': re.compile(r'[A-Za-z]:(?:\\|/)+Users(?:\\|/)|/mnt/project-files|CAP-prive'),
    'lien privé': re.compile(r'(?:drive|docs)\.google\.com/|claude\.ai/(?:artifact|public/artifacts)/|client\.corobor\.fr/|\.chatgpt\.site'),
}
# Extensions qu'on ne sait pas relire : leur ajout demande un regard humain (--tout les ignore).
ILLISIBLES = re.compile(r'\.(pdf|docx?|xlsx?|pptx?|odt|mp3|m4a|wav|mp4|mov|7z|rar|gz|sqlite|db)$', re.I)
IMAGES = re.compile(r'\.(png|jpe?g|webp|gif|ico|svgz|woff2?|ttf)$', re.I)
CE_FICHIER = 'echanges/outils/controle_donnees.py'


def iban_valide(v):
    v = v.replace(' ', '')
    return int(''.join(str(int(c, 36)) for c in v[4:] + v[:4])) % 97 == 1


def nir_valide(v):
    """La clé (deux derniers chiffres) écarte les longs nombres sans rapport."""
    v = v.replace(' ', '').replace('2A', '19').replace('2B', '18')
    return 97 - int(v[:13]) % 97 == int(v[13:])


def chercher(texte, privees, deja=frozenset()):
    """Catégories trouvées dans une ligne, hors valeurs « deja » publiées. Ne renvoie jamais la valeur."""
    trouve = []
    for nom, motif in REGLES.items():
        if nom == 'adresse e-mail' and '@' not in texte:
            continue
        for m in motif.finditer(texte):
            v = m.group(0)
            if v in deja:
                continue
            if nom == 'adresse e-mail' and (PUBLIQUES.search(v) or re.search(r'\.(png|jpe?g|webp|svg)$', v)):
                continue
            if nom == 'IBAN' and not iban_valide(v):
                continue
            if nom == 'numéro de sécurité sociale' and not nir_valide(v):
                continue
            trouve.append(nom)
            break
    if any(m.group(0) not in deja for p in privees for m in p.finditer(texte)):
        trouve.append('repère privé (client ou proche)')
    return trouve


def valeurs(contenu, privees):
    """Tout ce qu'une version antérieure publiait déjà."""
    texte = contenu.decode('utf-8', 'replace')
    motifs = [m for n, m in REGLES.items() if n != 'adresse e-mail' or '@' in texte]
    return {m.group(0) for motif in [*motifs, *privees] for m in motif.finditer(texte)}


def git(*args):
    return subprocess.run(['git', '-c', 'core.quotepath=off', *args], capture_output=True, check=True).stdout.decode('utf-8', 'replace')


_lecteur = None


def lire(ref, chemin):
    """Contenu d'un fichier à une version, par un seul processus git (des milliers de fichiers)."""
    global _lecteur
    if _lecteur is None:
        _lecteur = subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    _lecteur.stdin.write(f'{ref}:{chemin}\n'.encode())
    _lecteur.stdin.flush()
    entete = _lecteur.stdout.readline().split()
    if len(entete) != 3:
        sys.exit(f'Fichier illisible dans git : {chemin}')
    return _lecteur.stdout.read(int(entete[2]) + 1)[:-1]


def examiner(chemin, contenu, privees, lignes=None, nouveau=False, deja=frozenset()):
    """contenu : octets du fichier ; lignes : numéros ajoutés (None = tout)."""
    refus = [f'{chemin} : {c} dans le nom du fichier' for c in chercher(chemin, privees)] if lignes is None or nouveau else []
    if ILLISIBLES.search(chemin):
        return refus + ([f'{chemin} : format non relisible, à ne pas publier sans relecture'] if nouveau else [])
    if IMAGES.search(chemin):
        if b'Exif\0\0' in contenu and (b'\x88\x25' in contenu or b'\x25\x88' in contenu):
            refus.append(f'{chemin} : image avec peut-être une position GPS, retirer les métadonnées')
        return refus
    if chemin.endswith('.zip'):
        with zipfile.ZipFile(io.BytesIO(contenu)) as z:
            for n in z.namelist():
                if not n.endswith('/'):
                    refus += examiner(f'{chemin}!{n}', z.read(n), privees, nouveau=nouveau)
        return refus
    for i, ligne in enumerate(contenu.decode('utf-8', 'replace').split('\n'), 1):
        if lignes is None or i in lignes:
            refus += [f'{chemin}:{i} : {c}' for c in chercher(ligne, privees, deja)]
    return refus


def lignes_ajoutees(avant, apres):
    """Numéros des lignes d'apres absentes d'avant (les fichiers générés tiennent parfois sur une seule ligne)."""
    anciennes = set(avant.split(b'\n'))
    return {i for i, l in enumerate(apres.split(b'\n'), 1) if l not in anciennes}


def comparer(depart, lot, privees):
    """Ce que « lot » ajoute par rapport à « depart »."""
    refus = []
    statut = git('diff', '--name-status', '--no-renames', '-z', depart, lot).split('\0')[:-1]
    for etat, f in zip(statut[::2], statut[1::2]):
        if etat == 'D' or f == CE_FICHIER:
            continue
        apres = lire(lot, f)
        if etat == 'A' or ILLISIBLES.search(f) or IMAGES.search(f) or f.endswith('.zip'):
            refus += examiner(f, apres, privees, nouveau=True)
        else:
            avant = lire(depart, f)
            ajoutees = lignes_ajoutees(avant, apres)
            trouves = examiner(f, apres, privees, ajoutees)
            if trouves:  # ce qui était déjà publié dans ce fichier ne compte pas
                trouves = examiner(f, apres, privees, ajoutees, deja=valeurs(avant, privees))
            refus += trouves
    return refus


def main(argv):
    liste = os.environ.get('REPERES_PRIVES', '')
    if '--reperes' in argv:
        i = argv.index('--reperes')
        with open(argv[i + 1], encoding='utf-8') as f:
            liste += '\n' + f.read()
        del argv[i:i + 2]
    privees = [re.compile(l.strip(), re.I) for l in liste.splitlines() if l.strip() and not l.startswith('#')]
    refus = []
    if argv == ['--tout']:
        for f in filter(None, git('ls-files', '-z').split('\0')):
            if f != CE_FICHIER and os.path.isfile(f):
                with open(f, 'rb') as h:
                    refus += examiner(f, h.read(), privees)
    else:
        base, lot = (argv + ['origin/main', 'HEAD'][len(argv):])[:2]
        depart = git('merge-base', base, lot).strip()
        refus += comparer(depart, lot, privees)
        # Ce qui a été ajouté puis retiré reste lisible dans l'historique public : chaque commit est relu.
        deja_dit = set(refus)
        for c in git('rev-list', '--no-merges', f'{depart}..{lot}').split():
            for r in comparer(f'{c}^', c, privees):
                if r not in deja_dit:
                    deja_dit.add(r)
                    refus.append(f'historique, commit {c[:8]} : {r}')
        # Les messages et les auteurs des commits sont publics eux aussi.
        for bloc in git('log', '--format=%h%x01%ae %ce %an %B%x00', f'{depart}..{lot}').split('\0'):
            if '\x01' in bloc:
                h, texte = bloc.strip().split('\x01', 1)
                refus += [f'commit {h} : {c}' for c in chercher(texte, privees)]
    print(f'Liste privée : {len(privees)} repères.' if privees else 'Liste privée absente : seuls les contrôles généraux sont faits.')
    if refus:
        print(f'PUBLICATION REFUSÉE, {len(refus)} point(s) à retirer ou à vérifier :')
        print('\n'.join(' - ' + r for r in refus[:60]))
        return 1
    print('Aucune donnée personnelle, de client ou secrète repérée.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
