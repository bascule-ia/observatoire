# Comme telecharger_esco_fr.py, mais garde l'URI ESCO de chaque métier : {code: {fr, metiers:[[uri, titre_fr]]}}
import json,sys,urllib.request,urllib.parse,concurrent.futures as cf
codes=list(json.load(open(sys.argv[1])).keys())
def fetch(u):
    for _ in range(3):
        try: return json.load(urllib.request.urlopen(u,timeout=30))
        except Exception: pass
    return None
uri=lambda h:urllib.parse.parse_qs(urllib.parse.urlparse(h).query).get('uri',[h])[0]
def grp(c):
    d=fetch(f"https://ec.europa.eu/esco/api/resource/concept?uri=http://data.europa.eu/esco/isco/C{c}&language=fr")
    return c,d.get('title'),[(o['href'],o['title'],o.get('uri') or uri(o['href'])) for o in d['_links'].get('narrowerOccupation',[])]
out={};todo=[];seen=set()
with cf.ThreadPoolExecutor(8) as ex:
    for c,t,occ in ex.map(grp,codes):
        out[c]={'fr':t,'metiers':[[u,x] for _,x,u in occ]};todo+=[(c,h) for h,_,_ in occ];seen|={u for _,_,u in occ}
while todo:
    nxt=[]
    def occ(a):
        c,h=a;d=fetch(h)
        return c,[(o['href'],o['title'],o.get('uri') or uri(o['href'])) for o in (d or {}).get('_links',{}).get('narrowerOccupation',[])]
    with cf.ThreadPoolExecutor(8) as ex:
        for c,ch in ex.map(occ,todo):
            for h,t,u in ch:
                if u in seen: continue
                seen.add(u);out[c]['metiers'].append([u,t]);nxt.append((c,h))
    todo=nxt
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(sum(len(v['metiers']) for v in out.values()))
