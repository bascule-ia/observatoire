# -*- coding: utf-8 -*-
"""Dépouille les sorties de lire_archive.py : couverture, périmètres, drapeaux de contenu, extraits à lire.
Usage : python3 depouiller.py DOSSIER_SORTIE DOSSIER_LU [DOSSIER_LU…]   (le dernier dossier l'emporte en cas de doublon)"""
import sys, os, re, json, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import regles
OUT = sys.argv[1]; SRC = sys.argv[2:]; os.makedirs(os.path.join(OUT, 'a_lire'), exist_ok=True)
M = {}; ordre = collections.Counter()
for d in SRC:
    for l in open(os.path.join(d, 'meta.jsonl'), encoding='utf-8'):
        m = json.loads(l)
        if 'ID' not in m: continue
        ordre[m['ID']] += 1; m['_dossier'] = d; M[m['ID']] = m
DOC = {}
for d in SRC:
    for r in csv.reader(open(os.path.join(d, 'docs.csv'), encoding='utf-8'), delimiter=';'):
        if len(r) < 7: continue
        DOC[os.path.basename(r[1])] = dict(dossier=d, ext=r[2], taille=int(r[3]), etat=r[4], car=int(r[5] or 0), comptes=json.loads(r[6]) if r[6] else {})
an = lambda m: (m.get('DATE_TEXTE') or '')[:4]
cle = lambda m: os.path.basename(m.get('DOCUMENT_BUREAUTIQUE') or '')
COUV = collections.defaultdict(collections.Counter); R = []; TIT = []
for i, m in M.items():
    a = an(m); c = COUV[a]; c['notices'] += 1; c['avenants'] += m.get('NATURE') == 'AVENANT'; c['publication_partielle'] += m.get('CONFORME_VERSION_INTEGRALE') == 'false'
    d = DOC.get(cle(m)); t = m.get('TITRE_TXT') or ''
    if regles.FIX.search(t) or regles.SIGLE.search(t): TIT.append(m)
    if not d: c['document_absent'] += 1; continue
    c['document_present'] += 1; c['texte_lu'] += d['etat'].startswith('lu'); c['texte_non_lu'] += not d['etat'].startswith('lu')
    f = os.path.join(d['dossier'], 'textes', re.sub(r'[^A-Za-z0-9_.-]', '_', cle(m)) + '.txt')
    if not os.path.exists(f): continue
    txt = open(f, encoding='utf-8').read(); r = regles.analyser(txt, t)
    if r['emplacement'] in ('aucun',) and not (regles.FIX.search(t)): c['artefact_seul'] += 1; continue
    r.update(id=i, numero=m.get('NUMERO'), titre=t, raison_sociale=m.get('RAISON_SOCIALE'), siret=m.get('SIRET'), nature=m.get('NATURE'), unite=m.get('CODE_UNITE_SIGNATAIRE'), date_signature=m.get('DATE_TEXTE'), date_depot=m.get('DATE_DEPOT'), date_diffusion=m.get('DATE_DIFFUSION'), date_maj=m.get('DATE_MAJ'), date_effet=m.get('DATE_EFFET'),
             version_integrale=m.get('CONFORME_VERSION_INTEGRALE'), secteur=m.get('SECTEUR'), ape=m.get('CODE_APE'), idcc=m.get('CODE_IDCC'), libelles=m.get('LIBELLE'), fichier_texte=f, format=d['ext'], etat_lecture=d['etat'], archive=m.get('_archive'))
    c['ia_' + r['emplacement']] += 1; R.append(r)
json.dump(R, open(os.path.join(OUT, 'accords_ia.json'), 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(dict(doublons_de_notices=sum(v > 1 for v in ordre.values()), notices=len(M), documents=len(DOC), couverture={k: dict(v) for k, v in sorted(COUV.items())}, formats=collections.Counter((d['ext'], d['etat']) for d in DOC.values()).most_common()), open(os.path.join(OUT, 'couverture.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
with open(os.path.join(OUT, 'titres_notices.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['id', 'numero', 'nature', 'date_signature', 'date_depot', 'date_diffusion', 'raison_sociale', 'titre', 'motif_fixe', 'sigle_seul'])
    for m in sorted(TIT, key=lambda m: m.get('DATE_TEXTE') or ''): w.writerow([m['ID'], m.get('NUMERO'), m.get('NATURE'), m.get('DATE_TEXTE'), m.get('DATE_DEPOT'), m.get('DATE_DIFFUSION'), m.get('RAISON_SOCIALE'), m.get('TITRE_TXT'), bool(regles.FIX.search(m.get('TITRE_TXT') or '')), not regles.FIX.search(m.get('TITRE_TXT') or '')])
tot = collections.Counter()
for c in COUV.values(): tot.update(c)
print(dict(tot)); print('titres notices :', sum(1 for m in TIT if regles.FIX.search(m.get('TITRE_TXT') or '')), 'motif fixé ;', sum(1 for m in TIT if not regles.FIX.search(m.get('TITRE_TXT') or '')), 'sigle seul')
E = collections.Counter()
for r in R:
    e = r['emplacement']; E[e] += 1
    for k in ('emploi', 'temps', 'gains'): E[(e, k + ' proche')] += bool(r[k + '_proche']); E[(e, k + ' portée')] += bool(r[k])
    E[(e, 'formation')] += bool(r['formation']); E[(e, 'gouvernance')] += bool(r['gouvernance']); E[(e, 'usage')] += bool(r['usage']); E[(e, 'départs')] += r['departs']
for k, v in sorted(E.items(), key=str): print(k, v)
