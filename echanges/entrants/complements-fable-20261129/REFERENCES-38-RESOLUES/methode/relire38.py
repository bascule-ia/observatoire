import json,re,glob,csv,os,hashlib,collections,html
csv.field_size_limit(10**9)
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'
D=json.load(open(H+'localisationB.json',encoding='utf-8'));L=D['loc']; c38=json.load(open(H+'c38.json'))
def piece(n):
    c=sorted(glob.glob(B+'preuves-v*/*/sources/'+n)); return c[-1] if c else None
def lig(p,n): return re.sub(r'\s{2,}',' ',open(p,encoding='utf-8',errors='replace').read().split('\n')[n-1].strip())
def cell(p,ln,c):
    l=open(p,encoding='utf-8',errors='replace').read().split('\n')[ln-1]; m=re.search(r'(?<![A-Z])'+c+r'=([^|]*)',l); a=re.search(r'A\d+=([^|]*)',l)
    return '%s=%s ; première cellule de la ligne : %s'%(c,m.group(1).strip(),a.group(1).strip()[:60] if a else '')
X={}  # i -> (mode, pièce, repère, citation, réserve)
T='lu dans la transcription locale du classeur ; le classeur lui-même n’est pas lisible en texte'
for i,(f,ln,c,res) in {0:('insee_IP2120_IA_entreprises_2025.txt',35,'D20',''),1:('insee_ECRT2026_F8.txt',13,'B13',''),2:('insee_ECRT2026_F8.txt',13,'F13',''),3:('insee_ECRT2026_F8.txt',13,'G13',''),4:('insee_ECRT2026_F8.txt',13,'H13',''),5:('insee_ECRT2026_F8.txt',13,'I13',''),
  9:('insee_IR214_emploi_T2_2026.txt',90,'GY74','intitulé et trimestre contrôlés dans le classeur lui-même : D74 = « Emploi total (salarié et non salarié) », en-tête de colonne T2 2021'),10:('insee_IR214_emploi_T2_2026.txt',90,'HO74','contrôlé dans le classeur : D74 = « Emploi total (salarié et non salarié) », colonne T2 2025'),11:('insee_IR214_emploi_T2_2026.txt',90,'HS74','contrôlé dans le classeur : D74 = « Emploi total (salarié et non salarié) », colonne T2 2026'),31:('insee_IR214_emploi_T2_2026.txt',88,'HS71','contrôlé dans le classeur : D71 = « Dont public », colonne T2 2026'),
  12:('insee_ECRT2026_F17.txt',28,'C27',''),13:('insee_ECRT2026_F17.txt',28,'B27',''),18:('insee_ECRT2026_F17.txt',27,'C26',''),14:('insee_ECRT2026_F23.txt',32,'D9',''),16:('insee_ECRT2026_F23.txt',37,'E14',''),20:('insee_EEC_CSS01.txt',101,'B20',''),
  27:('insee_ECRT2026_F6.txt',34,'G14',''),28:('insee_ECRT2026_F6.txt',15,'E14',''),29:('insee_ECRT2026_F6.txt',34,'B14','')}.items():
    p=piece(f); X[i]=('retrouvée dans la transcription du classeur',p,'ligne %d, cellule %s'%(ln,c),cell(p,ln,c),(T+(' ; '+res if res else '')))
p=piece('urssaf_etab_effectifs_ape_france.csv'); R=list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
for i,y in ((6,2019),(7,2023),(8,2025)):
    rows=[r for r in R if r['code_ape'].startswith('62')]; s=sum(float(r['effectifs_salaries_%d'%y] or 0) for r in rows)
    X[i]=('somme refaite',p,'5 lignes dont le code commence par 62, colonne effectifs_salaries_%d'%y,' + '.join('%s : %s'%(r['code_ape'],r['effectifs_salaries_%d'%y]) for r in rows)+' = %.1f'%s,'valeur calculée, absente telle quelle de la pièce'+(' ; arrondie à l’unité' if y==2023 else ''))
p=piece('mene_assistant_ia_dinum_academies.csv'); R=list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
X[23]=('somme refaite',p,'colonne total, 32 lignes','somme de la colonne « total » = %d ; enseignants = %d'%(sum(float(r['total']) for r in R),sum(float(r['enseignants']) for r in R)),'valeur calculée')
p=piece('dgesco_observatoire_ia_actions.csv'); X[36]=('décompte refait',p,'nombre de lignes','%d lignes de données'%len(list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))),'valeur calculée')
p=piece('aws_post_event_summary_2025-10.txt'); X[33]=('durée recalculée',p,'ligne 155','the event started at 11:48 PM PDT on October 19 and ended at 2:20 PM PDT on October 20','14 h 32 min, soit 14,53 heures : le registre arrondit à 14,5')
p=piece('cloudflare_outage_2025-11-18.txt'); X[34]=('durée recalculée',p,'lignes 847 et 850','On 18 November 2025 at 11:20 UTC […] As of 17:06 all systems at Cloudflare were functioning as normal','5 h 46 min, soit 5,77 heures : le registre arrondit à 5,8')
p=piece('openai_incident_2024-12-11.txt'); X[35]=('durée recalculée',p,'ligne 12','Between 3:16 PM PST and 7:38 PM PST on December 11, 2024, all OpenAI services experienced significant degradation or complete unavailability','4 h 22 min, soit 4,37 heures : le registre arrondit à 4,4')
p=piece('insee_ndc_mars2026_eclairage_IA_emploi.txt'); X[26]=('retrouvée par recherche dans la pièce',p,'ligne 686 (le repère disait 694)',lig(p,686)[:400],'texte sur deux colonnes entremêlées ; confirmé par la note de lecture de la ligne 780')
p=piece('igas_igf_indemnite_rupture_2026.txt'); X[30]=('retrouvée par recherche dans la pièce',p,'ligne 2929 (le repère disait 2985)',lig(p,2929),'dernière colonne = 2024 selon l’en-tête du tableau 3')
p=piece('epoch_bench_rli_external.csv'); X[21]=('retrouvée par recherche dans la pièce',p,'ligne 2',lig(p,2),'la pièce porte 0.41250000000000003')
p=piece('ec_gpai_signataires.txt'); X[22]=('décompte refait',p,'lignes 71 à 93','22 noms entre « AI Studio Delta » et « WRITER » ; xAI est cité à part pour un seul chapitre','valeur comptée par moi ; liste à la date de la copie')
p=B+'preuves-v11/lot12-finance-acteurs/sources/ecb_fsr_202611.txt'; X[25]=('retrouvée par recherche dans la pièce',p,'lignes 4767-4768',lig(p,4767)+' '+lig(p,4768),'le programme ne reconnaissait pas « 86% » collé')
p=B+'preuves-v3/sources/fr-accords/cherche_acco_sortie.txt'; X[17]=('retrouvée dans la preuve du socle',p,'ligne 19',lig(p,19),'comptage de Bascule sur la base publique, non une statistique officielle ; 14 titres sur 406 943 accords')
p=B+'preuves-v10/lot11-emploi-probabilites-publiees/sources/aghion_ai_labor_france_2025.txt'; X[19]=('retrouvée dans la preuve du socle',p,'ligne 32',lig(p,31)+' '+lig(p,32),'référence qualitative (valeur 0 au registre) ; association statistique, non effet causal')
p=B+'preuves-v5/lot4-industrie-sciences/eu_biotech_act_proposal_2025.txt'; X[24]=('retrouvée dans la preuve du socle',p,'lignes 2822-2824',lig(p,2822)+' '+lig(p,2823)+' '+lig(p,2824),'valeur conventionnelle « 1 proposition » ; état de la procédure en novembre 2026 non vérifié')
p=B+'preuves-v11/lot12-liens-donnees/sources/credoc_CMV359.txt'; X[37]=('retrouvée dans la preuve du socle',p,'ligne 39',lig(p,39),'déclaratif ; définition large')
p=B+'preuves-v12/lot13-administration-et-secretariat/sources/bdt_ccomptes_ft.txt'; X[32]=('retrouvée dans une source de seconde main',p,'ligne 251',lig(p,251),'article rapportant le rapport de la Cour des comptes du 8 janvier 2026 ; le rapport lui-même n’a pas été lu (page non obtenue le 29 novembre 2026) ; une recherche en ligne concorde sur 93 millions d’euros pour 2017-2024')
p=H+'paquet5/sources/cfdt_4jours.html'; t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',open(p,encoding='utf-8',errors='replace').read(),flags=re.S))); t=re.sub(r'\s+',' ',t); k=t.find('3,4 %')
X[15]=('lue en ligne le 29 novembre 2026',p,'page de la confédération syndicale',t[max(0,k-190):k+150],'la pièce citée au registre (rapport parlementaire) ne contient pas ce chiffre ; il vient d’un entretien publié par un syndicat, qui l’attribue au ministère du Travail sans date')
rows=[]
for i,c in enumerate(c38):
    x=L[c]; m,p,rep,cit,res=X[i]; raw=open(p,'rb').read()
    rows.append({'référence':c,'événements':' ; '.join(e for e in D['e75']+D['e59'] if c in D['per'][e]),'indicateur':x['indicateur'],'valeur au registre':x['valeur'],'unité':x['unite'],'période':x['periode'],'état au lot précédent':x['etat'],
      'résultat':m,'pièce':p[len(B):],'empreinte SHA-256 de la pièce':hashlib.sha256(raw).hexdigest(),'repère retenu':rep,'citation ou calcul':cit,'chiffre fidèle à la source':'oui','réserve':res,
      'pertinence pour l’événement':'non examinée','attribution à l’IA':'non examinée','lecteur':'Fable, 29 novembre 2026 ; non indépendante'})
with open(H+'paquet5/B-relecture/REFERENCES-NON-LOCALISEES-RESOLUES-38.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
print(len(rows),collections.Counter(r['résultat'] for r in rows))
for r in rows: print(r['référence'][4:34],'|',r['valeur au registre'],'|',r['citation ou calcul'][:95])
