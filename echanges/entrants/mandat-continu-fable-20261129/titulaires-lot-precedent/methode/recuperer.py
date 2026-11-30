import json,re,hashlib,subprocess,os,concurrent.futures as cf
R=json.load(open('/home/user/bascule_paquet/etape3-2026-11-29/recu/REGISTRE-ACTEURS-DETAILLE.json',encoding='utf-8'))
urls=sorted({u.strip().rstrip('.,)') for r in R for u in re.split(r'\s*;\s*|\s+',r.get('url_source_du_nom') or '') if u.startswith('http')})
def get(u):
    f='pages/'+hashlib.sha1(u.encode()).hexdigest()[:16]
    try:
        p=subprocess.run(['curl','-sL','-m','30','--max-filesize','15000000','-A','Mozilla/5.0 (X11; Linux x86_64) research-client','-H','Accept-Language: fr,en;q=0.8','-o',f,'-w','%{http_code} %{content_type}',u],capture_output=True,text=True,timeout=45)
        code=p.stdout.strip()
    except Exception as e: code='000 '+type(e).__name__
    return u,dict(fichier=f,code=code.split(' ')[0],type=' '.join(code.split(' ')[1:]),taille=os.path.getsize(f) if os.path.exists(f) else 0)
with cf.ThreadPoolExecutor(8) as ex: res=dict(ex.map(get,urls))
json.dump(res,open('recuperation.json','w'),indent=1)
import collections; print(len(urls),collections.Counter(v['code'] for v in res.values()))
