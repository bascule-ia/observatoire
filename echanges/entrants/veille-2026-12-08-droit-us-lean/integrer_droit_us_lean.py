"""8/12/2026 : Lexifina dit avoir « débogué » le droit fédéral américain en le formalisant dans Lean.
Point de départ : une capture r/singularity partagée par Clément (« 65,000+ errors, including 1,500+ logic bugs »). Le titre
Reddit n'est pas versé tel quel : la source donne 67 422 défauts au total (26 186 prouvés dans Lean + 7 750 par scripts et notes
officielles + 33 486 par lecture confirmée) et 4 626 erreurs logiques signalées, dont 2 365 confirmées par une seconde lecture ;
le chiffre « 1 500+ » n'y figure pas. L'exemple du médicament pour porcs (21 CFR 520.441(d)(4)(iii)(C)) est contrôlé dans le
texte officiel (édition annuelle 2025 du CFR, govinfo). Chaque passage est contrôlé mot pour mot ; seule l'empreinte SHA-256 du
texte extrait est gardée dans CONTROLE.json. Idempotent. Aucune probabilité, aucun rang ni verdict modifié.
Script repris de veille-2026-12-06-poincare-4d (même mécanique).
Usage, depuis la racine du dépôt :
  python3 -I echanges/entrants/veille-2026-12-08-droit-us-lean/integrer_droit_us_lean.py --blog <blog.html> --cfr <cfr.xml> [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-08'
FAM = 'DROIT-2026-12-08'
BLOG = 'https://lexifina.com/blog/logical-errors-in-us-law'
CFR = 'https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol6/xml/CFR-2025-title21-vol6-sec520-441.xml'

DOCS = [
    dict(cle='blog', url=BLOG, titre="Formally detecting logical errors in US law",
         auteurs='Alan Yahya', institutions='Lexifina (éditeur de logiciels juridiques)', date_publication='2026-12-05',
         type="article de blog d'entreprise (non relu par des pairs)", langue='anglais', perimetre_geographique='États-Unis (droit fédéral)',
         methodologie="Constitution, US Code et Code of Federal Regulations convertis depuis les XML officiels en valeurs de l'assistant de preuve Lean : 302 443 sections, 2,6 millions de subdivisions, renvois vérifiés par le noyau Lean. Quatre méthodes combinées : preuves Lean, scripts de détection, notes officielles (tables de sections déplacées, lois déclarées inconstitutionnelles) et lecture confirmée par une seconde lecture. Méthode appliquée aussi à un projet de loi (H.R. 930) corrigé puis revérifié. La part de l'IA dans la lecture n'est pas décrite.",
         conclusions="[affirmé par l'auteur] 4 626 erreurs logiques signalées dans le droit fédéral, dont 2 365 tiennent après une seconde lecture face au texte officiel (contradictions de chiffres, de règles ou de définitions, renvois faux, dates dépassées). Au total, 67 422 défauts de toutes natures : 26 186 prouvés dans Lean, 7 750 par scripts et notes officielles, 33 486 par lecture confirmée. 5 934 défauts sont apparus quand une loi postérieure a déplacé ou supprimé la disposition citée. Exemple : un antibiotique pour porcs avec deux délais avant abattage, 5 jours et 24 heures.",
         limites="Publication d'une entreprise qui vend des outils juridiques, sans relecture externe. La source dit elle-même qu'un contrôle mécanique n'est pas une preuve, qu'un motif détecté n'est pas forcément une erreur, et que l'amendement responsable n'est identifié avec certitude que pour environ une erreur sur cinq. Beaucoup de défauts sont des fautes de forme (renvois, numérotation) sans effet sur les obligations. Contrôle de l'observatoire : l'exemple 21 CFR 520.441(d)(4)(iii)(C) est exact dans l'édition 2025 du CFR (deux délais pour le produit n° 069254) ; en pratique, respecter le délai le plus long (5 jours) satisfait les deux phrases. Pas d'audit complet équivalent trouvé en France au 8/12/2026 ; le plus proche est Catala (Inria), langage qui formalise des parties du droit français et a révélé des écarts dans le logiciel des allocations familiales.",
         acteurs='', statut='acquis (texte intégral lu)',
         quanti=[dict(grandeur="Erreurs logiques confirmées par une seconde lecture dans le droit fédéral américain", valeur='2 365', unite='erreurs', territoire='États-Unis',
                      periode='2026-12-05', nature="affirmé par l'auteur (non relu par des pairs)",
                      passage='4,626 logic errors flagged in US federal law, 2,365 of which hold on a second reading against the official text'),
                 dict(grandeur="Sections du droit fédéral américain formalisées dans Lean", valeur='302 443', unite='sections', territoire='États-Unis',
                      periode='2026-12-05', nature="affirmé par l'auteur", passage='The model covers 302,443 sections and 2.6 million subdivisions.')],
         passages_conclusions=['Proved in Lean (26,186 faults)', 'With the mechanical checks, 7,750 faults.',
                               'Reading, confirmed by a second reading (33,486 faults)',
                               'has two waiting periods before slaughter, 5 days and 24 hours.',
                               'For about one in five we can name the exact amendment'],
         scenarios=[('SC-130', 'documente', "Des outils de vérification formelle, appuyés par l'IA, peuvent auditer un corpus juridique entier : une capacité nouvelle pour les États et les parlements, encore non relue de façon indépendante.")]),
    dict(cle='cfr', url=CFR, titre="21 CFR 520.441 Chlortetracycline powder (édition annuelle 2025 du Code of Federal Regulations)",
         auteurs='Food and Drug Administration', institutions='Government Publishing Office (govinfo)', date_publication='2025-04-01',
         type='texte réglementaire officiel', langue='anglais', perimetre_geographique='États-Unis',
         methodologie="Texte officiel lu par l'observatoire pour contrôler l'exemple cité par Lexifina.",
         conclusions="[fait] Au paragraphe (d)(4)(iii)(C), le produit n° 069254 figure dans deux phrases : « ne pas abattre dans les 5 jours » et « ne pas abattre dans les 24 heures » suivant le traitement.",
         limites="Édition annuelle 2025 ; l'édition courante (eCFR) n'a pas pu être lue depuis l'observatoire (accès bloqué aux robots). Incohérence de rédaction, sans risque sanitaire si le délai le plus long est appliqué.",
         acteurs='', statut='acquis (texte officiel lu)', quanti=[],
         passages_conclusions=['For Nos. 066104, 069043, 069254, and 076475: Do not slaughter animals for food within 5 days of treatment. For No. 069254: Do not slaughter animals for food within 24 hours of treatment.'],
         scenarios=[('SC-130', 'documente', "Exemple vérifié d'une contradiction réelle, mais bénigne, trouvée par l'audit automatique du droit.")]),
]


def texte(p):
    t = open(p, encoding='utf-8', errors='ignore').read().replace('\\/', '/')
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t.replace('’', "'").replace('“', '"').replace('”', '"'))


def lire(path):
    src = open(path, encoding='utf-8', newline='').read()
    return src, next(csv.reader(io.StringIO(src), delimiter=';')), list(csv.DictReader(io.StringIO(src), delimiter=';'))


def main():
    ap = argparse.ArgumentParser()
    for k in ('blog', 'cfr'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--debut', type=int, default=0, help='premier numéro DOC-VEI à utiliser (évite une collision avec une PR ouverte)')
    ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    EXP = racine + 'dist/exports-v13/'
    T = {t: lire(EXP + t + '.csv') for t in ('documents', 'donnees_quantitatives', 'documents_scenarios')}
    sc_ids = {s['id'] for s in json.load(open(racine + 'referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
    urls = {r['url'] for r in T['documents'][2]}
    n = max([int(r['document'].split('-')[-1]) for r in T['documents'][2]] + [a.debut - 1])
    ajout = {t: [] for t in T}; controle = []
    for d in DOCS:
        t = texte(getattr(a, d['cle']))
        for p in [q['passage'] for q in d['quanti']] + d.get('passages_conclusions', []):
            assert p in t, (d['cle'], p)
        controle.append({'url': d['url'], 'lue_le': DATE, 'sha256_texte_extrait': hashlib.sha256(t.encode('utf-8')).hexdigest(),
                         'passages_retrouves': [q['passage'] for q in d['quanti']] + d.get('passages_conclusions', [])})
        if d['url'] in urls:
            print('déjà présent :', d['url']); continue
        n += 1; did = 'DOC-VEI-%04d' % n
        for s, lien, ex in d['scenarios']:
            assert s in sc_ids, s
            ajout['documents_scenarios'].append(dict(document=did, scenario=s, lien=lien, explication=ex))
        for q in d['quanti']:
            ajout['donnees_quantitatives'].append(dict(document=did, territoire=q.get('territoire', 'États-Unis'), passage_verifie='oui',
                **{k: q[k] for k in ('grandeur', 'valeur', 'unite', 'periode', 'nature', 'passage')}))
        ajout['documents'].append(dict(document=did, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'], date_publication=d['date_publication'],
            url=d['url'], type=d['type'], langue=d['langue'], perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'],
            conclusions_principales=d['conclusions'], limites_methodologiques=d['limites'], acteurs_associes=d['acteurs'],
            scenarios_associes=' | '.join(sorted({s for s, _, _ in d['scenarios']})), statut_acces=d['statut'],
            date_derniere_verification=DATE, familles_de_veille=FAM))
    print(json.dumps({k: len(v) for k, v in ajout.items()}, ensure_ascii=False))
    if not a.ecrire or not ajout['documents']:
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t, rows in ajout.items():
        src, champs, anciens = T[t]
        tout = anciens + [{c: r.get(c, '') for c in champs} for r in rows]
        with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n'); w.writeheader(); w.writerows(tout)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    K = racine + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items():
        champs = T[t][1]
        k[t] = k.get(t, []) + [{c: r.get(c, '') for c in champs} for r in rows]
    if FAM not in k['meta']['familles']:
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet':
        "Audit du droit fédéral américain formalisé dans Lean par Lexifina (5/12/2026) : 2 365 erreurs logiques confirmées, 67 422 défauts au total ; exemple du 21 CFR 520.441 contrôlé dans le texte officiel ; publication d'entreprise non relue.",
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
