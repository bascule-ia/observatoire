#!/usr/bin/env python3
"""Corrections de fiches relues à la source le 2/01/2027 ; anciennes valeurs journalisées."""
import csv, io, json, os, re
csv.field_size_limit(10**9)
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(ICI, '..', '..', '..')
C = {
 'DOC-VEI-2857': {'date_publication': '2026-11-30', 'institutions': 'Recovery Research Institute, Massachusetts General Hospital, Harvard Medical School ; Rutgers (Institute for Nicotine and Tobacco Studies, Robert Wood Johnson Medical School, School of Public Health)'},
 'DOC-VEI-0659': {'conclusions_principales': ('[projection] Le plus grand projet suivi atteindrait environ 2 347 MW au premier trimestre 2030.', '[projection] Le plus grand projet suivi (PORTS-Pike Technology Campus) atteindrait environ 8 024 MW au quatrième trimestre 2032 (page mise à jour le 1er janvier 2027 ; elle donnait 2 347 MW au premier trimestre 2030 à la lecture précédente).')},
 'DOC-VEI-0105': {'conclusions_principales': ("[résultat d'expérimentation] La part des emplois", '[estimation] La part des emplois')},
 'DOC-VEI-0998': {'auteurs': 'Taekmin Kenneth Kang | Yihang Sun | Sara E. Landers | Ashley Toby | Amelia Wieland | Yujia Gao | Aditi Akolkar | Desmond C. Ong | Lori Uscher-Pines | Shufang Sun'},
 'DOC-VEI-1840': {'date_publication': '2026-09-26', 'institutions': 'Fudan University Shanghai Cancer Center ; Shanghai Medical College, Fudan University ; Shanghai Genitourinary Cancer Institute (article sous presse, npj Digital Medicine)'},
}
journal = []
def valeur(ancien, regle):
    if isinstance(regle, tuple):
        return ancien.replace(*regle) if regle[0] in ancien else ancien
    return regle
# CSV : ne réécrire que les lignes concernées
p = os.path.join(R, 'dist/exports-v13/documents.csv')
brut = open(p, 'rb').read(); bom = brut.startswith(b'\xef\xbb\xbf')
t = brut.decode('utf-8-sig')
fin = '\r\n' if '\r\n' in t else '\n'
lignes = t.split(fin); tete = next(csv.reader([lignes[0]], delimiter=';'))
for i, l in enumerate(lignes):
    d = l.split(';', 1)[0]
    if d not in C: continue
    f = next(csv.reader([l], delimiter=';'))
    assert len(f) == len(tete), d
    for k, regle in C[d].items():
        j = tete.index(k); n = valeur(f[j], regle)
        if n != f[j]: journal.append({'document': d, 'champ': k, 'ancien': f[j], 'nouveau': n}); f[j] = n
    s = io.StringIO(); csv.writer(s, delimiter=';', lineterminator='').writerow(f); lignes[i] = s.getvalue()
open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + fin.join(lignes).encode())
# JSON : remplacement dans le bloc de chaque document
p = os.path.join(R, 'dist/data/connaissances.json'); s = open(p, encoding='utf-8').read()
for d, ch in C.items():
    m = re.search(r'"document":\s*"%s",\s*"titre"' % d, s); assert m, d
    deb = m.start(); f = s.find('"sha256_piece"', deb); bloc = s[deb:f]
    for k, regle in ch.items():
        mm = re.search(r'("%s":\s*)("(?:[^"\\]|\\.)*")' % k, bloc); assert mm, (d, k)
        anc = json.loads(mm.group(2)); n = valeur(anc, regle)
        bloc = bloc[:mm.start(2)] + json.dumps(n, ensure_ascii=False) + bloc[mm.end(2):]
    s = s[:deb] + bloc + s[f:]
json.loads(s); open(p, 'w', encoding='utf-8').write(s)
if journal: json.dump(journal, open(os.path.join(ICI, 'anciennes-valeurs.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(journal), 'champs corrigés')

# Pages de scénarios : date et auteurs affichés dans le lien de la fiche
P = {'2857': (['sc-075','sc-076'], [(' · 2026-11-02</a>', ' · 2026-11-30</a>')]),
     '1840': (['sc-035'], [(' · 2026-12-30</a>', ' · 2026-09-26</a>')]),
     '0998': (['sc-076'], [('>medRxiv (prépublication) · ', '>Taekmin Kenneth Kang et coll. (prépublication medRxiv) · '), ('>medRxiv (preprint) · ', '>Taekmin Kenneth Kang et al. (medRxiv preprint) · ')])}
for d, (pages, rempl) in P.items():
    for sc in pages:
        for ch in ('dist/scenarios/%s.html' % sc, 'dist/en/scenarios/%s.html' % sc):
            q = os.path.join(R, ch); h = open(q, encoding='utf-8', newline='').read()
            i = h.find('DOC-VEI-%s)' % d)
            if i < 0: print('absent', d, ch); continue
            deb = h.rfind('<div class="tracking">', 0, i); bloc = h[deb:i]
            n = bloc
            for a, b in rempl: n = n.replace(a, b)
            if n != bloc: open(q, 'w', encoding='utf-8', newline='').write(h[:deb] + n + h[i:]); print('page', d, ch)
