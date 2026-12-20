"""20/12/2026 : captures Reddit partagées par Clément (graphique AECI « 2,2× au-dessus de la tendance », Intelligence Index v5.1
d'Artificial Analysis, benchmark bancaire suisse de Turiq sur Mistral 5 Flash, GPT-Live-1.2 d'OpenAI). Les sources citées sont les
documents primaires, pas les captures. Contrebalancé par l'estimation indépendante de METR (1,9× et non 2,2×) et par les limites que
chaque auteur donne lui-même. Passages contrôlés mot pour mot, empreintes dans CONTROLE.json.
Réutilise la mécanique de veille-2026-12-13-aeci-300 (verser) et de veille-2026-12-12-gout-recherche (relier, completer_pages). Idempotent.
Aucune probabilité, aucun rang ni verdict modifié (assertion).
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-20-captures-reddit/integrer_captures.py --dossier <textes> [--ecrire]
  <textes> : anthropic.txt, metr.txt, aa.txt, turiq.txt, openai.txt (texte extrait des pages).
Puis : python3 -I echanges/entrants/veille-2026-12-20-captures-reddit/pages_en.py
"""
import argparse, importlib.util, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-20'
UA = 'https://www.anthropic.com/institute/scaling-agents'
UM = 'https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/'
UI = 'https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1'
UT = 'https://www.turiq.ch/bench/mistral-5-flash'
UO = 'https://openai.com/index/introducing-gpt-live-1-2/'

DOCS = [
    dict(fichier='anthropic.txt', url=UA, titre='Evidence from scaling agents at Anthropic', auteurs='The Anthropic Institute',
         institutions='Anthropic', date_publication='2026-12-15', type="rapport d'un laboratoire d'IA sur ses propres données (non relu par des pairs)",
         langue='anglais', perimetre_geographique='mondial (Anthropic)',
         methodologie=("Données internes d'Anthropic (effectifs, heures d'agents, messagerie interne, environ 20 000 sessions d'agents "
                       "échantillonnées par mois, de mars à octobre 2026) et indice AECI de 21 modèles Claude, dont des modèles internes ; "
                       "14 tests contrôlés pour mesurer l'apport d'agents supplémentaires dans une équipe."),
         conclusions=("[mesuré par le laboratoire] Environ 43 000 agents au travail en même temps en octobre 2026 pour environ 5 300 salariés ; "
                      "heures d'agents multipliées par 500 depuis l'automne 2025, effectifs restés sur leur tendance ; Claude a mené 26 % de la "
                      "R&D en IA en août contre moins de 1 % en février ; indice AECI 2,2 fois au-dessus de sa tendance 2024-2025. "
                      "[mesuré, tests contrôlés] Doubler une équipe d'agents ne double pas la vitesse : facteur d'échelle de 0,38 à 0,91 selon la tâche."),
         limites=("Le laboratoire dit lui-même qu'il est difficile de prouver la part des agents dans l'accélération ; le volume de messages "
                  "et de code surestime presque certainement le gain ; une partie du travail des agents est contre-productive (exemple : "
                  "61 435 demandes d'autorisation en un jour) ; indice construit par le laboratoire, modèles internes non vérifiables de l'extérieur."),
         acteurs='ACT-LAB-ANTHROPIC', statut='acquis (page entière lue)',
         quanti=[dict(grandeur="Agents au travail en même temps sur la principale plateforme interne d'Anthropic (pour environ 5 300 salariés)",
                      valeur='43 000', unite='agents', territoire='mondial (Anthropic)', periode='octobre 2026', nature='mesuré (données du laboratoire)',
                      passage='our most-used internal agent platform had about 43,000 agents running at any one time, compared with about 5,300 employees'),
                 dict(grandeur="Part de la R&D en IA d'Anthropic menée par Claude", valeur='26 (moins de 1 en février)', unite='%',
                      territoire='mondial (Anthropic)', periode='août 2026', nature='mesuré (données du laboratoire)',
                      passage='In August, Claude led 26% of our AI R&D, up from under 1% in February'),
                 dict(grandeur="Facteur d'échelle d'une équipe d'agents (1 = deux fois plus d'agents, deux fois plus vite), sur 14 tests internes",
                      valeur='0,38 à 0,91', unite='facteur', territoire='mondial (Anthropic)', periode='2026', nature='mesuré (tests contrôlés du laboratoire)',
                      passage='Across 14 internal tests, the team scaling factor varied widely by task, from 0.38 to 0.91')],
         passages=['On the AECI, Claude has improved more than twice as quickly since late 2025 as in the years before',
                   'The AECI trend is fitted from January 2024 to October 2025',
                   'it is hard to prove how far agents are responsible for this acceleration',
                   'Some agent work can be self-defeating',
                   'the volume of messages and new code almost certainly overstates how much more productive agents are'],
         scenarios=[('SC-005', 'renforce', "Le laboratoire mesure une IA qui mène déjà 26 % de sa propre R&D et un indice de capacités 2,2 fois au-dessus de sa tendance."),
                    ('SC-008', 'renforce', "Des dizaines de milliers d'agents travaillent en équipes chez Anthropic, plus nombreux que les salariés ; gain réel mais décroissant par agent ajouté.")]),
    dict(fichier='metr.txt', url=UM, titre='Independent Assessment of AI R&D Acceleration at Anthropic in October 2026', auteurs='METR',
         institutions='METR (Model Evaluation and Threat Research)', date_publication='2026-11-05',
         type="évaluation indépendante d'un laboratoire par un organisme tiers", langue='anglais', perimetre_geographique='mondial (Anthropic)',
         methodologie="Réestimation de la rupture de tendance de l'indice AECI d'Anthropic, modèles internes compris, avec intervalle de confiance et variantes (instantanés, évaluations, régularisation).",
         conclusions=("[estimation indépendante] Accélération de 1,9 fois depuis octobre 2025 (intervalle de confiance à 95 % : 1,5 à 2,8) ; "
                      "1,9 à 2,2 selon les variantes ; environ deux ans de progrès habituel en un an."),
         limites="Repose sur l'indice et les données d'Anthropic ; l'auteur juge possible un surapprentissage aux évaluations ou un artefact de la méthode AECI.",
         acteurs='ACT-LAB-ANTHROPIC', statut='acquis (page entière lue)',
         quanti=[dict(grandeur="Accélération de l'indice AECI d'Anthropic depuis octobre 2025, estimation indépendante",
                      valeur='1,9 (1,5 à 2,8)', unite='fois le rythme antérieur', territoire='mondial (Anthropic)', periode='octobre 2025 - octobre 2026',
                      nature='estimé (organisme indépendant)',
                      passage='have been growing at an estimated 1.9x the pre-October 2025 rate [95% confidence interval: 1.5–2.8x]')],
         passages=['could be explained by overfitting to the benchmark distribution or otherwise be an artifact of the AECI methodology',
                   'We include data from Anthropic internal-only models.'],
         scenarios=[('SC-005', 'nuance', "Un évaluateur indépendant confirme l'accélération mais l'estime à 1,9 fois, et n'exclut pas un artefact de l'indice.")]),
    dict(fichier='aa.txt', url=UI, titre='Announcing Artificial Analysis Intelligence Index v5.1', auteurs='Artificial Analysis',
         institutions='Artificial Analysis', date_publication='2026-12-18', type="classement indépendant de modèles d'IA (évaluations rejouées par l'auteur)",
         langue='anglais', perimetre_geographique='mondial',
         methodologie="Indice composé de 9 évaluations (agents, code, terminal, physique, documents, connaissances) ; coût moyen par tâche mesuré.",
         conclusions=("[mesuré] Claude Fable 5.2 (62) devance de peu GPT-6.3 Astra (61), puis Gemini 4 Neon (59) ; à score presque égal, "
                      "coût par tâche de 32,63 $ contre 8,06 $ ; meilleur modèle à poids ouverts (Kimi K3.1 Pro, 43) à 19 points du premier ; "
                      "Mistral 5 Flash à 37."),
         limites="Scores de la v5.1 non comparables à ceux de la v5.0.2 (environ 3 points de moins en moyenne) ; choix des évaluations par l'auteur.",
         acteurs='ACT-LAB-ANTHROPIC | ACT-LAB-OPENAI | ACT-LAB-GDM | ACT-ENT-MISTRAL', statut='acquis (article entier lu)',
         quanti=[dict(grandeur="Écart entre le meilleur modèle à poids ouverts et le premier de l'Intelligence Index v5.1",
                      valeur='19', unite='points', territoire='mondial', periode='décembre 2026', nature='mesuré (classement indépendant)',
                      passage='remains the top open weights model at 43, 19 points behind the leader')],
         passages=['Claude Fable 5.2 (max, 62) edges out GPT-6.3 Astra (max, 61)',
                   'Claude Fable 5.2 (max) averages $32.63 per Intelligence Index task vs. $8.06 for GPT-6.3 Astra (max)',
                   'Mistral 5 Flash (max, 37)'],
         scenarios=[('SC-007', 'documente', "Au sommet, deux modèles presque à égalité coûtent 32,63 $ et 8,06 $ par tâche : la même intelligence à des prix très différents."),
                    ('SC-027', 'nuance', "Le meilleur modèle à poids ouverts reste à 19 points du premier sur ce classement général.")]),
    dict(fichier='turiq.txt', url=UT, titre='Mistral 5 Flash: an open European model at the US frontier', auteurs='Boris Kantor',
         institutions='Turiq AG (Zurich)', date_publication='2026-12-18',
         type="banc d'essai publié par un éditeur de logiciels pour la finance (résultats de l'éditeur, non vérifiés par un tiers)", langue='anglais',
         perimetre_geographique='Suisse (banque privée)',
         methodologie=("18 cas de banque privée (lettres clients, revues KYC, recherche dans environ 200 documents) en allemand, français, "
                       "italien et anglais, chaque cas joué une fois dans l'outil de l'éditeur et une fois sur le modèle seul ; un seul juge (GPT-6.2 Sol)."),
         conclusions=("[mesuré par l'éditeur] Mistral 5 Flash (poids ouverts, européen) obtient 83 : au niveau de Claude Fable 5.2 (82) et "
                      "près de GPT-6.3 (85), pour 0,04 $ par cas contre 0,45 $ et 3,04 $. Sur le modèle seul, Fable 5.2 mène 86 à 83. "
                      "Aucun modèle n'est prêt à travailler sans relecture."),
         limites=("18 cas, un passage, un juge : quelques points d'écart valent égalité ; modèles et prix en préversion ; l'outil de l'éditeur "
                  "aide davantage les petits modèles ; ni travail autonome long, ni code, ni raisonnement difficile testés ; aucun hébergeur suisse "
                  "ne propose encore ce modèle."),
         acteurs='ACT-ENT-MISTRAL', statut='acquis (page entière lue)',
         quanti=[dict(grandeur="Coût par cas de Mistral 5 Flash sur le banc bancaire de Turiq (GPT-6.3 : 0,45 $ ; Claude Fable 5.2 : 3,04 $)",
                      valeur='0,04', unite='$ par cas', territoire='Suisse', periode='décembre 2026', nature="mesuré par l'éditeur (prix de préversion)",
                      passage="A tenth of GPT-6.3 ($0.45) and about a seventieth of Claude Fable 5.2 ($3.04), at list prices")],
         passages=['On the work of a Swiss private bank it scores 83: level with Claude Fable 5.2 and close behind GPT-6.3',
                   'On the bare model, without Turiq, Claude Fable 5.2 leads Mistral 5 Flash by 86 to 83',
                   'It is not yet ready to work without review, and neither is any other model',
                   'no Swiss company hosts Mistral 5 Flash yet',
                   'Eighteen cases, one run each, one judge. Read differences of a few points as a tie.'],
         scenarios=[('SC-027', 'renforce', "Sur du travail bancaire courant, un modèle européen à poids ouverts égale les meilleurs modèles fermés américains, pour un coût bien moindre (mesure d'un éditeur, 18 cas)."),
                    ('SC-007', 'renforce', "Même qualité mesurée pour 0,04 $ par cas contre 0,45 $ à 3,04 $ : le prix de l'intelligence courante s'effondre."),
                    ('SC-066', 'documente', "Pour ce travail, la souveraineté ne dépend plus du modèle mais de l'hébergement : aucun hébergeur suisse ne le propose encore.")]),
    dict(fichier='openai.txt', url=UO, titre='Introducing GPT-Live-1.2 with full-duplex video', auteurs='OpenAI', institutions='OpenAI',
         date_publication='2026-12-18', type="annonce de produit d'un laboratoire d'IA", langue='anglais', perimetre_geographique='mondial',
         methodologie="Annonce produit ; évaluations de sécurité résumées, détail dans la fiche système.",
         conclusions=("[annoncé] ChatGPT écoute, parle et voit en même temps (vidéo en direct, partage d'écran) et peut intervenir de lui-même "
                      "quand il le juge utile ; modèle vocal par défaut pour les abonnés payants, disponible dans l'API."),
         limites="Annonce du fournisseur ; disponibilité par pays non précisée ; vidéo réservée aux offres payantes.",
         acteurs='ACT-LAB-OPENAI', statut='acquis (page entière lue)', quanti=[],
         passages=['GPT‑Live‑1.2 extends this architecture to live video — enabling the model to listen, speak, and see all at once',
                   'so it can proactively chime in when it makes sense'],
         scenarios=[('SC-008', 'documente', "L'assistant ne fait plus seulement répondre : il voit en continu et décide de lui-même quand intervenir.")]),
]

SA = "The Anthropic Institute, Evidence from scaling agents at Anthropic (15/12/2026)"
S5 = ("2026-12-20 · Mesuré par le laboratoire : en août 2026, Claude a mené 26 % de la R&D en IA d'Anthropic, contre moins de 1 % en février ; "
      "l'indice de capacités AECI progresse 2,2 fois plus vite que sa tendance 2024-2025, alors que les effectifs sont restés sur leur tendance. — " + SA)
S8 = ("2026-12-20 · Mesuré par le laboratoire : en octobre 2026, environ 43 000 agents travaillaient en même temps chez Anthropic, pour environ "
      "5 300 salariés ; trois sur quatre en équipes de 10 ou plus. Doubler une équipe d'agents ne double pas la vitesse (facteur de 0,38 à 0,91 "
      "selon la tâche, sur 14 tests). — " + SA)
S8B = ("2026-12-20 · ChatGPT écoute, parle et voit en même temps (vidéo en direct) et peut intervenir de lui-même quand il le juge utile ; "
       "modèle vocal par défaut des offres payantes depuis le 18/12/2026. — OpenAI, GPT-Live-1.2 (18/12/2026)")
S7 = ("2026-12-20 · Mesure d'un éditeur suisse sur 18 cas de banque privée : Mistral 5 Flash (poids ouverts) obtient 83, au niveau de Claude "
      "Fable 5.2 (82) et près de GPT-6.3 (85), pour 0,04 $ par cas contre 0,45 $ et 3,04 $. — Turiq, Boris Kantor (18/12/2026)")
S7B = ("2026-12-20 · Au sommet de l'Intelligence Index v5.1, Claude Fable 5.2 (62) et GPT-6.3 Astra (61) sont presque à égalité, mais coûtent "
       "32,63 $ et 8,06 $ par tâche. — Artificial Analysis (18/12/2026)")
S27 = ("2026-12-20 · Sur le travail courant d'une banque privée suisse (18 cas, 4 langues), le modèle européen à poids ouverts Mistral 5 Flash "
       "égale les meilleurs modèles fermés américains (83 contre 82 et 85), pour une fraction du coût. — Turiq, Boris Kantor (18/12/2026)")
S66 = ("2026-12-20 · Selon un éditeur suisse, pour le travail bancaire courant, la souveraineté n'est plus une question de modèle mais "
       "d'hébergement : un modèle européen à poids ouverts atteint le niveau américain, mais aucun hébergeur suisse ne le propose encore. — Turiq (18/12/2026)")
CA = ("2026-12-20 · Limites données par Anthropic : difficile de prouver la part des agents dans l'accélération ; le volume de messages et de "
      "code surestime presque certainement le gain ; une partie du travail des agents est contre-productive (une équipe a demandé 61 435 "
      "autorisations en un jour). — " + SA)
CM = ("2026-12-20 · Estimation indépendante : l'indice AECI d'Anthropic accélère de 1,9 fois (intervalle de 1,5 à 2,8), et non 2,2 ; "
      "l'évaluateur n'exclut pas un surapprentissage aux évaluations ou un artefact de la méthode. — METR (05/11/2026)")
CT = ("2026-12-20 · Limites du banc Turiq : 18 cas, un passage, un seul juge ; sur le modèle seul, Claude Fable 5.2 mène 86 à 83 ; ni travail "
      "autonome long, ni code, ni raisonnement difficile testés ; aucun modèle n'est prêt à travailler sans relecture. — Turiq (18/12/2026)")
CI = ("2026-12-20 · Sur un classement général de 9 évaluations, le meilleur modèle à poids ouverts (Kimi K3.1 Pro, 43) reste à 19 points du "
      "premier, et Mistral 5 Flash obtient 37. — Artificial Analysis, Intelligence Index v5.1 (18/12/2026)")

src = lambda u, a, t, d, n: {'url': u, 'author': a, 'title': t, 'date': d, 'reading': 'primaire', 'consulted': DATE, 'note': n}
RA = src(UA, 'The Anthropic Institute', 'Evidence from scaling agents at Anthropic', '2026-12-15', 'Lu en entier. Données du laboratoire sur lui-même.')
RM = src(UM, 'METR', 'Independent Assessment of AI R&D Acceleration at Anthropic in October 2026', '2026-11-05', 'Lu en entier.')
RI = src(UI, 'Artificial Analysis', 'Announcing Artificial Analysis Intelligence Index v5.1', '2026-12-18', 'Lu en entier.')
RT = src(UT, 'Boris Kantor (Turiq)', 'Mistral 5 Flash: an open European model at the US frontier', '2026-12-18', "Lu en entier. Résultats de l'éditeur, 18 cas.")
RO = src(UO, 'OpenAI', 'Introducing GPT-Live-1.2 with full-duplex video', '2026-12-18', 'Lu en entier. Annonce du fournisseur.')

AJOUTS = {
    'SC-005': {'signals': [S5], 'counterevidence': [CA, CM], 'sources': [RA, RM]},
    'SC-008': {'signals': [S8, S8B], 'counterevidence': [CA], 'sources': [RA, RO]},
    'SC-007': {'signals': [S7, S7B], 'counterevidence': [CT], 'sources': [RT, RI]},
    'SC-027': {'signals': [S27], 'counterevidence': [CT, CI], 'sources': [RT, RI]},
    'SC-066': {'signals': [S66], 'counterevidence': [CT], 'sources': [RT]},
}
v.DATE = g.DATE = DATE
v.DOCS = DOCS
g.DATE_LONG = ('20 décembre 2026', '20 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-20'
g.PAR = "Claude (Anthropic), captures partagées par Clément le 20/12/2026, sources primaires vérifiées, par PR"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (captures du 20/12 vérifiées en source primaire)'
g.RESUME = ("SC-005, SC-007, SC-008, SC-027, SC-066 : agents chez Anthropic (43 000 agents, 26 % de la R&D, AECI 2,2× la tendance ; METR : 1,9×), "
            "Intelligence Index v5.1, Mistral 5 Flash au niveau des modèles fermés sur un banc bancaire suisse (éditeur, 18 cas), GPT-Live-1.2. "
            "Aucune probabilité changée.")
g.OBJET = ("Captures du 20/12 vérifiées en source primaire : Anthropic (agents et AECI), METR (contre-estimation), Artificial Analysis v5.1, "
           "Turiq (Mistral 5 Flash), OpenAI (GPT-Live-1.2).")

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.ICI = ICI
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
