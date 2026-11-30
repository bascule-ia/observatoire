import json,re,collections,unicodedata
H='/home/user/bascule_paquet/opus-2026-11-29/'
rows=json.load(open(H+'A2/travail/couples.json',encoding='utf-8'))
def terr(s):
    s=s or ''
    if re.search(r'(?i)monde|mondial|global|international|pays de l|OCDE|marchés',s): return 'monde'
    if re.search(r'(?i)états-unis|\bUS\b|USA|américain|Californie|Fortune',s): return 'États-Unis'
    if re.search(r'(?i)UE|union européenne|europe|zone euro|EU-?27|UE-27',s): return 'Union européenne'
    if re.search(r'(?i)royaume-uni|irlande|allemagne|maroc|philippines|tunisie|chine|canada|italie|espagne',s): return 'autre pays'
    if re.search(r'(?i)france|métropol|national|île-de-france|idf',s): return 'France'
    return 'non précisé'
IA=r'(?i)\bIA\b|intelligence artificielle|génératif|générative|\bagents?\b|robot|centres? de données|modèles? (de pointe|d.IA)|LLM|algorithm|automatis|chatbot|conversationnel|apprentissage automatique|ChatGPT|\bClaude\b|METR|horizon (temporel|à)|Epoch|\bGPU\b|supercalcul|humanoïde|vidéo(surveillance|protection) algorithmique|Remote Labor|hyperscal|calcul avancé|assistant|ingérences?|reconnaissance (d.images|vocale)|\bE_AI|technologies? d.IA|Mon Assistant|PECAN|dispositifs médicaux (numériques|à IA)|Olympiades|incidents d.IA|auto-réplication|contournement|cloud'
ATT=r'(?i)imput\w* à l.IA|attribu\w* à l.IA|due? au recours|liée?s? à l.IA|à cause de l.IA|utilisation de l.intelligence artificielle|du fait de l.IA|baisse d.activité attribuée|concurrence de l.IA|gains? de productivité li'
TOK=lambda s: {w for w in re.findall(r'[a-zàâéèêëîïôûüç0-9]{4,}',unicodedata.normalize('NFKC',(s or '').lower())) if w not in {'part','dans','avec','pour','plus','sans','entre','leur','leurs','selon','être','sont','fois','depuis','2024','2025','2026','2023','2027','2028','2030','millions','milliers','France','france','entreprises'}}
def classer(r):
    tr=terr(r['terr']) if r['terr'].strip() else terr(r['champ']); te=terr(r['evterr'])
    autre=(tr not in ('France','non précisé') and te=='France') 
    ia=bool(re.search(IA,r['ind']+' '+r['champ'])); att=bool(re.search(ATT,r['ind']+' '+r['champ']))
    ov=len(TOK(r['ind'])&TOK(r['evdef']+' '+r['evpop']))
    if autre: p=('partielle','autre territoire (%s) que l’événement (%s)'%(tr,te))
    elif ov>=3: p=('pertinente','même grandeur ou même champ que l’événement : point de départ ou niveau actuel')
    elif r['role'] in ('carte','calcul d’ampleur'): p=('pertinente comme base de calcul','grandeur reprise dans le calcul d’ampleur affiché ; la conclusion dépend de l’hypothèse de la formule')
    else: p=('contexte','grandeur voisine : éclaire l’événement sans le mesurer')
    if att: a=('attribuée par la source ou les répondants','l’effet est imputé à l’IA par déclaration ; ce n’est pas une mesure causale')
    elif ia: a=('mesure l’IA elle-même','adoption, usage, capacité, infrastructure ou incident liés à l’IA : ce n’est pas une mesure d’effet')
    elif r['role'] in ('carte','calcul d’ampleur') and ov<3: a=('sans objet : base de calcul','grandeur de référence (effectif, montant, population) ; la part de l’IA dans l’effet calculé n’est pas établie')
    else: a=('non établie','grandeur toutes causes : la source ne sépare pas l’effet de l’IA')
    return p,a,tr,te
if __name__=='__main__':
    import sys
    a,b=int(sys.argv[1]),int(sys.argv[2])
    rows.sort(key=lambda r:(r['role']!='carte',r['role']!='calcul d’ampleur',r['ev'],r['ref']))
    for i,r in enumerate(rows[a:b],a):
        p,at,tr,te=classer(r)
        print('%d|%s|%s|%s|%s|%s %s|%s|%s>%s|P:%s|A:%s|EV:%s'%(i,r['ev'][4:],r['role'][:5],r['ref'][4:38],r['ind'][:70],str(r['val'])[:10],r['unite'][:10],r['per'][:10],tr[:6],te[:6],p[0][:12],at[0][:14],r['evdef'][:110]))
