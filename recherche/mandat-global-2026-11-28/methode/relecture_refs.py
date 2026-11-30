# -*- coding: utf-8 -*-
"""Contrôle de présence des valeurs des références aux repères du registre, pour les événements du mandat global (demande le corpus)."""
import os, re, csv, json
def norm(s): return ' '.join(s.replace('\xa0', ' ').split())
def variantes(v):
    V = set()
    try: x = float(v)
    except Exception: return V
    for s in ({'%g' % x} | ({str(int(x))} if x == int(x) else set())):
        V |= {s, s.replace('.', ',')}
        if x == int(x) and abs(x) >= 1000:
            a = '{:,}'.format(int(x)); V |= {a.replace(',', ' '), a.replace(',', '.'), a}
    return V
SEC = ('ap_', 'bdt_', 'acteurspublics_', 'theregister_', 'v7_weka', 'cfdt_', 'sdtimes', 'boursorama', 'francenum', 'presse_', 'lemonde', 'lesechos', 'usinenouvelle', 'reuters', 'afp_', 'techcrunch', 'heise')
def typ(fi):
    b = os.path.basename(fi).lower()
    if not fi: return 'pièce absente du registre'
    if b.startswith(SEC): return 'source secondaire'
    if b.endswith(('.csv', '.xlsx', '.json')) or b.startswith(('eurostat_', 'urssaf_', 'insee_', 'epoch_')): return 'extrait (tableau de données)'
    return 'texte au corpus'
def construire(RAC, inv, ref, SRC):
    idx = {}
    for dp, _, fs in os.walk(RAC):
        if any(k in dp for k in ('consequences-2026', 'blocages-2026', 'final-2026', 'global-2026', 'scratchpad')): continue
        for f in fs:
            if f.endswith(('.txt', '.csv')): idx.setdefault(f, os.path.relpath(os.path.join(dp, f), RAC))
    E = ['evenement', 'reference', 'libelle', 'valeur_au_registre', 'unite', 'piece', 'type_de_piece', 'ligne', 'valeur_presente_pres_du_repere', 'statut']
    R = []; EV = ref['evenements']; cache = {}
    for e in inv:
        if e['audit_precedent']: continue
        x = EV[e['id']]; codes = [s.get('code') for s in (x.get('sources') or [])]
        for g in (x['ampleur_si_l_evenement_survient'] or {}).get('combien') or []: codes += re.findall(r"ref\('([^']+)'\)", g.get('formule', ''))
        for c in [c for c in dict.fromkeys(codes) if c]:
            r = SRC.get(c)
            if not r: R.append([e['id'], c, '', '', '', '', 'référence hors registre des sources', '', 'sans objet', 'non contrôlée']); continue
            fi = r.get('fichier', ''); rep = r.get('repere_dans_le_fichier', ''); val = r.get('valeur', ''); lab = (r.get('indicateur') or r.get('precedent') or r.get('evenement_exact') or '')[:160]
            cand = []
            m = re.match(r'(\S+\.(?:txt|csv)) ligne (\d+)', rep)
            if m: cand.append(m.group(1))
            if fi: cand += [os.path.basename(fi), os.path.splitext(os.path.basename(fi))[0] + '.txt']
            rel = next((idx[b] for b in cand if b in idx), None)
            if not rel: R.append([e['id'], c, lab, val, r.get('unite', ''), fi, typ(fi), '', 'sans objet', 'pièce texte introuvable au corpus' if fi else 'aucune pièce au registre']); continue
            if rel not in cache: cache[rel] = open(os.path.join(RAC, rel), encoding='utf-8', errors='replace').read().split('\n')
            L = cache[rel]; n = None; cit = r.get('citation_exacte', '')
            m2 = re.search(r'(?:ligne|l\.)\s*(\d+)', rep); q = re.search(r'«\s*(.+?)\s*»', rep); frag = norm(q.group(1)) if q else norm(cit.split('[...]')[0] if cit else rep)
            if m2 and 0 < int(m2.group(1)) <= len(L): n = int(m2.group(1))
            elif len(frag) > 8:
                f0 = re.sub(r'\s+', '', frag)[:30]
                n = next((k + 1 for k, l in enumerate(L) if f0 in re.sub(r'\s+', '', l.replace('\xa0', ' '))), None)
            V = variantes(val)
            if n:
                large = norm(' '.join(L[max(0, n - 4):n + 4])); ok = ('oui' if any(v in large for v in V) else 'non') if V else 'sans objet'
                st = 'repère retrouvé' + (' ; valeur présente' if ok == 'oui' else ' ; valeur non retrouvée près du repère' if ok == 'non' else '')
            else:
                ok = 'non' if V else 'sans objet'; st = 'repère non retrouvé par programme'
                if V:
                    k = next((k + 1 for k, l in enumerate(L) if any(v in norm(l) for v in V if len(v) >= 3)), None)
                    if k: n = k; ok = 'oui (hors repère)'; st = 'repère non retrouvé ; valeur présente ailleurs dans la pièce'
            R.append([e['id'], c, lab, val, r.get('unite', ''), rel, typ(fi), n or '', ok, st])
    return E, R
