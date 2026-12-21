"""Lot 4, famille « Entreprises, agents et concurrence » : SC-021 à SC-030. Jugements de Claude, révisables. FR et EN."""

S = {}


def s(sid, H, ev, ev_en, why, why_en, up, up_en, down, down_en, who, who_en, L):
    S[sid] = dict(H=H, event=ev, event_en=ev_en, why=why, why_en=why_en, up=up, up_en=up_en, down=down, down_en=down_en, who=who, who_en=who_en, L=L)


s('SC-021', [('2028-12-31', .35), ('2030-12-31', .60)],
  "D'ici la date indiquée, au moins deux des cinq plus grands éditeurs de logiciels de gestion (SAP, Salesforce, Oracle, Microsoft, Workday) tirent plus de la moitié de leurs nouvelles ventes d'agents facturés à l'usage ou au résultat plutôt que de licences par utilisateur.",
  "By the date shown, at least two of the five largest business software vendors (SAP, Salesforce, Oracle, Microsoft, Workday) make more than half of their new sales from agents billed by use or outcome rather than per-user licences.",
  "Pourquoi ces chiffres : la logique métier migre déjà vers les agents (les trois quarts des requêtes passées par OpenRouter en 2026 viennent d'usages agentiques selon l'OCDE) et les éditeurs changent leurs offres ; mais les bascules de modèle économique prennent plusieurs cycles de contrats.",
  "Why these figures: business logic is already moving to agents (three quarters of requests routed through OpenRouter in 2026 come from agentic use, per the OECD) and vendors are changing their offers; but business model shifts take several contract cycles.",
  "Ce qui ferait monter : des agents fiables sur des processus complets (SC-008) ; des clients qui refusent de payer des licences inutilisées.",
  "What would raise them: agents reliable on complete processes (SC-008); customers refusing to pay for unused licences.",
  "Ce qui ferait baisser : des incidents d'agents en production ; des contrats pluriannuels qui figent les prix.",
  "What would lower them: agent incidents in production; multi-year contracts freezing prices.",
  "Qui peut agir : les directions des systèmes d'information (renégocier, garder la main sur les données), les éditeurs, les acheteurs publics, les autorités de la concurrence.",
  "Who can act: IT departments (renegotiate, keep control of data), vendors, public buyers, competition authorities.",
  ['SC-111', 'SC-008', 'SC-024', 'SC-122'])

s('SC-022', [('2028-12-31', .15), ('2030-12-31', .30)],
  "D'ici la date indiquée, une entreprise comptant au plus trois personnes (fondateurs compris) atteint une valorisation d'au moins un milliard de dollars lors d'une levée ou d'un rachat publics.",
  "By the date shown, a company with at most three people (founders included) reaches a valuation of at least one billion dollars in a public funding round or acquisition.",
  "Pourquoi ces chiffres : des équipes minuscules atteignent déjà de gros revenus avec l'IA et des dirigeants parient sur ce cap ; mais une valorisation d'un milliard demande aussi des clients, de la confiance et souvent du personnel pour vendre et servir.",
  "Why these figures: tiny teams already reach large revenues with AI and leaders are betting on this milestone; but a billion-dollar valuation also needs customers, trust and often staff to sell and serve.",
  "Ce qui ferait monter : des agents qui assurent la vente et le support ; des investisseurs prêts à financer des équipes minuscules.",
  "What would raise them: agents handling sales and support; investors willing to fund tiny teams.",
  "Ce qui ferait baisser : des produits faciles à copier quand tout le monde a les mêmes agents.",
  "What would lower them: products easy to copy when everyone has the same agents.",
  "Qui peut agir : les créateurs d'entreprise, les investisseurs, les États (droit des sociétés, fiscalité des très petites structures), les plateformes d'agents.",
  "Who can act: founders, investors, governments (company law, taxation of very small firms), agent platforms.",
  ['SC-021', 'SC-024', 'SC-016', 'SC-109'])

s('SC-023', [('2028-12-31', .25), ('2030-12-31', .45)],
  "D'ici la date indiquée, une entreprise d'au moins 10 000 salariés annonce publiquement que des agents d'IA assurent l'affectation des tâches et le suivi de la performance d'au moins 1 000 salariés, avec un humain seulement en recours.",
  "By the date shown, a company with at least 10,000 employees publicly announces that AI agents handle task allocation and performance tracking for at least 1,000 employees, with a human only as a fallback.",
  "Pourquoi ces chiffres : la gestion algorithmique existe déjà (livraison, entrepôts, VTC) et des employeurs délèguent l'entretien d'embauche à un avatar ; l'étendre aux cols blancs bute sur le droit du travail (consultation, transparence) et sur la défiance (SC-138).",
  "Why these figures: algorithmic management already exists (delivery, warehouses, ride-hailing) and employers delegate job interviews to an avatar; extending it to white-collar work runs into labour law (consultation, transparency) and distrust (SC-138).",
  "Ce qui ferait monter : des agents qui coordonnent d'autres agents (SC-024) ; une pression forte sur les coûts.",
  "What would raise them: agents coordinating other agents (SC-024); strong cost pressure.",
  "Ce qui ferait baisser : des décisions de justice ou d'inspection du travail contre la gestion algorithmique ; la directive européenne sur le travail de plateforme.",
  "What would lower them: court or labour inspection decisions against algorithmic management; the EU platform work directive.",
  "Qui peut agir : les représentants du personnel (consultation, art. L2312-8 en France), l'inspection du travail, les directions, les juges.",
  "Who can act: staff representatives (consultation, art. L2312-8 in France), labour inspectorates, management, courts.",
  ['SC-024', 'SC-137', 'SC-141', 'SC-130'])

s('SC-024', [('2028-12-31', .30), ('2030-12-31', .50)],
  "D'ici la date indiquée, un protocole d'échange entre agents de fournisseurs différents (type MCP ou A2A) est utilisé en production par au moins la moitié des 500 plus grandes entreprises mondiales, selon une enquête indépendante.",
  "By the date shown, a protocol for exchanges between agents from different vendors (MCP or A2A type) is used in production by at least half of the world's 500 largest companies, according to an independent survey.",
  "Pourquoi ces chiffres : les protocoles d'agents se sont imposés très vite chez les développeurs en 2025-2026 ; le passage en production dans les grands groupes demande sécurité, responsabilité et habitudes nouvelles.",
  "Why these figures: agent protocols spread very fast among developers in 2025-2026; moving to production in large groups requires security, liability and new habits.",
  "Ce qui ferait monter : des normes ouvertes stables ; des gains mesurés sur les achats ou la logistique (SC-110).",
  "What would raise them: stable open standards; measured gains in purchasing or logistics (SC-110).",
  "Ce qui ferait baisser : des incidents de sécurité entre agents ; des écosystèmes fermés par éditeur.",
  "What would lower them: security incidents between agents; closed vendor ecosystems.",
  "Qui peut agir : les organismes de normalisation, les grands éditeurs, les directions informatiques et de la sécurité, les autorités de la concurrence (interopérabilité).",
  "Who can act: standards bodies, large vendors, IT and security departments, competition authorities (interoperability).",
  ['SC-021', 'SC-029', 'SC-110', 'SC-008'])

s('SC-025', [('2030-12-31', .05), ('2035-12-31', .10)],
  "D'ici la date indiquée, une organisation gouvernée par un registre distribué (DAO) figure parmi les 500 plus grandes entreprises mondiales par le chiffre d'affaires, ou gère au moins 100 milliards de dollars d'actifs réels.",
  "By the date shown, an organisation governed by a distributed ledger (DAO) ranks among the world's 500 largest companies by revenue, or manages at least 100 billion dollars of real assets.",
  "Pourquoi ces chiffres : la promesse de décentralisation de la chaîne de blocs a surtout produit des actifs financiers, pas des entreprises décentralisées ; l'IA peut la relancer (agents qui contractent entre eux) sans que la forme juridique ait mûri.",
  "Why these figures: blockchain's promise of decentralisation has mostly produced financial assets, not decentralised firms; AI could revive it (agents contracting with each other) without the legal form having matured.",
  "Ce qui ferait monter : un statut juridique clair des organisations décentralisées ; des agents qui paient et contractent seuls.",
  "What would raise them: a clear legal status for decentralised organisations; agents paying and contracting on their own.",
  "Ce qui ferait baisser : des fraudes ; une régulation financière plus stricte.",
  "What would lower them: fraud; stricter financial regulation.",
  "Qui peut agir : les législateurs (statut juridique), les régulateurs financiers, les développeurs de protocoles, les entreprises.",
  "Who can act: legislators (legal status), financial regulators, protocol developers, companies.",
  ['SC-024', 'SC-029', 'SC-079', 'SC-091'])

s('SC-026', [('2027-12-31', .80), ('2028-12-31', .75)],
  "Jusqu'à la date indiquée, Epoch AI (ou un organisme équivalent) continue de mesurer qu'un modèle ouvert qui tourne sur une carte graphique grand public atteint le niveau de pointe d'il y a au plus douze mois.",
  "Up to the date shown, Epoch AI (or an equivalent body) keeps measuring that an open model running on a consumer graphics card reaches the frontier level of at most twelve months earlier.",
  "Pourquoi ces chiffres : l'écart mesuré est de 6 à 12 mois et les petits modèles s'améliorent vite (distillation, mémoire réduite) ; le risque est que la pointe accélère (SC-005) ou que les meilleurs modèles ouverts cessent d'être publiés.",
  "Why these figures: the measured gap is 6 to 12 months and small models are improving fast (distillation, reduced memory); the risk is the frontier accelerating (SC-005) or the best open models no longer being released.",
  "Ce qui ferait monter : de nouvelles puces grand public avec plus de mémoire ; une concurrence vive des modèles ouverts chinois et européens.",
  "What would raise them: new consumer chips with more memory; strong competition from Chinese and European open models.",
  "Ce qui ferait baisser : des restrictions à la publication des poids ; un saut de la pointe.",
  "What would lower them: restrictions on releasing weights; a frontier jump.",
  "Qui peut agir : les éditeurs de modèles ouverts, les fabricants de puces, les États (règles sur les poids ouverts), les entreprises (traiter les données sensibles en local).",
  "Who can act: open model publishers, chip makers, governments (rules on open weights), companies (process sensitive data locally).",
  ['SC-027', 'SC-007', 'SC-030', 'SC-066'])

s('SC-027', [('2028-12-31', .70), ('2030-12-31', .60)],
  "Jusqu'à la date indiquée, au moins un modèle à poids ouverts figure dans les cinq premiers d'un classement indépendant (Epoch, LMArena ou équivalent) ou à moins de six mois du meilleur modèle fermé.",
  "Up to the date shown, at least one open-weight model ranks in the top five of an independent ranking (Epoch, LMArena or equivalent) or within six months of the best closed model.",
  "Pourquoi ces chiffres : en 2026 les modèles ouverts restent compétitifs et beaucoup moins chers (prix effectif par million de jetons très inférieur sur OpenRouter ; Mistral 5 Flash égale un modèle fermé sur le travail courant d'une banque suisse) ; le risque vient de restrictions publiques ou d'un écart de calcul qui se creuse.",
  "Why these figures: in 2026 open models remain competitive and much cheaper (far lower effective price per million tokens on OpenRouter; Mistral 5 Flash matches a closed model on a Swiss private bank's routine work); the risk comes from public restrictions or a widening compute gap.",
  "Ce qui ferait monter : des États qui financent des modèles ouverts souverains ; des entreprises qui exigent de garder leurs données.",
  "What would raise them: governments funding sovereign open models; companies demanding to keep their data.",
  "Ce qui ferait baisser : une interdiction de publier des poids au-delà d'un seuil ; un incident grave attribué à un modèle ouvert.",
  "What would lower them: a ban on releasing weights beyond a threshold; a serious incident attributed to an open model.",
  "Qui peut agir : les éditeurs (Mistral, DeepSeek, Qwen, Meta…), les États et l'Union européenne (financement, règles), les entreprises clientes, les chercheurs.",
  "Who can act: publishers (Mistral, DeepSeek, Qwen, Meta…), governments and the EU (funding, rules), client companies, researchers.",
  ['SC-026', 'SC-007', 'SC-066', 'SC-016'])

s('SC-028', [('2035-12-31', .05), ('2050-12-31', .15)],
  "D'ici la date indiquée, dans au moins un grand pays de l'OCDE, la part des biens et services gratuits ou quasi gratuits (coût marginal proche de zéro) dans la consommation des ménages dépasse 25 %, selon une mesure officielle.",
  "By the date shown, in at least one large OECD country, the share of free or near-free goods and services (marginal cost close to zero) in household consumption exceeds 25%, according to an official measure.",
  "Pourquoi ces chiffres : le coût marginal de l'information et du logiciel tend vers zéro, mais le logement, l'énergie, l'alimentation et le soin, qui pèsent le plus dans les budgets, restent physiques et chers ; l'économie du partage n'a pas éclipsé le capitalisme.",
  "Why these figures: the marginal cost of information and software is heading towards zero, but housing, energy, food and care, which weigh most in budgets, remain physical and costly; the sharing economy has not eclipsed capitalism.",
  "Ce qui ferait monter : une énergie très bon marché (SC-051, SC-054) ; des robots qui baissent le coût des biens (SC-043).",
  "What would raise them: very cheap energy (SC-051, SC-054); robots lowering the cost of goods (SC-043).",
  "Ce qui ferait baisser : des rentes qui maintiennent les prix (SC-016) ; des contraintes matérielles (SC-060).",
  "What would lower them: rents keeping prices up (SC-016); material constraints (SC-060).",
  "Qui peut agir : les autorités de la concurrence, les instituts statistiques (mesurer la gratuité), les communs numériques, les États (logement, énergie).",
  "Who can act: competition authorities, statistics offices (measure free goods), digital commons, governments (housing, energy).",
  ['SC-018', 'SC-007', 'SC-100', 'SC-016'])

s('SC-029', [('2028-12-31', .25), ('2030-12-31', .45)],
  "D'ici la date indiquée, une grande place de marché ou centrale d'achat publie qu'au moins 10 % de ses transactions entre entreprises sont négociées de bout en bout par des agents des deux côtés.",
  "By the date shown, a large marketplace or purchasing platform publishes that at least 10% of its business-to-business transactions are negotiated end to end by agents on both sides.",
  "Pourquoi ces chiffres : la négociation automatisée existe déjà pour des achats simples (Walmart avec Pactum) et les agents d'achat convergent (SC-110) ; il faut encore des règles de responsabilité, des mandats clairs et la confiance des fournisseurs.",
  "Why these figures: automated negotiation already exists for simple purchases (Walmart with Pactum) and purchasing agents are converging (SC-110); liability rules, clear mandates and supplier trust are still needed.",
  "Ce qui ferait monter : des protocoles d'agents normalisés (SC-024) ; des gains mesurés et publiés.",
  "What would raise them: standardised agent protocols (SC-024); measured and published gains.",
  "Ce qui ferait baisser : des collusions entre agents repérées par les autorités ; des litiges sur des engagements pris par un agent.",
  "What would lower them: collusion between agents detected by authorities; disputes over commitments made by an agent.",
  "Qui peut agir : les directions achats, les fournisseurs (se doter de leurs propres agents), les autorités de la concurrence (collusion algorithmique), les législateurs (mandat d'un agent).",
  "Who can act: purchasing departments, suppliers (get their own agents), competition authorities (algorithmic collusion), legislators (an agent's mandate).",
  ['SC-110', 'SC-024', 'SC-108', 'SC-109'])

s('SC-030', [('2030-12-31', .15), ('2035-12-31', .30)],
  "D'ici la date indiquée, au moins 50 millions de personnes dans le monde stockent leurs données personnelles dans un espace qu'elles contrôlent (type Solid ou portefeuille européen) et l'utilisent avec au moins un grand service.",
  "By the date shown, at least 50 million people worldwide store their personal data in a space they control (Solid-type or European wallet) and use it with at least one major service.",
  "Pourquoi ces chiffres : le portefeuille d'identité numérique européen doit être proposé dans chaque État membre dès 2026, ce qui crée la base technique ; mais l'usage réel pour des données riches (santé, achats, travail) dépend des grands services, qui y ont peu intérêt.",
  "Why these figures: the European digital identity wallet must be offered in every member state from 2026, which creates the technical base; but real use for rich data (health, purchases, work) depends on large services, which have little interest in it.",
  "Ce qui ferait monter : une obligation de portabilité effective (règlement sur les données) ; des agents personnels qui ont besoin des données de leur utilisateur.",
  "What would raise them: an effective portability obligation (Data Act); personal agents needing their user's data.",
  "Ce qui ferait baisser : des grands services qui gardent la main ; une adoption limitée à l'identité.",
  "What would lower them: large services keeping control; adoption limited to identity.",
  "Qui peut agir : la Commission européenne et les États (portefeuille, règlement sur les données), la CNIL, les services en ligne, les citoyens.",
  "Who can act: the European Commission and member states (wallet, Data Act), data protection authorities, online services, citizens.",
  ['SC-026', 'SC-067', 'SC-137', 'SC-077'])
