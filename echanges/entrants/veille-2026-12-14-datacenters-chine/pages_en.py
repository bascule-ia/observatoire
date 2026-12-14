"""Ajoute à traduction/memoire-en.json les traductions des textes du 14/12/2026, puis pose dans les pages anglaises des
7 scénarios les mêmes ajouts que dans les pages françaises, aux mêmes endroits. Idempotent. Remplace ici langues_en.py, qui,
lancé hors de la chaîne d'export de CAP, réécrit les liens de toutes les pages.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-14-datacenters-chine/pages_en.py"""
import importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', ICI + '/integrer_datacenters_chine.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

EN = {
    g.S_CHINE: ("2026-12-14 · China, measured: in 2025, 3.8 billion card-hours of AI computing were supplied and 1.4 billion used, "
                "an actual utilization rate of 36.8% (CAICT); “more than six tenths” of AI computing idle. Yet racks were 71.4% occupied "
                "at the end of June 2026: servers are installed but run little. Centres built by city investment platforms and small centres "
                "are the emptiest and largely loss-making; more than 500 AI computing centres in operation and nearly 400 under construction or planned. "
                "— Le Monde (14/12/2026); Economic Daily (09/11/2026); Securities Times (29/09/2026); State Council press conference (20/07/2026)"),
    g.S_ABANDON: ("2026-12-14 · China: Hubei Radio & TV's computing centre near Wuhan (2.5 billion yuan planned) was abandoned in October 2026, "
                  "the private investor never having paid the 300 million yuan on which the agreement depended; according to Le Monde, about a hundred "
                  "projects were abandoned in 2025 for lack of private funding (figure not found at its source). — National Business Daily (28/10/2026); Le Monde (14/12/2026)"),
    g.C_STRUCT: ("2026-12-14 · Limits: the Chinese press describes a structural imbalance, not an overall overcapacity: high-end computing remains scarce, "
                 "the big digital groups run at full capacity and the three telecom operators are profitable. The 36.8% concerns 2025 and AI computing; "
                 "the State still plans 4 trillion yuan of investment in the computing network over 2026-2030. Nothing is measured outside China. "
                 "— Securities Times (29/09/2026); Economic Daily (09/11/2026)"),
    g.S_ENERGIE: ("2026-12-14 · China: new data centres in the national hub nodes must draw more than 80% of their electricity from green sources from the end of 2025; "
                  "according to Le Monde, projects are refused or cancelled when their planned consumption exceeds local quotas, and under-used centres "
                  "close, crushed by energy and maintenance bills. — National action plan of 23/07/2024 (NDRC, MIIT, NEA, NDA); Le Monde (14/12/2026)"),
    g.S_PUCES: ("2026-12-14 · China: what is scarce is high-end computing; what is in surplus is low-end computing with no use. Advanced chips are "
                "concentrated at DeepSeek, Alibaba, Tencent and ByteDance; local public centres, equipped with entry-level or mid-range chips, cannot keep up "
                "with large models. A centre switched to Huawei Ascend chips reaches 80 to 90% utilization after tuning by the manufacturer. "
                "— Le Monde (14/12/2026); Securities Times (29/09/2026)"),
    g.C_PUCES: ("2026-12-14 · Limits: the share of Chinese chips in these centres is not quantified; the Ascend case at 80-90% comes from a witness quoted by the press, "
                "not from a public measurement. — Securities Times (29/09/2026)"),
    g.SUIVI_140['observation']: ("In China, measured: 36.8% actual utilization of AI computing in 2025; centres of local public platforms largely empty "
                                 "and loss-making, projects abandoned for lack of funding, while the big digital groups and the operators run at full capacity "
                                 "or are profitable: many have invested, few recoup. Still no failure of a major frontier player; nothing measured outside China."),
    g.SUIVI_140['jugement']: "Claude (Anthropic); previous verdict kept above (2026-12-04: not measurable)",
}

import csv, re
did = g.ids_documents(g.R)
liens = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(g.R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
notes = lambda b: re.findall(r'<p class="fnote">([^<]*)</p>', b)
for sid, aj in g.AJOUTS.items():
    for u in aj['sources']:
        d = did[u]; l = liens[(d, sid)]
        fr, en = notes(g.bloc_source(u, sid, d, l, False)), notes(g.bloc_source(u, sid, d, l, True))
        for a, b in zip(fr, en):
            EN[g.html.unescape(a)] = g.html.unescape(b)

M = g.R + 'traduction/memoire-en.json'
mem = json.load(open(M, encoding='utf-8'))
neuf = {k: v for k, v in EN.items() if mem['fr_en'].get(k) != v}
if neuf:
    mem['fr_en'].update(neuf)
    json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('traductions ajoutées :', len(neuf))
faites = [sid for sid in g.AJOUTS if g.poser(g.R + 'dist/en/scenarios/' + sid.lower() + '.html', sid, True, lambda s: EN[s])]
# vérifie que chaque texte posé côté FR a sa traduction
assert all(k in mem['fr_en'] for k in EN)
print('pages EN :', faites)
