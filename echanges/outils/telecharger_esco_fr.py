import json,sys,urllib.request,concurrent.futures as cf
codes=list(json.load(open(sys.argv[1])).keys())
def fetch(u):
    for _ in range(3):
        try: return json.load(urllib.request.urlopen(u,timeout=30))
        except Exception: pass
    return None
def grp(c):
    d=fetch(f"https://ec.europa.eu/esco/api/resource/concept?uri=http://data.europa.eu/esco/isco/C{c}&language=fr")
    return c,d.get('title'),[(o['href'],o['title']) for o in d['_links'].get('narrowerOccupation',[])]
out={};todo=[]
with cf.ThreadPoolExecutor(8) as ex:
    for c,t,occ in ex.map(grp,codes):
        out[c]={'fr':t,'metiers':[x[1] for x in occ]};todo+= [(c,h) for h,_ in occ]
seen=set()
while todo:
    nxt=[]
    def occ(a):
        c,h=a;d=fetch(h);return c,[(o['href'],o['title']) for o in (d or {}).get('_links',{}).get('narrowerOccupation',[])] if d else []
    with cf.ThreadPoolExecutor(8) as ex:
        for c,ch in ex.map(occ,todo):
            for h,t in ch:
                if h in seen: continue
                seen.add(h);out[c]['metiers'].append(t);nxt.append((c,h))
    todo=nxt
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(sum(len(v['metiers']) for v in out.values()))
