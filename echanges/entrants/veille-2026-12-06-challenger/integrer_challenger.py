"""6/12/2026 : mise en perspective du chiffre Challenger de novembre 2026 (DOC-VEI-0210, déjà versé le 4/12).
Le document et ses trois grandeurs (20 992 en novembre, 142 393 depuis janvier, 214 218 depuis 2023) sont déjà dans la base.
Ce script ajoute les quatre repères que la même page donne pour situer le chiffre : octobre 2026, pic de mai 2026,
part sur onze mois et comparaison avec les onze premiers mois de 2025. Chaque passage est contrôlé mot pour mot
dans la page lue (texte extrait non republié : seule son empreinte SHA-256 est gardée dans CONTROLE.json).
Idempotent. Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine du dépôt : python3 -I echanges/entrants/veille-2026-12-06-challenger/integrer_challenger.py --page <page.html> [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os, re

DOC = 'DOC-VEI-0210'
G = "Annonces de suppressions d'emplois motivées par l'IA"
BASE = dict(document=DOC, territoire='États-Unis', nature='annonce à motif déclaré', passage_verifie='oui')
AJOUTS = [
    dict(grandeur=G, valeur='1 265', unite='suppressions annoncées', periode='octobre 2026',
         passage='up from 1,265 in October'),
    dict(grandeur=G, valeur='38 579', unite='suppressions annoncées (plus haut mensuel de 2026 avant novembre)', periode='mai 2026',
         passage='It is the highest monthly total for AI since May, when it was cited for 38,579 cuts'),
    dict(grandeur="Part de l'IA comme motif déclaré dans les suppressions annoncées", valeur='21', unite='% (environ)', periode='janvier-novembre 2026',
         passage='approximately 21% of all cuts'),
    dict(grandeur=G, valeur='54 694', unite='suppressions annoncées (2026 : +160 %)', periode='janvier-novembre 2025',
         passage='up 160% from the 54,694 attributed to AI through November 2025'),
]


def texte(page):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', open(page, encoding='utf-8', errors='ignore').read()))
    return re.sub(r'\s+', ' ', t.replace('’', "'"))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--page', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    t = texte(a.page)
    for r in AJOUTS:
        assert r['passage'] in t, r['passage']
    Q = racine + 'dist/exports-v13/donnees_quantitatives.csv'
    src = open(Q, encoding='utf-8', newline='').read()
    champs = next(csv.reader(io.StringIO(src), delimiter=';'))
    lignes = list(csv.DictReader(io.StringIO(src), delimiter=';'))
    deja = {(r['document'], r['passage']) for r in lignes}
    nouv = [dict(BASE, **r) for r in AJOUTS if (DOC, r['passage']) not in deja]
    print(len(nouv), 'ligne(s) à ajouter')
    if not a.ecrire or not nouv:
        return
    # insérées juste après les lignes existantes du même document
    i = max(n for n, r in enumerate(lignes) if r['document'] == DOC) + 1
    lignes[i:i] = [{c: r.get(c, '') for c in champs} for r in nouv]
    with open(Q, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n'); w.writeheader(); w.writerows(lignes)
    K = racine + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    dq = k['donnees_quantitatives']
    j = max(n for n, r in enumerate(dq) if r['document'] == DOC) + 1
    dq[j:j] = [{c: r.get(c, '') for c in champs} for r in nouv]
    k['meta'].setdefault('complements', []).append({'date': '2026-12-06', 'famille': 'SOIR-2026-12-04', 'objet':
        "Challenger novembre 2026 (DOC-VEI-0210) mis en perspective : octobre 2026, pic de mai 2026, part sur onze mois, comparaison avec 2025.",
        'controle_des_passages': {'passage retrouvé': len(nouv)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sha = hashlib.sha256(t.encode('utf-8')).hexdigest()
    json.dump({'page': 'https://www.challengergray.com/blog/challenger-report-november-2026-job-cut-plans-rise-71/', 'lue_le': '2026-12-06',
               'sha256_texte_extrait': sha, 'passages_retrouves': [r['passage'] for r in AJOUTS]},
              open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
