import re,csv,hashlib,glob,collections
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'
def L(p,a,b=None):
    T=open(p,encoding='utf-8',errors='replace').read().split('\n'); return re.sub(r'\s+',' ',' '.join(T[a-1:(b or a)])).strip()
def cut(s,frag,w=260):
    k=s.find(frag); return s if len(s)<2*w+len(frag) else ('…' if k>w else '')+s[max(0,k-w):k+len(frag)+w]
P=B+'preuves-v12/'
X=[
('REF-V-ORG-DORA','0 désignation','résolue dans la preuve du socle, complétée en ligne',B+'preuves-v8/lot9-effleurees-socle/sources/esas_list_ctpp_2025-11.txt','26 lignes, liste entière',L(B+'preuves-v8/lot9-effleurees-socle/sources/esas_list_ctpp_2025-11.txt',1,26)[:1200],
 'J’ai lu la liste entière : 19 prestataires, dont trois hébergeurs en nuage ; aucun éditeur de modèles d’IA en tant que tel. La valeur 0 est un constat par absence, à la date de la liste (18 novembre 2025). Le communiqué des autorités a été relu en ligne le 29 novembre 2026 ; une recherche n’a trouvé aucune liste révisée en 2026, ce qui ne prouve pas qu’il n’y en a pas : la révision est annoncée comme annuelle.'),
('REF-L14-03','1 société','résolue : passage relu',P+'lot14-recherches-a-reprendre/sources/amf_rapport_2026_raw.txt','lignes 4332 à 4340',L(P+'lot14-recherches-a-reprendre/sources/amf_rapport_2026_raw.txt',4332,4340),
 'La phrase est coupée par des sauts de ligne, d’où l’échec du programme. Elle dit bien qu’une société cite « IT, IA et cybersécurité » ; la compétence citée n’est donc pas l’IA seule.'),
('REF-PFC-31','50 euros par facture','résolue : la valeur est à la ligne indiquée',P+'lot13-finance-et-comptabilite/sources/legifiscal_moratoire_pme.txt','ligne 286',cut(L(P+'lot13-finance-et-comptabilite/sources/legifiscal_moratoire_pme.txt',286),'50 €'),
 'La pièce écrit « 50 € » avec le symbole ; le contrôle de l’étape 3 cherchait « 50 euros ». Mon constat d’alors (« le montant n’est pas dans la pièce ») était faux. Source de seconde main sur un article du code des impôts, non relu.'),
('REF-PFC-21','11 850 personnes','résolue : passage relu',P+'lot13-finance-et-comptabilite/sources/echodumardi_audit_legal.txt','lignes 77-78',L(P+'lot13-finance-et-comptabilite/sources/echodumardi_audit_legal.txt',76,79),
 'Le nombre est coupé par un saut de ligne (« 11 » puis « 850 professionnels »). Le « 11 800 » de la ligne 88 est un arrondi dans une citation. Article de presse reprenant le baromètre de la profession.'),
('REF-PRR-039','12 accords sur 1 025','résolue : décompte refait',P+'lot13-rh-et-recrutement/sources/acco_scan_20261123.csv','fichier entier','1 025 lignes ; 12 avec au moins une mention de l’IA',
 'Décompte refait par moi sur le fichier de dépouillement. Ce fichier est lui-même le produit d’un programme du lot ; je n’ai pas rouvert l’archive des accords. Une mention ne fait pas un accord sur l’IA : les trois premiers extraits lus sont des procès-verbaux de négociation annuelle et un accord sur les parcours.'),
('REF-PRR-041','14 accords sur 903','résolue : décompte refait',P+'lot13-rh-et-recrutement/sources/acco_scan_20261116.csv','fichier entier','903 lignes ; 14 avec au moins une mention de l’IA','Même méthode et même réserve.'),
('REF-PRR-040','6 accords sur 23','résolue : décompte refait',P+'lot13-rh-et-recrutement/sources/acco_scan_20261123.csv','fichier entier, règle du programme du lot','23 accords dont le thème ou le titre relève de la gestion des emplois et des parcours ; 6 avec une mention de l’IA',
 'Résultat retrouvé en appliquant l’expression du programme du lot (« GPEC », « GEPP », « gestion prévisionnelle », « parcours professionnels »). Une autre règle de repérage en donne 21 : le dénominateur dépend de la règle.'),
('REF-PMC-035','26 % des traducteurs','résolue en ligne, dans une autre source que la pièce citée',H+'paquet8/sources/sgdl_discours_prix_traduction_2024.txt','lignes 61 à 64',L(H+'paquet8/sources/sgdl_discours_prix_traduction_2024.txt',58,66),
 'Le chiffre n’est pas dans l’article cité au registre. Il est dans un discours du président de l’une des deux organisations qui ont mené l’enquête, lu en ligne le 29 novembre 2026. Le rapport d’enquête lui-même n’a pas été obtenu (adresse introuvable). Formulation du discours : « ont déjà constaté l’impact […] sur leurs activités et leur rémunération », plus large que « réduction d’activité ».'),
('REF-PA-13','28,53 %','résolue : la valeur est dans une autre pièce du corpus',P+'lot13-achats/sources/eurostat_isoc_eb_ai_FR.txt','ligne 170',cut(L(P+'lot13-achats/sources/eurostat_isoc_eb_ai_FR.txt',170),'28.53',330),
 'La ligne 170 est la bonne, mais dans la copie du lot « achats », non dans celle du lot « service client » que le registre désigne : même nom de fichier, contenu différent. La pièce citée est à corriger au registre.'),
('REF-PL-BMO-MAGPREP-PQ-2026','28 555 projets','résolue : libellé de la ligne lu',P+'lot13-service-client/sources/francetravail_bmo2026_rapport_national.txt','lignes 428 et 692',cut(L(P+'lot13-service-client/sources/francetravail_bmo2026_rapport_national.txt',692),'28 555'),
 'Le libellé « Magasiniers et préparateurs de commandes peu qualifiés » précède bien la valeur, aux deux endroits.'),
('REF-PL-ARPE-RH-CUM-2021-2025','−22,4 %','résolue : passage relu',P+'lot13-logistique/sources/arpe_indic_livraison_2026.txt','lignes 16 à 21',cut(L(P+'lot13-logistique/sources/arpe_indic_livraison_2026.txt',16,21),'22,4',330),
 'La pièce donne une fourchette « entre −15,0 % et −22,4 % » selon les plateformes : le registre retient la borne la plus défavorable, ce que son intitulé dit.'),
('REF-PI-19','42 % de baisse','résolue : passage relu',P+'lot13-informatique/sources/hec_embauche_jeunes_metiers_exposes_IA.txt','ligne 32',cut(L(P+'lot13-informatique/sources/hec_embauche_jeunes_metiers_exposes_IA.txt',32),'42 %'),
 '« environ 42 % », contre 11 % dans les autres groupes : c’est une comparaison, et la pièce est un article de l’école sur une étude de ses chercheurs, non l’étude.'),
('REF-PJ-035','40 millions d’euros','résolue : passage relu',P+'lot13-juridique/sources/mj_cp_choc_numerique_2026-09-10.txt','ligne 80',cut(L(P+'lot13-juridique/sources/mj_cp_choc_numerique_2026-09-10.txt',80),'40 millions'),
 'Communiqué du ministère : une annonce, ni crédit voté ni dépense.'),
]
rows=[]
for c,v,res,p,rep,cit,rem in X:
    rows.append({'référence':c,'valeur au registre':v,'résultat':res,'pièce':p[len(B):],'empreinte SHA-256 de la pièce':hashlib.sha256(open(p,'rb').read()).hexdigest(),'repère retenu':rep,'citation ou calcul':cit,'chiffre fidèle à la source':'oui','remarque':rem,
      'pertinence pour l’événement':'non examinée','attribution à l’IA':'non examinée','lecteur':'Fable, 29 novembre 2026 ; non indépendante'})
with open(H+'paquet8/B-relecture/REFERENCES-OUVERTES-RESOLUES-13.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
print(len(rows)); [print(r['référence'][4:30],'|',r['citation ou calcul'][:130]) for r in rows]
