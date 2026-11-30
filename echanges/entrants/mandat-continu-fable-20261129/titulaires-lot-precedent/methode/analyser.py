import json,re,html,unicodedata,os,subprocess,collections
B='/home/user/bascule_paquet/'
R=json.load(open(B+'etape3-2026-11-29/recu/REGISTRE-ACTEURS-DETAILLE.json',encoding='utf-8')); REC=json.load(open('recuperation.json'))
def norm(s): return re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).lower().replace('-',' ').replace('’',"'"))
TX={}
def texte(u):
    if u in TX: return TX[u]
    v=REC.get(u); t=''
    if v and v['code']=='200' and os.path.exists(v['fichier']):
        raw=open(v['fichier'],'rb').read()
        if raw[:4]==b'%PDF':
            try: t=subprocess.run(['pdftotext','-layout',v['fichier'],'-'],capture_output=True,text=True,timeout=60).stdout
            except Exception: t=''
        else:
            t=raw.decode('utf-8',errors='replace'); t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',t,flags=re.S); t=html.unescape(re.sub(r'<[^>]+>',' ',t))
        t=re.sub(r'\s+',' ',t)
    TX[u]=t; return t
def personnes(t):
    t=re.sub(r'\([^)]*\)',' ',t); P=[]
    for seg in re.split(r'\s*;\s*|\s+et\s+|,\s*',t):
        m=re.search(r"((?:[A-ZÉÈÀÂÎÔÛÇ][\w'’\-éèêëàâîïôöûüç]+\.?\s+){1,3}[A-ZÉÈÀÂÎÔÛÇ][\w'’\-éèêëàâîïôöûüç]+)",seg.strip())
        if m and not re.search(r'non vérifi|multiples|titulaire|Président|Directeur|Ministre|Secrétaire',m.group(1)): P.append(m.group(1).strip())
    return P
OFF=re.compile(r'(\.gouv\.fr|elysee\.fr|assemblee-nationale\.fr|senat\.fr|vie-publique\.fr|europa\.eu|conseil-constitutionnel\.fr|legifrance|ccomptes\.fr|banque-france\.fr|cnil\.fr|arcep\.fr|cre\.fr|amf-france\.org|has-sante\.fr|defenseurdesdroits\.fr|lecese\.fr|cnsa\.fr|whitehouse\.gov|gov\.uk|un\.org|federalreserve\.gov|bankofengland|acpr|anssi|inria\.fr|cnrs\.fr|france-travail|francetravail|autoritedelaconcurrence|arcom\.fr|urssaf|caf\.fr|ameli\.fr|assurance-maladie)')
L=[]
for i,r in enumerate(R):
    us=[u.strip().rstrip('.,)') for u in re.split(r'\s*;\s*|\s+',r.get('url_source_du_nom') or '') if u.startswith('http')]
    if not us: continue
    P=personnes(r['titulaire'])
    for p in (P or ['']):
        best=None
        for u in us:
            t=texte(u); n=norm(t); pn=norm(p); res='page non lue (code %s)'%REC.get(u,{}).get('code','?'); snip=''
            if t:
                j=n.find(pn) if pn else -1
                if j>=0: res='nom complet retrouvé'
                else:
                    sn=pn.split(' ')[-1] if pn else ''
                    j=n.find(' '+sn) if len(sn)>3 else -1
                    res='nom de famille seul retrouvé' if j>=0 else 'nom absent de la page'
                if j>=0: snip=t[max(0,j-170):j+230]
            c=(res,u,snip)
            if best is None or ('complet' in res and 'complet' not in best[0]) or ('seul' in res and 'absent' in best[0]) or ('non lue' in best[0] and 'non lue' not in res): best=c
        loc=''
        f=r.get('fichier_source_du_nom') or ''
        for ff in re.split(r'\s*;\s*',f):
            if ff and os.path.exists(B+ff) and p: loc='oui' if norm(p) in norm(open(B+ff,encoding='utf-8',errors='replace').read()) else (loc or 'non')
        L.append(dict(ligne=i,code=r['code'],role=r['role'],institution=r['institution'],titulaire=r['titulaire'],personne=p,depuis=r['titulaire_depuis'],source=r['source_du_nom'],url=best[1],officielle='oui' if OFF.search(best[1]) else 'non',resultat=best[0] if p else 'aucune personne nommée dans le champ',extrait=best[2],copie_locale=loc,date_saisie=r['date_de_verification'],lot=r['lot']))
json.dump(L,open('analyse.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(L),collections.Counter(x['resultat'] for x in L)); print(collections.Counter((x['resultat'][:14],x['officielle']) for x in L)); print(len({(x['code'],x['personne']) for x in L}), len({x['personne'] for x in L if x['personne']}))
