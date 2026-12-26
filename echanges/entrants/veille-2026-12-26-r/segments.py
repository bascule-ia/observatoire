# Prépare corrections.json : phrases entières (ancienne / nouvelle) à partir des segments corrigés. Lancé une seule fois, avant corriger.py.
import json, os
S = {e['id']: e for e in json.load(open('referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
CONTRE = 'contre-estim.json (contre-relecture à la source)'
FRI = 'https://forecastingresearch.org/pdf/economic-effects-of-ai.pdf'
W = [  # scénario, source relue, [(ancien FR, nouveau FR)], [(ancien EN, nouveau EN)]
 ('SC-010', CONTRE, [("moins de 15 % en douane en Asie-Pacifique", "utilisation de l'IA inférieure à 15 % dans la facilitation du commerce en Asie-Pacifique, de 1 à 40 % selon la sous-région")],
  [("under 15% in customs in Asia-Pacific", "AI use below 15% in trade facilitation in Asia-Pacific, from 1% to 40% by subregion")]),
 ('SC-016', CONTRE, [("environ 5 % de la richesse financière des ménages y est exposée", "en Australie, environ 5 % de la richesse financière des ménages est investie en actions d'entreprises liées à l'IA, estimation de la banque centrale")],
  [("about 5% of household financial wealth is exposed to them", "in Australia, about 5% of household financial wealth is invested in shares of AI-related companies, a central bank estimate")]),
 ('SC-018', CONTRE, [("(0,6 % des centres de données pour 18 % de la population)", "(l'Afrique entière : 0,6 % de la capacité mondiale des centres de données pour près de 18 % de la population)")],
  [("(0.6% of data centres for 18% of the population)", "(Africa as a whole: 0.6% of global data centre capacity for nearly 18% of the population)")]),
 ('SC-020', CONTRE, [("le FMI, la BCE et la BRI décrivent un financement de l'IA « complexe, circulaire et opaque » et des valorisations élevées", "la Banque d'Angleterre décrit un financement de l'IA de plus en plus « complexe, circulaire et opaque », la BRI le juge à effet de levier et opaque, et les valorisations sont élevées")],
  [("the IMF, the ECB and the BIS describe AI financing as 'complex, circular and opaque' and valuations as high", "the Bank of England describes AI financing as increasingly 'complex, circular and opaque', the BIS sees it as leveraged and opaque, and valuations are high")]),
 ('SC-035', CONTRE, [("essai randomisé suédois sur 59 810 femmes : un score d'IA sur mammographies négatives repère des cancers à venir", "essai randomisé suédois mené au sein d'un dépistage de 59 810 femmes : un score d'IA sur mammographies négatives désigne celles à qui proposer une IRM, ce qui réduit les cancers découverts trop tard")],
  [("Swedish randomised trial of 59,810 women: an AI score on negative mammograms spots future cancers", "a Swedish randomised trial run within the screening of 59,810 women: an AI score on negative mammograms picks out those to offer an MRI, which reduces cancers found too late")]),
 ('SC-045', CONTRE, [("le marché tourne autour de 20 milliards de dollars et croît d'environ 15 à 20 % par an, avec des années plus lentes", "le marché atteint 24,2 milliards de dollars en 2025, en hausse de 10,9 % (Wohlers), contre plus de 20 % par an avant la pandémie")],
  [("the market is around 20 billion dollars and grows about 15 to 20% a year, with slower years", "the market reached 24.2 billion dollars in 2025, up 10.9% (Wohlers), against more than 20% a year before the pandemic")]),
 ('SC-067', CONTRE, [("ont déjà sanctionné la surveillance des salariés (Amazon France Logistique, 32 millions d'euros en 2024)", "ont déjà sanctionné des dispositifs de suivi des salariés (Amazon France Logistique : 32 millions d'euros prononcés par la CNIL fin 2023, ramenés à 15 millions par le Conseil d'État le 23 décembre 2025, qui a écarté les griefs sur les trois indicateurs de suivi mais maintenu d'autres manquements)")],
  [("have already sanctioned employee surveillance (Amazon France Logistique, 32 million euros in 2024)", "have already sanctioned employee monitoring systems (Amazon France Logistique: 32 million euros imposed by the CNIL in late 2023, cut to 15 million by the Conseil d'État on 23 December 2025, which dismissed the complaints about the three monitoring indicators but upheld other breaches)")]),
 ('SC-102', CONTRE, [("(+0,8 point, Université de Zurich/KOF)", "(chômage des métiers les plus exposés en hausse d'environ 44 % de plus que celui des moins exposés ; effet estimé de +0,8 point sur le taux de chômage d'ensemble, sous hypothèse ; Université de Zurich/KOF)")],
  [("(+0.8 points, University of Zurich/KOF)", "(unemployment in the most exposed occupations up about 44% more than in the least exposed; estimated effect of +0.8 points on the overall unemployment rate, under an assumption; University of Zurich/KOF)")]),
 ('SC-108', CONTRE, [("l'adoption reste faible (10,6 % en 2024)", "l'adoption de l'IA reste limitée là où elle a été mesurée (10,6 % des répondants d'une enquête volontaire dans le secteur financier sud-africain, lancée en 2024 ; IA en général, pas agents de dépôts)")],
  [("adoption remains low (10.6% in 2024)", "AI adoption remains limited where it has been measured (10.6% of respondents to a voluntary survey of South Africa's financial sector launched in 2024; AI in general, not deposit agents)")]),
 ('SC-112', CONTRE, [("OCDE : 47 % des employeurs disent les débutants plus touchés", "OCDE : là où l'IA a réduit les effectifs, 47 % des employeurs concernés disent les débutants plus touchés")],
  [("OECD: 47% of employers say beginners are hit harder", "OECD: where AI has reduced headcount, 47% of the employers concerned say beginners are hit harder")]),
 ('SC-118', CONTRE, [("(47 % des employeurs disent qu'ils sont plus touchés)", "(47 % des employeurs chez qui l'IA a réduit les effectifs disent qu'ils sont plus touchés)")],
  [("(47% of employers say they are hit harder)", "(47% of the employers where AI has reduced headcount say they are hit harder)")]),
 ('SC-134', 'signal du 21/12 de la même fiche (OCDE)', [("l'OCDE (47 % des employeurs disent les débutants plus touchés)", "l'OCDE (là où l'IA réduit les effectifs, 47 % des employeurs concernés disent les débutants plus touchés)")],
  [("the OECD (47% of employers say beginners are hit harder)", "the OECD (where AI reduces headcount, 47% of the employers concerned say beginners are hit harder)")]),
 ('SC-124', 'signal du 05/12 de la même fiche (Banque mondiale : capacité)', [("(Afrique : 0,6 % des centres de données pour 18 % de la population)", "(Afrique : 0,6 % de la capacité mondiale des centres de données pour 18 % de la population)")],
  [("(Africa: 0.6% of data centres for 18% of the population)", "(Africa: 0.6% of global data centre capacity for 18% of the population)")]),
 ('SC-136', 'https://cipit.org/wp-content/uploads/2025/11/AI-and-the-African-Gig-Economy.pdf (p. 41, passage sur l\'Afrique et le Kenya)', [("seuls 10 % des annotateurs auraient", "en Afrique, seuls 10 % des annotateurs auraient")],
  [("only 10% of annotators reportedly have contractual protection", "in Africa, only 10% of annotators reportedly have contractual protection")]),
 ('SC-138', 'https://www.pewresearch.org/short-reads/2026/08/18/young-adults-in-the-us-are-increasingly-wary-of-ai/', [("l'inquiétude monte (37 % en 2021, 50 % en 2025, 52 % en 2026)", "l'inquiétude des Américains a monté depuis 2021, mais pas sans pause (37 % en 2021, 52 % en 2023, 50 % en 2025, 52 % en 2026)")],
  [("concern is rising (37% in 2021, 50% in 2025, 52% in 2026)", "Americans' concern has risen since 2021, though not steadily (37% in 2021, 52% in 2023, 50% in 2025, 52% in 2026)")]),
 ('SC-140', 'signal du 04/12 de la même fiche (Fortune, non rouvert : 403)', [("des puces amorties en trois à six ans", "des puces amorties comptablement en cinq à six ans, alors que des critiques les jugent sans valeur au bout de trois ans")],
  [("chips depreciated over three to six years", "chips depreciated on the books over five to six years, while critics consider them worthless after three")]),
 ('SC-142', 'signal de la fiche SC-137 (OpinionWay pour Cegid)', [("67 % des salariés utilisateurs passent par des outils non fournis", "67 % des salariés de bureau utilisateurs passent par des outils non fournis")],
  [("67% of employees who use AI go through tools not provided by their employer", "67% of office workers who use AI go through tools not provided by their employer")]),
 ('SC-146', 'https://huggingface.co/Amazon-FMR/Ergo', [("un agent ouvert annoncé à 1 $ par million de jetons", "un agent ouvert annoncé à 1 $ par million de jetons en entrée et 3 $ en sortie")],
  [("an open agent announced at $1 per million tokens", "an open agent announced at $1 per million input tokens and $3 per million output tokens")]),
 ('SC-147', FRI, [("(73,2 % en 2030, 75 % en 2050)", "(part du patrimoine détenue par les 10 % les plus riches aux États-Unis : 73,2 % en 2030, 75 % en 2050)")],
  [("(73.2% in 2030, 75% in 2050)", "(share of US wealth held by the richest 10%: 73.2% in 2030, 75% in 2050)")]),
 ('SC-148', 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=PRS85006173', [("la part du travail est déjà à 93,7, son plus bas depuis 1947", "aux États-Unis, l'indice de la part du travail du secteur marchand non agricole (base 100 en 2017) est déjà à 93,3 au 3e trimestre 2026 (93,7 à la lecture précédente), son plus bas depuis 1947")],
  [("the labour share is already at 93.7, its lowest since 1947", "the US nonfarm business labour share index (2017 = 100) is already at 93.3 in Q3 2026 (93.7 at the previous reading), its lowest since 1947")]),
 ('SC-149', FRI, [("les économistes jugent sa mise en œuvre très improbable (0,4 %)", "les économistes jugeaient très improbable (0,4 %) qu'un revenu universel de 1 000 $ par mois, ou une mesure proche, soit mis en œuvre aux États-Unis d'ici fin 2026")],
  [("economists consider implementation very unlikely (0.4%)", "economists considered it very unlikely (0.4%) that a $1,000-a-month universal basic income, or a similar policy, would be implemented in the United States by the end of 2026")]),
 ('SC-150', FRI, [("c'est ce que prévoient les économistes dans le scénario rapide (80 % en 2050), mais ils jugent", "les économistes ne prévoient qu'une partie de ce tableau dans le scénario rapide (80 % du patrimoine aux 10 % les plus riches des États-Unis en 2050, avec un revenu médian qui continue de monter), et ils jugent")],
  [("this is what economists forecast in the fast scenario (80% in 2050), but they consider", "economists forecast only part of this picture in the fast scenario (the richest 10% holding 80% of US wealth in 2050, with median income still rising), and they consider")]),
]
C = []
for sc, src, fr, en in W:
    o = S[sc]['observatory_estimate']
    a, b = o['why'], o['why_en']
    n, m = a, b
    for x, y in fr:
        assert n.count(x) == 1, (sc, x); n = n.replace(x, y)
    for x, y in en:
        assert m.count(x) == 1, (sc, x, m); m = m.replace(x, y)
    C.append({'sujet': sc, 'source_relue': src, 'consulte': '2026-12-25', 'ancien': a, 'fr': n, 'ancien_en': b, 'en': m})
for sc, src, a, n, b, m in [
    ('SC-010', CONTRE, "dans les procédures douanières de la région montre", "dans la facilitation du commerce de la région montre",
     "in the region's customs procedures shows", "in the region's trade facilitation shows"),
    ('SC-016', CONTRE, "et environ 5 % de la richesse financière des ménages y est exposée.", "et, en Australie, environ 5 % de la richesse financière des ménages y est exposée.",
     "and about 5% of household financial wealth is exposed to them.", "and, in Australia, about 5% of household financial wealth is exposed to them.")]:
    C.append({'sujet': sc, 'source_relue': src, 'consulte': '2026-12-25', 'ancien': a, 'fr': n, 'ancien_en': b, 'en': m})
json.dump(C, open(os.path.dirname(os.path.abspath(__file__)) + '/corrections.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
