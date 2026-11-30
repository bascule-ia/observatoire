"""Rejoue le lot A2 : manifeste, comptes annoncés, et recalculs des points ouverts.
Usage : python3 -I rejouer.py   (depuis le dossier extrait)"""
import csv, hashlib, json, os, re, collections, sys
D = os.path.dirname(os.path.abspath(__file__)); ok = True
def chk(c, m):
    global ok; print(('OK   ' if c else 'ÉCHEC ') + m); ok &= bool(c)
# 1. manifeste
n = 0
for l in open(os.path.join(D, 'MANIFESTE-SHA256.txt'), encoding='utf-8'):
    h, p = l.rstrip('\n').split('  ', 1); n += 1
    chk(hashlib.sha256(open(os.path.join(D, p), 'rb').read()).hexdigest() == h, 'SHA ' + p)
# 2. comptes du tableau
R = list(csv.DictReader(open(os.path.join(D, 'PERTINENCE-ET-PART-IA-387-REFERENCES.csv'), encoding='utf-8'), delimiter=';'))
C = json.load(open(os.path.join(D, 'COMPTES-A2.json'), encoding='utf-8'))
chk(len(R) == C['lignes'] == 428, 'N1 428 lignes référence × événement')
chk(len({r['référence'] for r in R}) == C['références'] == 387, 'N2 387 références')
for k, col in (('Q1', 'Q1 population, champ, période : verdict'), ('Q2', 'Q2 part de l’IA : verdict'), ('rôle', 'rôle dans la fiche'), ('revue', 'revue A2')):
    chk(dict(collections.Counter(r[col] for r in R)) == C[k], 'N3 répartition ' + k)
chk(sum(r['rôle dans la fiche'] == 'carte' for r in R) == 130, 'N4 130 lignes de carte, placées en tête')
chk(all(r['rôle dans la fiche'] == 'carte' for r in R[:130]), 'N4b cartes en tête')
# 3. points ouverts
pc = os.path.join(D, 'sources', 'pieces')
A = list(csv.DictReader(open(os.path.join(pc, 'acco_scan_20261123.csv'), encoding='utf-8'), delimiter=';'))
ia = lambda g: sum(int(r['n_mentions_ia'] or 0) > 0 for r in g)
strict = r'(?i)GPEC|GEPP|G\.P\.E\.C|gestion (prévisionnelle )?des emplois'
g21 = [r for r in A if '071' in r['themes'] or re.search(strict, r['titre'])]
g23 = [r for r in A if '071' in r['themes'] or re.search(strict + '|parcours professionnels', r['titre'])]
chk(len(A) == 1025 and len(g23) == 23 and len(g21) == 21 and ia(g23) == ia(g21) == 6, 'P5 accords : 1 025 ; 23 ou 21 selon la règle ; 6 mentions de l’IA')
t = open(os.path.join(pc, 'drees_apl_dixiemes.txt'), encoding='utf-8').read()
chk('| 3.86 | 4.07 | 4.28' in t and '1er dixième | 1.47 | 1.38 | 1.32' in t and '10e dixième | 5.67 | 5.63 | 5.65' in t and abs(5.65 / 1.32 - 4.28) < 0.01 and '4,1 fois' in t, 'P6 SAN-B1 : tableau 4,28 en 2024, note de lecture 4,1')
l170 = open(os.path.join(pc, 'eurostat_isoc_eb_ai_FR__lot13-achats.txt'), encoding='utf-8').read().split('\n')[169]
sc = open(os.path.join(pc, 'eurostat_isoc_eb_ai_FR__lot13-service-client.txt'), encoding='utf-8').read()
chk('GE250' in l170 and 'E_AI_PBAM' in l170 and 'FR (France)' in l170 and '28.53' in l170 and '28.53' not in sc, 'P2 PA-13 : ligne 170 de la copie achats ; absente de la copie service client')
s = re.sub(r'\s+', ' ', open(os.path.join(pc, 'sgdl_discours_prix_traduction_2024.txt'), encoding='utf-8').read())
chk('d’auteurs-traducteurs, 26 %, ont déjà constaté l’impact de l’IA générative' in s and '30 % des répondants sont des traducteurs' in s, 'P3-4 PMC-035 : 26 % « constaté l’impact » ; 30 % de traducteurs')
e = open(os.path.join(D, 'sources', 'eurofound_erm_204481.txt'), encoding='utf-8').read()
chk('technological developments, such as artificial intelligence' in e and '2,400 - 2,409' in e, 'P7-8 E1031 : la fiche Eurofound cite l’IA')
m = open(os.path.join(D, 'sources', 'cosydep_reprise_men.txt'), encoding='utf-8').read()
chk('financé à hauteur de 20 millions d’euros par France 2030, sera lancé' in m, 'P1 20 M€ : passage de la reprise du communiqué')
chk('Cloudflare' in open(os.path.join(D, 'sources', 'men_ia_mesures_2025-02-07.txt'), encoding='utf-8').read(), 'P1b refus d’accès de la page officielle documenté')
chk(len(list(csv.reader(open(os.path.join(D, 'POINTS-OUVERTS-A2.csv'), encoding='utf-8'), delimiter=';'))) == 9, 'N5 8 points ouverts')
print('\n%d fichiers au manifeste ; résultat : %s' % (n, 'tout concorde' if ok else 'ÉCARTS'))
sys.exit(0 if ok else 1)
