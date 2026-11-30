# -*- coding: utf-8 -*-
"""Contrôles rejouables depuis le ZIP seul. Usage, depuis la racine du paquet : python3 methode/rejouer.py
Ne télécharge rien. Vérifie le manifeste (chemins normalisés, empreintes exactes), recalcule les tables et les résultats de l'observation
à partir des registres, contrôle les citations sur les textes et extraits fournis et les passages officiels sur les pages fournies.
Une citation retrouvée prouve qu'elle figure dans le texte, pas que son interprétation est juste."""
import sys, os, re, csv, json
try: sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception: pass
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(ICI); sys.path.insert(0, ICI)
import tables as T, chemins as CH, observation as OB
J = lambda p: CH.chemin_local(R, p)
lire = lambda p: list(csv.DictReader(open(J(p), encoding='utf-8', newline=''), delimiter=';'))
brut = lambda p: [l for l in csv.reader(open(J(p), encoding='utf-8', newline=''), delimiter=';')]
norm = lambda s: re.sub(r'\s+', ' ', (s or '').replace('\xa0', ' ').replace('’', "'").replace('­', '')).strip()
ok = True
def t(n, c, info=''):
    global ok; ok &= bool(c); print(('OK       ' if c else 'ANOMALIE ') + n + (' — ' + info if info else ''))
REG = lire('registres/REGISTRE-ACCORDS-ENTREPRISE.csv'); COMP = lire('registres/REGISTRE-CANDIDATS-COMPLEMENTAIRES.csv'); BR = lire('registres/REGISTRE-ACCORDS-DE-BRANCHE.csv'); ENG = lire('decisifs/CAS-DECISIFS.csv'); CIT = lire('decisifs/CITATIONS-DES-CAS-DECISIFS.csv')
C = json.load(open(J('donnees/comptages_de_recherche.json'), encoding='utf-8'))
print('1. Manifeste')
manquants, en_trop, differents = CH.controler(R); M = CH.lire_manifeste(J('MANIFESTE-SHA256.txt'))
t(f'{len(M)} fichiers au manifeste : aucun manquant, aucun en trop, empreintes conformes', not (manquants or en_trop or differents), ' ; '.join(f'{n} : {", ".join(v[:3])}' for n, v in (('manquants', manquants), ('hors manifeste', en_trop), ('empreinte différente', differents)) if v))
print('2. Tables et résultats recalculés à partir des registres')
S = lambda rows: [[str(c) for c in l] for l in rows]
for nom, calc in (('tables/COMPARAISON-DES-REGLES.csv', lambda: T.comparaison(ENG, REG)), ('tables/UNITES-DE-COMPTE.csv', lambda: T.unites(ENG, REG)), ('tables/RESULTATS-PAR-PERIMETRE.csv', lambda: T.perimetres(REG)), ('tables/COUVERTURE-ET-DEDOUBLONNAGE.csv', lambda: T.couverture(COMP, C)),
                  ('observation/OBSERVATION-RESULTATS.csv', lambda: OB.resultats(ENG, REG, COMP, C)), ('observation/OBSERVATION-PERIMETRE.csv', lambda: OB.perimetre(REG, COMP, C, BR, ENG)), ('observation/ENGAGEMENTS-QUATRE-NIVEAUX.csv', lambda: OB.niveaux(ENG))):
    t(f'{nom} identique au recalcul', S(calc()) == brut(nom))
print('3. Cohérence des registres et des rattachements')
ids = [r['identifiant'] for r in REG]
t(f'registre d’entreprise : {len(REG)} lignes, identifiants uniques', len(set(ids)) == len(ids))
t('chaque engagement renvoie à des textes présents au registre, et réciproquement', {x for e in ENG for x in e['textes'].split(' | ')} == {r['identifiant'] for r in REG if r['engagement']})
t('complément : aucun doublon avec le registre des motifs fixés', not ({c['identifiant'] for c in COMP} & {r['identifiant'] for r in REG if r['origine_du_candidat'] == 'motif fixé'}) and len({c['identifiant'] for c in COMP}) == len(COMP))
t('un seul engagement substantiel retenu', sum(1 for e in ENG if e['categorie'] == T.SUB and e['statut'] == 'retenu') == 1)
RA = lire('rattachements/RATTACHEMENTS-PROPOSES.csv'); EX = {x['identifiant'] for x in lire('rattachements/IDENTIFIANTS-EXISTANTS.csv')}
t(f'{len(RA)} rattachements : chaque objet visé figure dans la liste des identifiants existants', all(r['objet_existant'] in EX for r in RA))
t('chaque rattachement a une nature parmi les quatre prévues, une origine, une date, un statut et une limite', all(r['nature_du_lien'] in ('preuve d’un engagement écrit', 'contexte', 'condition possible', 'hypothèse') and r['origine'] and r['date'] and r['statut'] and r['limite'] for r in RA))
t('aucun rattachement ne présente un engagement écrit comme une preuve d’efficacité', not any(re.search(r"preuve d[’']efficacit|prouve l[’']effet|a prot[ée]g[ée]|a cr[ée][ée]", r['ce_que_le_lien_dit'], re.I) for r in RA))
PV = json.load(open(J('proposition/PROPOSITION-V2.json'), encoding='utf-8'))
t('proposition V2 : statut « proposé, non adopté », aucune estimation, seuil non arrêté', PV['statut'].startswith('proposé') and PV['estimation'] is None and PV['prevision_active'] is False and PV['seuil']['valeur'] is None)
obs = json.load(open(J('observation/OBSERVATION.json'), encoding='utf-8'))
t('observation : origine, date, statut et limites renseignés ; aucun pourcentage de probabilité', all(obs.get(k) for k in ('origine', 'date_d_arret_de_la_collecte', 'statut', 'limites')) and '%' not in json.dumps(obs, ensure_ascii=False))
print('4. Citations des cas décisifs, sur les textes intégraux fournis')
TXT = {}
for f in os.listdir(J('donnees/textes_integraux')):
    P = {}
    for l in open(os.path.join(J('donnees/textes_integraux'), f), encoding='utf-8'):
        m = re.match(r'§(\d+): (.*)', l)
        if m: P[int(m.group(1))] = m.group(2)
    TXT[f[:-4]] = P
n = a = 0
for c in CIT:
    P = TXT.get(c['identifiant'], {}); m = re.search(r'\d+', c['repere'] or ''); cit = norm(c['citation']); n += 1
    a += (bool(m) and cit in norm(P.get(int(m.group()), ''))) or cit in norm(' '.join(P.values()))
t(f'{a} citations sur {n} retrouvées mot pour mot dans le texte intégral', a == n)
t('chaque texte portant un engagement a son texte intégral dans le paquet', {x for e in ENG for x in e['textes'].split(' | ')} <= set(TXT))
print('5. Citations des lectures par extraits')
corpus = norm(' '.join(open(os.path.join(J('donnees/extraits'), f), encoding='utf-8').read() for f in sorted(os.listdir(J('donnees/extraits')))) + ' ' + ' '.join(' '.join(P.values()) for P in TXT.values()))
cr = [r for r in REG if r['clause_citee']]; tr = sum(norm(r['clause_citee']) in corpus for r in cr)
t(f'registre : {tr} clauses citées sur {len(cr)} retrouvées dans les extraits ou textes fournis', tr == len(cr))
ci = [c for c in COMP if c['clause_relevee']]; ti = sum(norm(c['clause_relevee']) in corpus for c in ci)
t(f'complément : {ti} clauses relevées sur {len(ci)} retrouvées dans les extraits', ti == len(ci))
print('6. Passages officiels, sur les pages fournies')
SRC = lire('pieces/SOURCES-OFFICIELLES.csv'); avec = [s for s in SRC if s['page_txt']]
tr = sum(norm(s['passage']).lower() in norm(open(J('pieces/pages_txt/' + s['page_txt']), encoding='utf-8').read()).lower() for s in avec)
t(f'{tr} passages sur {len(avec)} retrouvés dans les pages enregistrées ; {len(SRC) - len(avec)} passages relayés par un outil, sans page', tr == len(avec))
print('BILAN :', 'conforme' if ok else 'ANOMALIE'); sys.exit(0 if ok else 1)
