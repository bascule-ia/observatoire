# -*- coding: utf-8 -*-
import os, sys, json, re, shutil, collections, hashlib, csv
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); import outils as o, chemins
B = '/home/user/bascule_paquet/'; E3 = B + 'etape3-2026-11-29/'; OUT = E3 + 'paquet'; LECT = 'Fable, lecture directe (29 novembre 2026, troisième session)'
shutil.rmtree(OUT, ignore_errors=True); shutil.copytree(B + 'cloture-2026-11-29/paquet', OUT)
for f in ('MANIFESTE-SHA256.txt', 'RESULTAT-DES-CONTROLES.txt', 'rejouer.py'): os.remove(os.path.join(OUT, f))
os.rename(os.path.join(OUT, 'SYNTHESE.md'), os.path.join(OUT, 'SYNTHESE-ETAPES-1-ET-2.md')); os.rename(os.path.join(OUT, 'PROPOSITIONS-DE-MISE-A-JOUR-DE-LA-MATRICE.csv'), os.path.join(OUT, 'consequences-157', 'PROPOSITIONS-MATRICE-ETAPE-2-remplacees.csv'))
for s in ('references-82', 'references-82/pieces', 'calculs'): os.makedirs(os.path.join(OUT, s))
W = lambda rel, ent, L: o.ecrire(os.path.join(OUT, rel), ent, L)
N = json.load(open(E3 + 'localisation.json', encoding='utf-8')); V1 = json.load(open(E3 + 'localisation_v1.json', encoding='utf-8')); D = json.load(open(E3 + 'refs82.json'))
for k in ('REF-PPO-CSF-AGE-PARC', 'REF-PL-LIVREURS-2024', 'REF-PSC-19'): N[k] = V1[k]
NV = {'REF-PL-ARPE-RH-CUM-2021-2025': 'ligne trouvée par programme ; le chiffre n’apparaissait pas dans l’extrait que j’ai lu', 'REF-PI-19': 'ligne trouvée par programme ; chiffre non lu dans l’extrait', 'REF-PL-BMO-MAGPREP-PQ-2026': 'ligne trouvée par programme ; libellé de la ligne non lu', 'REF-PJ-035': 'ligne trouvée par programme ; chiffre non lu dans l’extrait', 'REF-L14-03': 'valeur « 1 » : occurrence non identifiable par programme ; passage non relu', 'REF-PRR-039': 'décompte fait par programme sur un fichier d’accords ; non refait ici', 'REF-PRR-041': 'décompte fait par programme ; non refait ici', 'REF-PRR-040': 'décompte fait par programme ; non refait ici'}
NR = {'REF-PMC-035': 'le chiffre de 26 % n’est pas dans la pièce consultée', 'REF-PFC-31': 'le montant de 50 euros n’est pas à la ligne indiquée ni ailleurs dans la pièce', 'REF-PA-13': 'la valeur n’est pas dans la pièce indiquée ; elle figure dans une autre pièce du corpus', 'REF-V-ORG-DORA': 'aucune pièce : le registre renvoie à deux preuves du socle', 'REF-PFC-21': 'la pièce donne « 11 800 commissaires » et un chiffre coupé par un saut de ligne ; 11 850 non lu tel quel'}
LIM = {'REF-VAL-TSN-2024': 'source : exposé des motifs d’un amendement parlementaire, pas une donnée budgétaire', 'REF-VAL-ES-COUV-MOINS10-2024': 'porte sur l’épargne salariale, pas sur la prime de partage de la valeur', 'REF-PD-28': 'document syndical sur un accord de rupture conventionnelle collective ; le passage ne parle pas d’IA', 'REF-PD-24': 'déclaration de l’entreprise dans son prospectus', 'REF-PD-23': 'États-Unis ; annonces recensées par un cabinet', 'REF-PFC-30': 'enquête d’une plateforme privée agréée : source intéressée', 'REF-PRR-027': 'site commercial de formation : source secondaire', 'REF-PRR-028': 'site commercial de formation', 'REF-PRR-029': 'site commercial de formation', 'REF-PI-47': 'date de début 2023', 'REF-PSC-29': 'loi espagnole', 'REF-PFC-27': 'simulation : « auraient disposé »', 'REF-ORG-CLOUD-PDM-UE-TOP3-2024': 'phrase relue : « now account for 70% of the regional market » ; cabinet d’études', 'REF-PD-10': 'relu à la ligne 874 : « seules 2 % (en solde net) »', 'REF-PD-11': 'relu à la ligne 879 : hausse des investissements liés à l’IA', 'REF-L14-02': 'relu à la ligne 3798 : 7 sociétés sur 34', 'REF-PJ-038': 'note de lecture relue', 'REF-PMC-014': 'ligne de l’activité 7430Z, dernière colonne', 'REF-VAL-PREST-RSA-DEP-2023': 'la même ligne publie un montant moyen de 549 euros, que le calcul de Bascule (553) ne reprend pas', 'REF-PMC-033': 'presse professionnelle', 'REF-PSC-19': 'presse spécialisée : « jusqu’à 50 % »'}
sys.path.insert(0, E3); import localiser as lo
def cit(r):
    t = re.sub(r'\s+', ' ', r['texte']).strip()
    if len(t) <= 600: return t
    for v in lo.variantes(r['valeur']):
        i = t.find(v)
        if i >= 0: return t[max(0, i - 300):i + 300].strip()
    return t[:600].strip()
PIE = {}
def copie(ch):
    if ch and ch not in PIE:
        nom = ch.replace('/sources/', '__').replace('/', '__'); PIE[ch] = 'references-82/pieces/' + nom; shutil.copy(B + ch, os.path.join(OUT, PIE[ch]))
    return PIE.get(ch, '')
usage = collections.defaultdict(list)
for e in D['S']:
    for c in D['per'][e]: usage[c].append(e)
RR = []; ETAT = {}
for c, r in N.items():
    if c in NR: pas, sens = 'non', 'non : ' + NR[c]
    elif 'non' in r['etat'] or 'absente' in r['etat']: pas, sens = 'non', 'non'
    elif c in NV: pas, sens = 'oui', 'non : ' + NV[c]
    else: pas, sens = 'oui', 'oui : valeur lue dans sa ligne, libellé, période et champ concordants'
    ETAT[c] = (pas, sens.split(' :')[0])
    RR.append([c, ' ; '.join(usage[c]), r['indicateur'], r['valeur'], r['unite'], r['periode'], r['champ'], r['nature'], copie(r.get('chemin', '')), r.get('sha', ''), r['repere_registre'], r['ligne'] if pas == 'oui' else '', cit(r) if pas == 'oui' else '', re.sub(r'\s+', ' ', r.get('contexte', ''))[:1200] if pas == 'oui' else '', pas, sens, (LIM.get(c, '') + (' ; ' if LIM.get(c) and r.get('limite') else '') + (r.get('limite') or ''))[:500], LECT])
W('references-82/REFERENCES-RELUES.csv', ['référence', 'événements', 'indicateur', 'valeur', 'unité', 'période', 'champ', 'nature au registre', 'pièce jointe', 'empreinte SHA-256 de la pièce', 'repère au registre', 'ligne retrouvée', 'citation exacte (ligne)', 'paragraphe utile (lignes voisines)', 'passage retrouvé', 'sens vérifié dans la source', 'limite', 'lecteur'], RR)
PE = []
for e in D['S']:
    cs = D['per'][e]; p = sum(ETAT[c][0] == 'oui' for c in cs); s = sum(ETAT[c][1] == 'oui' for c in cs); t = lambda n: 'oui' if n == len(cs) else ('non' if n == 0 else 'partiel')
    PE.append([e, len(cs), p, s, 'oui', t(p), t(s), ' ; '.join(c for c in cs if ETAT[c][1] != 'oui')])
W('references-82/PAR-EVENEMENT.csv', ['événement', 'références', 'dont passage retrouvé', 'dont sens vérifié', 'dossier lu', 'passage retrouvé', 'sens vérifié dans la source', 'références restant à vérifier'], PE)
pe = {x[0]: x for x in PE}
I157 = o.lire(os.path.join(OUT, 'consequences-157', 'INSTRUCTION-157.csv'))[1]; CA = o.lire(os.path.join(OUT, 'consequences-157', 'CALCULS-REFAITS.csv'))[1]
PM = []
for i in I157:
    e = i[0]
    if e in pe: pr, sv, pv = pe[e][5], pe[e][6], 'references-82/PAR-EVENEMENT.csv'
    else: pr, sv, pv = 'partiel', 'partiel : ligne citée relue quand le repère le permettait, sans relevé référence par référence', 'consequences-157/INSTRUCTION-157.csv'
    PM.append([e, 'consequence', 'oui', pr, sv, 'oui' if any(c[0] == e for c in CA) else 'sans_objet', 'non_evalue', pv, LECT, 'proposition : la matrice du dépôt reste seule source d’état ; « dossier lu » ne vaut pas « sens vérifié »'])
W('PROPOSITIONS-DE-MISE-A-JOUR-DE-LA-MATRICE.csv', ['objet', 'dimension', 'dossier_lu', 'passage_retrouve', 'sens_de_la_source_verifie', 'calcul_refait', 'rendu_controle', 'preuve', 'vérificateur', 'nature'], PM)
C = json.load(open(E3 + 'recu/CONTROLE-CALCULS-FABLE-ETAPE2.json', encoding='utf-8'))['resultats']; RC = []
for r in C:
    ex, af = r['recalcule'], r['affiche']; d2 = abs(round(ex, 2) - af) < 1e-9; d1 = abs(round(ex, 1) - af) < 1e-9; d0 = abs(round(ex) - af) < 1e-9
    cl = 'identique' if abs(ex - af) < 1e-9 else ('arrondi cohérent à deux décimales' if d2 else ('arrondi cohérent à une décimale' if d1 else ('arrondi cohérent à l’unité' if d0 else ('arrondi à la dizaine ou plus' if r['ecart_relatif'] <= 0.006 else 'à examiner'))))
    RC.append([r['evenement'], r['formule'], ex, af, round(r['ecart_relatif'], 6), r['statut'], cl, 'grandeur historique déjà masquée : ne pas réintroduire' if r['evenement'] == 'EVT-EMP-B3' and af == 0 else ''])
W('calculs/RECONCILIATION-ARITHMETIQUE.csv', ['événement', 'formule', 'résultat exact (contrôle du dépôt)', 'valeur affichée', 'écart relatif', 'statut au contrôle du dépôt', 'lecture de l’écart', 'remarque'], RC)
for m in ('outils.py', 'chemins.py', 'localiser.py', 'voir4.py', 'construire3.py'): shutil.copy(os.path.join(ICI, m), os.path.join(OUT, 'methode', m))
shutil.copy(os.path.join(ICI, 'rejouer3.py'), os.path.join(OUT, 'rejouer.py'))
for m in os.listdir(E3 + 'documents'): shutil.copy(E3 + 'documents/' + m, os.path.join(OUT, m))
dec = dict(refs=len(RR), pieces=len(PIE), taille=sum(os.path.getsize(os.path.join(OUT, p)) for p in PIE.values()), passage=dict(collections.Counter(x[14] for x in RR)), sens=dict(collections.Counter(x[15].split(' :')[0] for x in RR)), ev=dict(collections.Counter((x[5], x[6]) .__str__() for x in PE)), calc=dict(collections.Counter(x[6] for x in RC)), exam=[x[0] for x in RC if x[6] == 'à examiner'])
json.dump(dec, open(E3 + 'decompte3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(dec, ensure_ascii=False, indent=1))
