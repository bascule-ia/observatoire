#!/usr/bin/env python3
"""Contrôle avant publication du lot du 2/01/2027 : trois formulations ramenées à la source
(DOC-VEI-3079, 3083, 3087) et noms restés en français sur les pages anglaises.
Anciennes valeurs : anciennes-valeurs.json. Aucune probabilité. Idempotent."""
import json, os, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
def ouvrir(p): return open(R + p, encoding='utf-8', newline='').read()
def ecrire(p, t): open(R + p, 'w', encoding='utf-8', newline='').write(t)
J = []
def remplacer(p, a, n):
    t = ouvrir(p); k = t.count(a)
    if k: ecrire(p, t.replace(a, n)); J.append({'fichier': p, 'ancien': a, 'nouveau': n, 'occurrences': k})

FR = [("imposer des outils de contrôle aux utilisateurs",
       "obliger des services en ligne à fournir à leurs utilisateurs des outils de contrôle"),
      ("soit soit vers", "soit vers"),
      ("Le préjudice réel ou une pénalité de 1", "L'opérateur en faute doit le préjudice réel ou une pénalité de 1")]
for a, n in FR:
    for p in subprocess.check_output(['git', 'grep', '-lF', a, '--', 'dist', 'traduction', 'echanges/entrants/veille-2027-01-02-aa/pieces.json'], cwd=R, text=True, stderr=subprocess.DEVNULL).split() if subprocess.call(['git', 'grep', '-qF', a, '--', 'dist', 'traduction', 'echanges/entrants/veille-2027-01-02-aa/pieces.json'], cwd=R) == 0 else []:
        remplacer(p, a, n)

F = [
 ("edu-a1 edu-b1 edu-c2", "Inspection générale de l'éducation, du sport et de la recherche", "General Inspectorate of Education, Sport and Research"),
 ("pou-b1 pou-b4 pou-c1", "Sénat, commission de la culture", "French Senate, Culture Committee"),
 ("emp-t1 org-a1", "Sénat, délégation aux entreprises : Michallet, Garnier", "French Senate, Delegation for Enterprise: Michallet, Garnier"),
 ("san-c1", "HAS et CNIL", "HAS and CNIL"),
 ("lie-b1", "Ipsos bva pour le Groupe VYV et la CNIL", "Ipsos bva for Groupe VYV and the CNIL"),
 ("sta-b1", "confrontés depuis douze jours à la gestion de crise", "facing crisis management for twelve days"),
 ("sta-b1", "La date de retour à un fonctionnement normal reste inconnue", "The date of return to normal operation remains unknown"),
]
pages = [('dist/en/evenements/evt-%s.html' % e, a, n) for es, a, n in F for e in es.split()]
pages += [('dist/en/scenarios/sc-023.html', "Fédération nationale des syndicats de Chine", "All-China Federation of Trade Unions"),
          ('dist/en/scenarios/sc-146.html', "chambre argentine de l'industrie du logiciel", "Argentine Chamber of the Software Industry"),
          ('dist/en/scenarios/sc-146.html', "chambre argentine de l&#x27;industrie du logiciel", "Argentine Chamber of the Software Industry"),
          ('dist/en/scenarios/sc-078.html', "reprise par Tencent News", "republished by Tencent News")]
m = json.loads(ouvrir('traduction/memoire-en.json'))
for p, a, n in pages:
    remplacer(p, a, n)
if J:
    if not os.path.exists(ICI + '/anciennes-valeurs.json'):
        open(ICI + '/anciennes-valeurs.json', 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1) + '\n')
for _, a, n in pages:
    if '&#' not in a: m['annotations'].setdefault(a, n)
t = ouvrir('traduction/memoire-en.json')
d = json.loads(t)
if any(k not in d['annotations'] for k in m['annotations']):
    ind = 1 if '\n "' in t[:200] else 2
    ecrire('traduction/memoire-en.json', json.dumps(m, ensure_ascii=False, indent=ind) + ('\n' if t.endswith('\n') else ''))
print(len(J), 'remplacements')
