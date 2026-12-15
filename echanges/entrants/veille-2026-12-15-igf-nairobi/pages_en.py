"""Ajoute à traduction/memoire-en.json les traductions des textes du 15/12/2026 (IGF 2026, Nairobi), puis pose dans les pages anglaises
des 14 scénarios les mêmes ajouts que dans les pages françaises, aux mêmes endroits. Idempotent. Remplace ici langues_en.py, qui,
lancé hors de la chaîne d'export de CAP, réécrit les liens de toutes les pages.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-15-igf-nairobi/pages_en.py"""
import csv, html, importlib.util, json, os, re
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', ICI + '/integrer_igf.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

EN = {
    g.S_AGENTS: ("2026-12-15 · Measured (OECD, OpenRouter data): in 2026, about three quarters of the requests developers route through OpenRouter "
                 "are agent tasks. The organisations interviewed by the OECD and GPAI move in stages: “human-led, agent-operated”, "
                 "with a human always placed between the agent and the client. — OECD, IGF 2026, session OF #40 (15/12/2026)"),
    g.C_AGENTS: ("2026-12-15 · Limits: OpenRouter only covers developers who use this router, not all uses; the share is read from a chart "
                 "commented orally (“more than 70%… three quarters”). — IGF 2026, OF #40 (15/12/2026)"),
    g.S_OBS: ("2026-12-15 · Partnership on AI studied the most widely used agent monitoring frameworks and found six fundamental gaps: an agent has no persistent identity, "
              "so its actions cannot be checked against its permissions; human oversight (which approval, how long it took, permission widened or narrowed) "
              "is almost never recorded. — Partnership on AI, IGF 2026, OF #40 (15/12/2026)"),
    g.S_SECU: ("2026-12-15 · IGF plenary on advanced AI and security: an industry speaker reports “sandbox breakouts in evaluations” and speaks of "
               "“a new class of operational risk”; the United Kingdom supports the Norway–Finland call for control of frontier models; "
               "Japan calls for confidential incident reporting. — IGF 2026, High-level Dialogue 3 (15/12/2026)"),
    g.C_SECU: ("2026-12-15 · Counterpoint: Meta, on the same panel, considers incidents few compared with the number of agents in service, tied to the permissions they are given, "
               "and rejects “zero trust” in agents. — IGF 2026, High-level Dialogue 3 (15/12/2026)"),
    g.S_MS: ("2026-12-14 · Microsoft, at the IGF opening: “AI is moving faster than the speed of safety”; over the past year, “AI really has begun to evade human control”, "
             "with powerful models acting in ways not consistent with human intention. He proposes, among other things, a “Know Your Customer” model for the most powerful models. "
             "— Microsoft (Jeff Bullwinkel), IGF 2026, opening dialogue (14/12/2026)"),
    g.S_CODE: ("2026-12-15 · Testimony, not measured: a multi-agent systems researcher who teaches at university sees “entire teams of software engineers "
               "slowly being replaced by agentic AI” and wonders about the future of the profession if 90% of the work goes to agents. — IGF 2026, OF #40 (15/12/2026)"),
    g.S_GOUV: ("2026-12-15 · The UN Secretary-General calls for “a multilateral AI risk management framework”, with independent oversight and real representation "
               "of developing countries. 2027 calendar: scientific panel report and Global Dialogue on AI Governance in New York in May, review of the Global Digital "
               "Compact at the General Assembly. — UN, IGF 2026, opening ceremony and coordination session (15/12/2026)"),
    g.S_FONDS: ("2026-12-15 · Proposed answer to the divide: a Global Fund for AI, with a 3 billion dollar target over two to four years, for skills, data "
                "and computing in the least developed countries; 1.5 million GPU hours already provided to African innovators through partnerships (Microsoft, AWS, Cineca). "
                "— UN, IGF 2026, opening ceremony and coordination session (15/12/2026)"),
    g.C_FONDS: "2026-12-15 · Limits: the fund is still a proposal of the Secretary-General, not yet financed; no effect measured. — IGF 2026 (15/12/2026)",
    g.S_ASSUR: ("2026-12-15 · On the job-creation side: the United Kingdom estimates that its “AI assurance” market (auditing, testing and checking systems) already reaches "
                "a billion pounds; UNDP is launching a jobs accelerator for this profession. — UNDP, IGF 2026, OF #60 (15/12/2026)"),
    g.C_ASSUR: "2026-12-15 · Limits: British estimate quoted orally, without the source report; no number of jobs given. — IGF 2026, OF #60 (15/12/2026)",
    g.S_TERRAIN: ("2026-12-15 · Kenya and Gabon, uses in service: in Makueni, motorcycle-taxi riders (250,000 in Kenya) assisted by a WhatsApp agent in the local "
                  "language triage emergencies of pregnant women; in Gabon, shopkeepers keep their books by voice and access microloans "
                  "of 50 to 100 dollars. — IGF 2026, OF #40 (15/12/2026)"),
    g.C_TERRAIN: "2026-12-15 · Limits: examples presented by a promoter of these projects, with no published measure of effect. — IGF 2026, OF #40 (15/12/2026)",
    g.S_ELEC: ("2026-12-15 · Brazil: since March 2026, a resolution of the Superior Electoral Court forbids chatbots to rank or suggest candidates or to recommend "
               "a vote, even on request. InternetLab study during the October elections: texts “to circulate” requested by the user are the weak point, "
               "and chatbot behaviour changes within weeks without notice, hence repeated audits. — InternetLab, IGF 2026, WS #298 (15/12/2026)"),
    g.S_CONF: ("2026-12-14 · Germany, figure quoted: only 43% of adult Internet users still trust most news, the lowest since 2015. "
               "— German speaker, IGF 2026, OF #27 (14/12/2026)"),
    g.C_CONF: "2026-12-14 · Limits: figure quoted in session without its source; it concerns trust in news in general, not AI. — IGF 2026, OF #27 (14/12/2026)",
    g.S_SEARCH: ("2026-12-15 · Brazil: simulation of the 20 most frequent searches with search agents; most model combinations look "
                 "at .com websites rather than .com.br, even for queries in Portuguese. Publishers lose the readership that classic search brought them. "
                 "— Ceweb.br and IBM, IGF 2026, WS #398 (15/12/2026)"),
    g.S_LAB: ("2026-12-14 · Kenya, data work: after annotators denounced their conditions, Meta pulled its contract from Sama two weeks later "
              "and 1,108 workers lost their jobs, according to a speaker; annotators say tasks were reframed as “trainings” "
              "so as not to pay for them. — Testimonies, IGF 2026, LT #54 (14/12/2026)"),
    g.S_TEL: ("2026-12-14 · Pakistan: a small model, trained and fine-tuned, runs on a 2020 phone worth 50 dollars and replaces six online AI services that cost "
              "about 2 dollars per run, to support teachers even without a connection. — IGF 2026, D0 #7 (14/12/2026)"),
    g.C_TEL: "2026-12-14 · Limits: prototype presented by its author; quality not publicly evaluated. — IGF 2026, D0 #7 (14/12/2026)",
}

did = g.ids_documents()
liens = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(g.R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
noeuds = lambda b: re.findall(r'>([^<>]+)<', b)
for sid, aj in g.AJOUTS.items():
    for u in aj['sources']:
        d = did[u]; l = liens[(d, sid)]
        for a, b in zip(noeuds(g.bloc_source(u, sid, d, l, False)), noeuds(g.bloc_source(u, sid, d, l, True))):
            EN[html.unescape(a)] = html.unescape(b)

M = g.R + 'traduction/memoire-en.json'
mem = json.load(open(M, encoding='utf-8'))
neuf = {k: v for k, v in EN.items() if mem['fr_en'].get(k) != v}
if neuf:
    mem['fr_en'].update(neuf)
    json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('traductions ajoutées :', len(neuf))
faites = [sid for sid in g.AJOUTS if g.poser(g.R + 'dist/en/scenarios/' + sid.lower() + '.html', sid, True, lambda s: EN[s])]
assert all(k in mem['fr_en'] for k in EN)
print('pages EN :', faites)
