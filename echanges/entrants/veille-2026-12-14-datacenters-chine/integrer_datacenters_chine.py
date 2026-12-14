"""14/12/2026 : centres de données chinois vides ou sous-utilisés. Article du Monde du 14/12/2026 (Jordan Pouille), transmis
par Clément, et ses sources chinoises retrouvées dans leur langue : Economic Daily (9/11/2026, chiffre de l'Académie chinoise
des technologies de l'information et de la communication, CAICT), Securities Times (29/09/2026), conférence du Bureau
d'information du Conseil des affaires de l'État (20/07/2026, via IT之家), National Business Daily (28/10/2026, projet de
Hubei Radio & TV abandonné) et plan d'action national du 23/07/2024 (électricité verte > 80 %).
Le texte du Monde n'est pas reproduit (reproduction interdite) : cité, résumé, lien. Non retrouvé à la source : la centaine
de projets abandonnés en 2025 et la citation de China High-Tech (23/11/2026), signalés comme tels.
Relie SC-140, SC-115, SC-093, SC-114, SC-055, SC-061, SC-066. Réexamen : SC-140 passe de « non mesurable » à « compatible »
(verdict précédent conservé) ; aucune probabilité changée ; les autres verdicts restent inchangés.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-14-datacenters-chine/integrer_datacenters_chine.py --pieces <dossier> [--ecrire]
Puis : python3 -I echanges/entrants/veille-2026-12-14-datacenters-chine/pages_en.py
"""
import argparse, csv, hashlib, html, io, json, os, re

DATE = '2026-12-14'
DATE_LONG = ('14 décembre 2026', '14 December 2026')
FAM = 'CALCUL-CHINE-2026-12-14'
PAR = "Claude (Anthropic), ajout demandé par Clément le 14/12/2026, par PR"
U_LM = 'https://www.lemonde.fr/economie/article/2026/12/14/en-chine-les-data-centers-abandonnes-ou-fonctionnant-en-sous-regime-se-multiplient_6821523_3234.html'
U_ED = 'https://finance.qianlong.com/2026/1109/8748649.shtml'
U_ST = 'https://news.10jqka.com.cn/20260929/c680336425.shtml'
U_IT = 'https://www.ithome.com/0/978/943.htm'
U_NBD = 'https://www.nbd.com.cn/articles/2026-10-28/4625664.html'
U_PLAN = 'https://www.gov.cn/zhengce/zhengceku/202407/P020240724272072479001.pdf'

A140 = [('SC-140', 'renforce', "En Chine, beaucoup de centres de calcul construits, peu utilisés et souvent déficitaires ; seuls les géants du numérique et les opérateurs tournent à plein."),
        ('SC-115', 'documente', "Investissement public local dans le calcul d'IA retourné en Chine : centres vides, projets abandonnés faute de financement."),
        ('SC-093', 'documente', "Surinvestissement d'infrastructure mesuré en Chine (36,8 % d'utilisation réelle), sans krach à ce jour."),
        ('SC-114', 'documente', "Capacités de calcul inactives en Chine : décalage entre l'offre construite et la demande réelle, pas une baisse mesurée des gains de l'IA.")]
APUCES = [('SC-061', 'documente', "En Chine, puces avancées concentrées chez quelques géants ; centres publics équipés de puces bas de gamme ; montée des puces Ascend."),
          ('SC-066', 'documente', "Souveraineté de calcul chinoise : programme « Données de l'Est, Calcul de l'Ouest » et centres publics sous-utilisés.")]

DOCS = [
    dict(cle='lemonde', fichier=None, url=U_LM, titre="En Chine, les data centers abandonnés ou fonctionnant en sous-régime se multiplient",
         auteurs='Jordan Pouille (correspondance à Pékin)', institutions='Le Monde', date_publication='2026-12-14',
         type="article de presse (synthèse de sources chinoises)", langue='français', perimetre_geographique='Chine',
         methodologie="Article d'abonné lu dans le texte transmis par Clément ; non reproduit (reproduction interdite par Le Monde). Il s'appuie sur le Bureau d'information du Conseil des affaires de l'État, la CAICT, Economic Daily, Securities Times, 21 Jingji et China High-Tech. Chiffres recoupés à leur source chinoise quand elle a été retrouvée (voir les fiches du même jour).",
         conclusions="[mesuré, repris] Taux d'occupation des centres de données chinois de 71,4 % fin juin 2026, mais utilisation réelle des serveurs de 36,8 %. [constat] Les centres financés par les villes et les provinces, équipés de puces d'entrée ou de milieu de gamme, ne suivent pas les grands modèles ; les puces avancées sont concentrées chez DeepSeek, Alibaba, Tencent et ByteDance ; les moins bien équipés ferment, écrasés par les factures d'énergie et de maintenance. [rapporté] Une centaine de projets abandonnés en 2025 faute de financement privé ; projet de Hubei Radio & TV près de Wuhan (environ 320 M€) abandonné en octobre 2026. [règle] Des projets sont refusés quand leur consommation dépasse les quotas locaux ou que leur part d'énergie renouvelable reste sous les seuils, qui peuvent atteindre 80 %.",
         limites="Article de synthèse. Le Monde attribue les 71,4 % à un rapport de septembre ; le chiffre a été donné à la conférence de presse du 20/07/2026. La centaine de projets abandonnés en 2025 et la citation de China High-Tech n'ont pas été retrouvées à leur source. Les 36,8 % portent sur le calcul d'IA en 2025.",
         acteurs='', statut="lu (texte d'abonné transmis par Clément, non reproduit)", passages=[],
         scenarios=A140 + [('SC-055', 'documente', "En Chine, quotas électriques locaux et seuils d'électricité renouvelable bloquent des projets ; factures d'énergie ferment des centres sous-utilisés.")] + APUCES),
    dict(cle='economic_daily', fichier='economic_daily.html', url=U_ED, titre='“算力荒”“算力躺”并存怎么破',
         auteurs='Economic Daily (经济日报), repris par Qianlong', institutions='经济日报 (Economic Daily)', date_publication='2026-11-09',
         type="article de presse d'un quotidien d'État", langue='chinois', perimetre_geographique='Chine',
         methodologie="Article d'analyse ; le taux de 36,8 % vient de la CAICT (voir la fiche Securities Times du même jour). Lu dans sa reprise par Qianlong (finance.qianlong.com).",
         conclusions="[repris, mesuré] Utilisation réelle du calcul d'IA national de 36,8 % : plus de six dixièmes inactifs, alors que le calcul haut de gamme manque au point qu'un grand fournisseur de modèles a suspendu les nouveaux abonnements. [constat] Les trois opérateurs télécoms sont bénéficiaires et les grands groupes du numérique tournent à plein ; les centres traditionnels et petits sont en grande partie déficitaires et forment, avec les plateformes publiques locales, l'essentiel du calcul inactif. [cause] Projets lancés sans clients identifiés ; configuration générale de moyen et bas de gamme. [proposition] Lier tout nouveau centre à une liste d'usages et à des contrats d'achat ; subventionner les utilisateurs (bons de calcul) plutôt que les constructeurs.",
         limites="Article d'opinion d'un quotidien d'État ; chiffre de 2025, repris de la CAICT. Les cas de réglage portant l'utilisation à plus de 80 % sont anonymes.",
         acteurs='', statut="acquis (texte intégral lu)",
         passages=['全国智能算力实际利用率仅36.8%，六成多的智能算力被闲置', '目前三大电信运营商整体实现盈利', '传统数据中心和中小算力中心则大量亏损',
                   '大量算力平台配置的是通用性、中低端算力，难以满足高端任务需求'],
         scenarios=A140),
    dict(cle='securities_times', fichier='securities_times.html', url=U_ST, titre='智算中心“满载”与“闲置”并存 冷热不均倒逼机制重构',
         auteurs='Securities Times (证券时报), repris par 10jqka', institutions='证券时报 (Securities Times)', date_publication='2026-09-29',
         type="enquête de presse financière", langue='chinois', perimetre_geographique='Chine',
         methodologie="Enquête auprès d'opérateurs et d'experts (certains sous pseudonyme) ; chiffres de la CAICT, d'Inspur et de l'Administration nationale des données. Lu dans sa reprise par 10jqka.",
         conclusions="[mesuré, CAICT] En 2025, environ 3,8 milliards d'heures-cartes de calcul d'IA offertes pour 1,4 milliard utilisées : utilisation réelle d'environ 36,8 %. [mesuré, Inspur] Utilisation moyenne des processeurs graphiques des centres de calcul d'IA d'environ 30 % au premier trimestre 2026. [constat] Pas de surcapacité globale mais un déséquilibre : les grands groupes du numérique sont saturés, les centres des plateformes d'investissement des villes et des capitaux publics locaux largement vides, les petites grappes de mille cartes tournent à vide. [mesuré, ANDS] Plus de 500 centres de calcul d'IA en service et près de 400 en construction ou en projet à fin juin 2026. [estimation] 4 000 milliards de yuans d'investissement direct supplémentaire dans le réseau de calcul sur 2026-2030. [cas] Un centre passé aux puces Ascend de Huawei atteint 80 à 90 % d'utilisation après réglage par le fabricant.",
         limites="Enquête de presse ; témoins en partie anonymes. Chiffres CAICT de 2025, Inspur du premier trimestre 2026. Les cartes non haut de gamme achetées avant 2026 pourraient ne pas être amorties, selon un témoin.",
         acteurs='', statut="acquis (texte intégral lu)",
         passages=['2025年我国智能算力供应量约38亿卡时，同期实际使用量仅14亿卡时，算力实际使用率约36.8%', '全国智算中心GPU平均利用率约30%',
                   '算力空置并非源于行业整体性过剩，而是结构性失衡', '地方城投、国资平台投建的智算中心，则存在广泛空置情况',
                   '全国在用智算中心超过500个，在建及规划项目近400个', '“十五五”时期算力网建设将新增直接投资4万亿元', '集群整体算力利用率攀升至80%—90%的高位'],
         scenarios=A140 + APUCES),
    dict(cle='ithome', fichier='ithome.html', url=U_IT, titre='我国智能算力规模达 2185EFLOPS，全国算力设施整体上架率达 71.4%',
         auteurs='IT之家 (归泷)', institutions="IT之家, d'après la conférence du Bureau d'information du Conseil des affaires de l'État", date_publication='2026-07-20',
         type="compte rendu de conférence de presse officielle", langue='chinois', perimetre_geographique='Chine',
         methodologie="Compte rendu des propos de Xie Cun, directeur de la gestion des télécommunications du ministère de l'Industrie et des Technologies de l'information, à la conférence du 20/07/2026.",
         conclusions="[mesuré] Fin juin 2026 : 2 185 EFLOPS (FP16) de calcul d'IA, dont 55,9 % dans l'Est, 32,6 % dans l'Ouest ; taux d'occupation des baies (上架率) de 71,4 %.",
         limites="Le taux d'occupation des baies mesure les serveurs installés, pas leur usage réel.",
         acteurs='', statut="acquis (texte intégral lu)",
         passages=['我国智能算力规模达 2185EFLOPS（FP16）', '全国算力设施整体上架率达 71.4%', '国务院新闻办公室于 2026 年 7 月 20 日'],
         scenarios=A140[:1]),
    dict(cle='nbd', fichier='nbd.html', url=U_NBD, titre='25亿元的光谷智算项目黄了！湖北广电两年算力布局搁浅：合作方3亿元生效资金迟迟未到位',
         auteurs='黄博文 (National Business Daily)', institutions='每日经济新闻 (National Business Daily)', date_publication='2026-10-28',
         type="article de presse financière sur une annonce de société cotée", langue='chinois', perimetre_geographique='Chine (Hubei)',
         methodologie="Article fondé sur l'annonce de Hubei Radio & TV (000665.SZ) du 28/10/2026.",
         conclusions="[fait] Hubei Radio & TV met fin au centre de calcul d'IA de Guanggu (Wuhan) : 2,5 milliards de yuans d'investissement prévus, au moins 25 000 P de calcul ; le partenaire, le fonds Huaxinxin, n'a pas versé les 300 millions de yuans qui conditionnaient l'accord.",
         limites="Un cas ; le devenir des bâtiments déjà construits n'est pas précisé.",
         acteurs='', statut="acquis (texte intégral lu)",
         passages=['同意终止与武汉华鑫信股权投资集团有限公司', '原计划基建投资25亿元、部署算力规模不少于25000P的项目'],
         scenarios=A140[:3]),
    dict(cle='plan', fichier='plan_ndrc.txt', url=U_PLAN, titre='数据中心绿色低碳发展专项行动计划',
         auteurs='国家发展改革委, 工业和信息化部, 国家能源局, 国家数据局', institutions="Commission nationale du développement et de la réforme ; MIIT ; Administration nationale de l'énergie ; Administration nationale des données", date_publication='2024-07-23',
         type="plan d'action officiel", langue='chinois', perimetre_geographique='Chine',
         methodologie="Texte officiel lu en PDF sur gov.cn.",
         conclusions="[règle] D'ici fin 2025, plus de 80 % d'électricité verte pour les nouveaux centres de données des nœuds nationaux de calcul ; mécanisme de coordination entre calcul et électricité.",
         limites="Objectif réglementaire ; son respect effectif n'est pas mesuré ici.",
         acteurs='', statut="acquis (texte intégral lu)",
         passages=['国家枢纽节点新建数据中心绿电占比超过80%'],
         scenarios=[('SC-055', 'documente', "Seuil chinois de plus de 80 % d'électricité verte pour les nouveaux centres de données des nœuds nationaux (fin 2025).")]),
]

S_CHINE = ("2026-12-14 · Chine, mesuré : en 2025, 3,8 milliards d'heures-cartes de calcul d'IA offertes pour 1,4 milliard utilisées, "
           "soit 36,8 % d'utilisation réelle (CAICT) ; « plus de six dixièmes » du calcul d'IA inactif. Les baies sont pourtant occupées à 71,4 % "
           "fin juin 2026 : les serveurs sont installés mais tournent peu. Les centres des plateformes d'investissement des villes et les petits centres "
           "sont les plus vides et en grande partie déficitaires ; plus de 500 centres de calcul d'IA en service et près de 400 en construction ou en projet. "
           "— Le Monde (14/12/2026) ; Economic Daily (09/11/2026) ; Securities Times (29/09/2026) ; conférence du Conseil des affaires de l'État (20/07/2026)")
S_ABANDON = ("2026-12-14 · Chine : le centre de calcul de Hubei Radio & TV près de Wuhan (2,5 milliards de yuans prévus) est abandonné en octobre 2026, "
             "l'investisseur privé n'ayant jamais versé les 300 millions de yuans qui conditionnaient l'accord ; selon Le Monde, une centaine de projets "
             "ont été abandonnés en 2025 faute de financement privé (chiffre non retrouvé à sa source). — National Business Daily (28/10/2026) ; Le Monde (14/12/2026)")
C_STRUCT = ("2026-12-14 · Limites : la presse chinoise parle d'un déséquilibre de structure, pas d'une surcapacité globale : le calcul haut de gamme reste rare, "
            "les grands groupes du numérique tournent à plein et les trois opérateurs télécoms sont bénéficiaires. Les 36,8 % portent sur 2025 et sur le calcul d'IA ; "
            "l'État prévoit encore 4 000 milliards de yuans d'investissement dans le réseau de calcul sur 2026-2030. Rien n'est mesuré hors de Chine. "
            "— Securities Times (29/09/2026) ; Economic Daily (09/11/2026)")
S_ENERGIE = ("2026-12-14 · Chine : les nouveaux centres de données des nœuds nationaux doivent tirer plus de 80 % de leur électricité de sources vertes dès fin 2025 ; "
             "selon Le Monde, des projets sont refusés ou annulés quand leur consommation prévue dépasse les quotas locaux, et les centres sous-utilisés "
             "ferment, écrasés par les factures d'énergie et de maintenance. — Plan d'action national du 23/07/2024 (NDRC, MIIT, NEA, ANDS) ; Le Monde (14/12/2026)")
S_PUCES = ("2026-12-14 · Chine : ce qui manque, c'est le calcul haut de gamme ; ce qui déborde, le calcul bas de gamme sans usage. Les puces avancées sont "
           "concentrées chez DeepSeek, Alibaba, Tencent et ByteDance ; les centres publics locaux, équipés de puces d'entrée ou de milieu de gamme, ne suivent pas "
           "les grands modèles. Un centre passé aux puces Ascend de Huawei atteint 80 à 90 % d'utilisation après réglage par le fabricant. "
           "— Le Monde (14/12/2026) ; Securities Times (29/09/2026)")
C_PUCES = ("2026-12-14 · Limites : la part des puces chinoises dans ces centres n'est pas chiffrée ; le cas Ascend à 80-90 % vient d'un témoin cité par la presse, "
           "pas d'une mesure publique. — Securities Times (29/09/2026)")


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': DATE, 'note': note}


SRC = {
    U_LM: src(U_LM, 'Le Monde (Jordan Pouille)', DOCS[0]['titre'], '2026-12-14', 'presse', "Lu (texte d'abonné transmis par Clément), non reproduit ; chiffres recoupés à leur source chinoise."),
    U_ED: src(U_ED, 'Economic Daily (经济日报)', DOCS[1]['titre'], '2026-11-09', 'presse', "Lu en chinois (reprise Qianlong)."),
    U_ST: src(U_ST, 'Securities Times (证券时报)', DOCS[2]['titre'], '2026-09-29', 'presse', "Lu en chinois (reprise 10jqka) ; chiffres CAICT, Inspur, ANDS."),
    U_IT: src(U_IT, "IT之家, conférence du Conseil des affaires de l'État", DOCS[3]['titre'], '2026-07-20', 'presse', "Lu en chinois."),
    U_NBD: src(U_NBD, 'National Business Daily (每日经济新闻)', DOCS[4]['titre'], '2026-10-28', 'presse', "Lu en chinois."),
    U_PLAN: src(U_PLAN, 'NDRC, MIIT, NEA, ANDS', DOCS[5]['titre'], '2024-07-23', 'officiel', "Texte officiel lu (gov.cn)."),
}
AJOUTS = {
    'SC-140': {'signals': [S_CHINE, S_ABANDON], 'counterevidence': [C_STRUCT], 'sources': [U_ED, U_ST, U_IT, U_NBD, U_LM]},
    'SC-115': {'signals': [S_CHINE, S_ABANDON], 'counterevidence': [C_STRUCT], 'sources': [U_ED, U_ST, U_NBD, U_LM]},
    'SC-093': {'signals': [S_CHINE, S_ABANDON], 'counterevidence': [C_STRUCT], 'sources': [U_ED, U_ST, U_NBD, U_LM]},
    'SC-114': {'signals': [S_CHINE], 'counterevidence': [C_STRUCT], 'sources': [U_ED, U_ST, U_LM]},
    'SC-055': {'signals': [S_ENERGIE], 'counterevidence': [], 'sources': [U_PLAN, U_LM]},
    'SC-061': {'signals': [S_PUCES], 'counterevidence': [C_PUCES], 'sources': [U_ST, U_LM]},
    'SC-066': {'signals': [S_PUCES], 'counterevidence': [C_PUCES], 'sources': [U_ST, U_LM]},
}
SUIVI_140 = {
    'date': DATE, 'verdict': 'compatible',
    'observation': ("En Chine, mesuré : 36,8 % d'utilisation réelle du calcul d'IA en 2025 ; centres des plateformes publiques locales largement vides "
                    "et déficitaires, projets abandonnés faute de financement, tandis que les grands groupes du numérique et les opérateurs tournent à plein "
                    "ou sont bénéficiaires : beaucoup ont investi, peu amortissent. Toujours aucune défaillance d'un grand acteur de pointe ; rien de mesuré hors de Chine."),
    'cap_indicator': None, 'source': U_ST,
    'jugement': "Claude (Anthropic) ; verdict précédent conservé ci-dessus (2026-12-04 : non mesurable)",
}
QUOI = "signals, counterevidence, secondary_sources (centres de données chinois vides ou sous-utilisés, Le Monde et sources chinoises)"
RESUME = ("SC-140, SC-115, SC-093, SC-114, SC-055, SC-061, SC-066 : centres de données chinois sous-utilisés (36,8 % d'utilisation réelle du calcul d'IA en 2025, "
          "71,4 % d'occupation des baies), projets abandonnés, seuil de 80 % d'électricité verte ; Le Monde du 14/12/2026 et sources chinoises. "
          "Réexamen : SC-140 passe de « non mesurable » à « compatible » (verdict précédent conservé) ; aucune probabilité changée.")
OBJET = ("Centres de données chinois vides ou sous-utilisés : Le Monde (14/12/2026) et ses sources chinoises (CAICT via Economic Daily et Securities Times, "
         "conférence du Conseil des affaires de l'État, Hubei Radio & TV, plan d'action de 2024).")
TITRES = {'signals': ('Signaux à surveiller', 'Signals to watch'), 'counterevidence': ('Éléments contradictoires', 'Contradictory evidence')}
VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}


def texte(p):
    b = open(p, 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('gbk', errors='ignore')
    t = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', '', t)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t)


def lire(path):
    s = open(path, encoding='utf-8', newline='').read()
    return s, next(csv.reader(io.StringIO(s), delimiter=';')), list(csv.DictReader(io.StringIO(s), delimiter=';'))


def ids_documents(racine):
    rows = list(csv.DictReader(open(racine + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';'))
    return {r['url']: r['document'] for r in rows}


def verser(a, racine):
    EXP = racine + 'dist/exports-v13/'
    T = {t: lire(EXP + t + '.csv') for t in ('documents', 'documents_scenarios')}
    sc_ids = {s['id'] for s in json.load(open(racine + 'referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
    urls = {r['url'] for r in T['documents'][2]}
    n = max(int(r['document'].split('-')[-1]) for r in T['documents'][2])
    ajout = {t: [] for t in T}; controle = []
    for d in DOCS:
        if d['fichier']:
            t = texte(os.path.join(a.pieces, d['fichier'])) if not d['fichier'].endswith('.txt') else re.sub(r'\s+', '', open(os.path.join(a.pieces, d['fichier']), encoding='utf-8').read())
            for p in d['passages']:
                assert p in t, (d['cle'], p)
            controle.append({'url': d['url'], 'lue_le': DATE, 'sha256_texte_extrait': hashlib.sha256(t.encode('utf-8')).hexdigest(),
                             'passages_retrouves': d['passages']})
        else:
            controle.append({'url': d['url'], 'lue_le': DATE, 'passages_retrouves': [], 'note': "texte d'abonné non reproduit"})
        if d['url'] in urls:
            print('déjà présent :', d['url']); continue
        n += 1; did = 'DOC-VEI-%04d' % n
        for s, lien, ex in d['scenarios']:
            assert s in sc_ids, s
            ajout['documents_scenarios'].append(dict(document=did, scenario=s, lien=lien, explication=ex))
        ajout['documents'].append(dict(document=did, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'], date_publication=d['date_publication'],
            url=d['url'], type=d['type'], langue=d['langue'], perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'],
            conclusions_principales=d['conclusions'], limites_methodologiques=d['limites'], acteurs_associes=d['acteurs'],
            scenarios_associes=' | '.join(sorted({s for s, _, _ in d['scenarios']})), statut_acces=d['statut'],
            date_derniere_verification=DATE, familles_de_veille=FAM))
    print(json.dumps({k: len(v) for k, v in ajout.items()}, ensure_ascii=False))
    if not a.ecrire or not ajout['documents']:
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t, rows in ajout.items():
        s, champs, anciens = T[t]
        tout = anciens + [{c: r.get(c, '') for c in champs} for r in rows]
        with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in s else '\n'); w.writeheader(); w.writerows(tout)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    K = racine + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items():
        champs = T[t][1]
        k[t] = k.get(t, []) + [{c: r.get(c, '') for c in champs} for r in rows]
    if FAM not in k['meta']['familles']:
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': OBJET,
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(controle, open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def relier(a, racine):
    P = racine + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    avant = {k: (e.get('rank'), json.dumps(e.get('probability'))) for k, e in E.items()}
    fait = []
    for sid, aj in AJOUTS.items():
        e = E[sid]
        if aj['signals'][0] in e['signals']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(SRC[u] for u in aj['sources'] if u not in urls)
        quoi = QUOI
        if sid == 'SC-140':
            sv = {k: v for k, v in SUIVI_140.items()}
            sv['sources_veille'] = sorted({ids_documents(racine)[u] for u in aj['sources'] if u in ids_documents(racine)})
            e['tracking'].append(sv)
            quoi = 'tracking (nouveau verdict « compatible » ; « non mesurable » du 04/12 conservé), ' + QUOI
        e['changes'].append({'date': DATE, 'by': PAR, 'what': quoi})
        fait.append(sid)
    print('scénarios :', fait)
    if not a.ecrire or not fait:
        return
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary': RESUME})
    assert avant == {k: (e.get('rank'), json.dumps(e.get('probability'))) for k, e in E.items()}
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(racine + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))


def bloc_source(u, sid, did, lien, en, tr=lambda s: s):
    s_ = SRC[u]
    lecture = {'presse': ('Presse', 'Press'), 'officiel': ('Source officielle', 'Official source')}[s_['reading']]
    if en:
        note = 'Check of %s, read at the source (%s): %s the scenario. Record: exports-v13/documents.csv.' % (DATE_LONG[1], did, VERBES[lien])
        if u == U_LM:
            note = "Check of %s, subscriber article read, not reproduced (%s): %s the scenario. Record: exports-v13/documents.csv." % (DATE_LONG[1], did, VERBES[lien])
    else:
        note = 'Vérification du %s, lu à la source (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (DATE_LONG[0], did, lien)
        if u == U_LM:
            note = "Vérification du %s, article d'abonné lu, non reproduit (%s) : %s le scénario. Fiche : exports-v13/documents.csv." % (DATE_LONG[0], did, lien)
    return ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
            % (u, html.escape(s_['author']), html.escape(s_['title']), s_['date'],
               (lecture[1] + ' · Consulted: ' if en else lecture[0] + ' · Consultation : ') + DATE, html.escape(note, quote=True)))


def avant_fin(h, debut, bloc):
    i = h.find(debut); assert i >= 0, debut
    fin = min(x for x in (h.find('<h3>', i + len(debut)), h.find('</section>', i)) if x >= 0)
    return h[:fin] + bloc + h[fin:]


def poser(f, sid, en, tr):
    """Pose signaux, contradictions, suivi (SC-140) et sources dans une page, FR ou EN. Idempotent."""
    aj = AJOUTS[sid]
    h = open(f, encoding='utf-8').read(); h0 = h
    E = lambda s: html.escape(tr(s), quote=True)
    if E(aj['signals'][0]) in h:
        return False
    ts, tc = ('<h3>%s</h3>' % TITRES['signals'][1 if en else 0]), ('<h3>%s</h3>' % TITRES['counterevidence'][1 if en else 0])
    if en and tc not in h and '<h3>Counterevidence</h3>' in h:
        tc = '<h3>Counterevidence</h3>'
    sig = ''.join('<p>' + E(v) + '</p>' for v in aj['signals'])
    con = ''.join('<p>' + E(v) + '</p>' for v in aj['counterevidence'])
    assert ts in h, (f, ts)
    h = avant_fin(h, ts, sig)
    if con:
        h = avant_fin(h, tc, con) if tc in h else avant_fin(h, ts, tc + con)
    if sid == 'SC-140':
        v = SUIVI_140
        did = {r: d for r, d in ids_documents(R).items()}
        sv = ', '.join(sorted(did[u] for u in aj['sources']))
        bloc = ('<div class="tracking"><p class="fnote">' + DATE + (' · consistent' if en else ' · compatible') + '</p><p>' + E(v['observation'])
                + '</p><p class="fnote">' + ('Judgement: ' if en else 'Jugement : ') + E(v['jugement']) + ' · ' + sv + '</p><a href="' + v['source']
                + '" target="_blank" rel="noopener">' + ('Monitoring source' if en else 'Source du suivi') + '</a></div>')
        assert h.count(ts) == 1
        h = h.replace(ts, bloc + ts, 1)
    tsrc = '<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution')
    i = h.find(tsrc); assert i >= 0, f
    fin = h.find('</section>', i)
    did = ids_documents(R)
    liens = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
    bloc = ''.join(bloc_source(u, sid, did[u], liens[(did[u], sid)], en) for u in aj['sources'] if 'href="%s"' % u not in h[i:fin])
    h = h[:fin] + bloc + h[fin:]
    open(f, 'w', encoding='utf-8').write(h)
    return True


R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pieces', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    verser(a, R)
    relier(a, R)
    if a.ecrire:
        faites = [sid for sid in AJOUTS if poser(R + 'dist/scenarios/' + sid.lower() + '.html', sid, False, lambda s: s)]
        print('pages FR :', faites)


if __name__ == '__main__':
    main()
