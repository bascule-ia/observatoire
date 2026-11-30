import subprocess,re,html,sys,json,hashlib,os
U={
'PAT':('https://www.iledefrance.ars.sante.fr/association-dusagers-du-systeme-de-sante-comment-etre-agreee',r'(?i)seules les associations agréées[^.]{0,300}\.|représent[^.]{0,80}usagers[^.]{0,200}\.'),
'CONS':('https://www.service-public.gouv.fr/particuliers/vosdroits/F1126',r'(?i)associations? (nationales? )?de (défense des )?consommateurs agréées?[^.]{0,260}\.'),
'AGE':('https://www.pour-les-personnes-agees.gouv.fr/preserver-son-autonomie/perte-d-autonomie-evaluation-et-droits/le-cdca-conseil-departemental-de-la-citoyennete-et-de-l-autonomie',r'(?i)(le CDCA|conseil départemental de la citoyenneté)[^.]{0,320}\.'),
'PLAT':('https://www.vie-publique.fr/loi/279617-ordonnance-21-avril-2021-representation-travailleurs-plateformes',r'(?i)(représentation|représentants?)[^.]{0,300}plateformes[^.]{0,200}\.'),
'SAL':('https://www.inrs.fr/demarche/carrefour-CSE/CSE-missions-attributions/CSE-consultations.html',r'(?i)(introduction de nouvelles technologies)[^.]{0,260}\.'),
'PUB':('https://www.fonction-publique.gouv.fr/etre-agent-public/mes-droits-et-obligations/dialogue-social/les-comites-sociaux',r'(?i)(comités? sociaux?)[^.]{0,320}\.'),
'RIV':('https://www.ecologie.gouv.fr/politiques-publiques/associations-agreees-protection-lenvironnement',r'(?i)(associations? agréées?)[^.]{0,320}\.'),
'MIN':('https://www.defenseurdesdroits.fr/defense-des-droits-de-lenfant-143',r'(?i)(Défenseur des enfants|droits de l.enfant)[^.]{0,300}\.'),
'ACT':('https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/vos-recours-en-cas-de-litige/associations-agreees',r'(?i)(associations? (de défense des investisseurs|agréées?))[^.]{0,300}\.'),
'ELE':('https://www.service-public.gouv.fr/particuliers/vosdroits/F1390',r'(?i)(représentants? des parents d.élèves|parents d.élèves)[^.]{0,300}\.'),
}
out={}
for k,(u,pat) in U.items():
    f='%s.html'%k
    r=subprocess.run(['curl','-s','-L','-m','45','-A','research-client',u,'-o',f,'-w','%{http_code}'],capture_output=True,text=True)
    code=r.stdout.strip(); t=''
    if os.path.exists(f):
        t=open(f,encoding='utf-8',errors='replace').read(); t=html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
    ms=[m.group(0) for m in re.finditer(pat,t)][:3]
    out[k]={'url':u,'code':code,'taille_texte':len(t),'passages':ms,'sha':hashlib.sha256(open(f,'rb').read()).hexdigest() if os.path.exists(f) else ''}
    open('%s.txt'%k,'w',encoding='utf-8').write(t)
    print(k,code,len(t),'|',(ms[0][:330] if ms else 'AUCUN PASSAGE'))
json.dump(out,open('../../fetch10.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
