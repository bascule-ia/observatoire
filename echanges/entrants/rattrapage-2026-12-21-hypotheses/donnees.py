"""Estimations de l'observatoire pour les 16 hypothèses de Clément (rattrapage du 21/12/2026, choix de Clément : « Tes 16 hypothèses d'abord »).
Jugements de Claude, révisables ; événement vérifiable, probabilités par horizon, raisons, ce qui ferait monter ou baisser, qui peut agir, liens. FR et EN."""

S = {}

S['SC-107'] = dict(
 H=[('2027-12-31', .35), ('2030-12-31', .70)],
 event="D'ici la date indiquée, une institution de contrôle (Cour des comptes, NAO, GAO, OCDE…) documente au moins trois décisions importantes (investissement, plan d'effectifs ou de formation) révisées ou dépréciées parce que l'IA a rendu fausses leurs hypothèses de durée ou de valeur.",
 event_en="By the date shown, an audit body (Cour des comptes, NAO, GAO, OECD…) documents at least three major decisions (investment, workforce or training plan) revised or written down because AI made their assumptions about duration or value wrong.",
 why="Pourquoi ces chiffres : les États décident avant de mesurer (10 pays sur 36 seulement déclarent une mesure d'impact) et suivent leurs engagements plutôt que leurs effets ; les durées d'amortissement et de validité des compétences reposent sur une stabilité que l'IA remet en cause. Le frein : il faut qu'un contrôleur relie explicitement la révision à l'IA, ce qui prend du temps.",
 why_en="Why these figures: governments decide before measuring (only 10 of 36 countries report an impact measure) and track commitments rather than effects; depreciation periods and skills lifetimes rest on a stability that AI is undermining. The brake: an auditor has to link the revision explicitly to AI, which takes time.",
 up="Ce qui ferait monter : une dépréciation d'actifs ou un plan de formation abandonné attribué à l'IA dans des comptes publiés ; un rapport de contrôle sur les investissements numériques de l'État.",
 up_en="What would raise them: an asset write-down or an abandoned training plan attributed to AI in published accounts; an audit report on government digital investments.",
 down="Ce qui ferait baisser : la mesure d'impact avant décision se généralise (guide britannique, essais évalués en Australie) ; des durées d'amortissement raccourcies d'avance.",
 down_en="What would lower them: measuring impact before deciding becomes common (UK guide, evaluated trials in Australia); depreciation periods shortened in advance.",
 who="Qui peut agir : les directions financières (raccourcir les durées, chiffrer plusieurs scénarios) ; les DRH et les écoles (revoir la durée de validité des compétences) ; les États et les cours des comptes (mesurer avant et après) ; les auditeurs (questionner les hypothèses de durée).",
 who_en="Who can act: finance departments (shorten periods, cost several scenarios); HR departments and schools (review how long skills stay valid); governments and audit courts (measure before and after); auditors (challenge duration assumptions).",
 L=['SC-142', 'SC-140', 'SC-146', 'SC-111'])

S['SC-108'] = dict(
 H=[('2028-12-31', .10), ('2030-12-31', .20), ('2035-12-31', .35)],
 event="D'ici la date indiquée, un superviseur bancaire (BCE, Fed, Banque d'Angleterre, ACPR…) attribue publiquement à des agents d'IA un transfert d'au moins 5 % des dépôts d'une banque en moins d'une semaine.",
 event_en="By the date shown, a banking supervisor (ECB, Fed, Bank of England, ACPR…) publicly attributes to AI agents a transfer of at least 5% of a bank's deposits within one week.",
 why="Pourquoi ces chiffres : des agents d'optimisation des dépôts sont annoncés et le risque est nommé (Apollo, Cloud Security Alliance), les virements instantanés existent ; mais aucun effet n'est mesuré sur les banques (Kerbl), l'adoption reste faible (10,6 % en 2024) et les agents ont besoin d'accès aux comptes que les règles encadrent encore.",
 why_en="Why these figures: deposit-optimisation agents are announced and the risk is named (Apollo, Cloud Security Alliance), and instant transfers exist; but no effect is measured on banks (Kerbl), adoption remains low (10.6% in 2024) and agents need account access that rules still restrict.",
 up="Ce qui ferait monter : une banque ou un néo-courtier lance un agent qui déplace les dépôts automatiquement ; l'ouverture des données financières aux agents (projet européen FIDA) est adoptée ; un mouvement rapide inexpliqué de dépôts.",
 up_en="What would raise them: a bank or neo-broker launches an agent that moves deposits automatically; open financial data access for agents (EU FIDA proposal) is adopted; an unexplained rapid deposit outflow.",
 down="Ce qui ferait baisser : des plafonds ou délais imposés aux transferts automatiques ; des tests de résistance qui intègrent les agents ; des banques qui fidélisent par le service plutôt que par le taux.",
 down_en="What would lower them: caps or delays imposed on automated transfers; stress tests that include agents; banks that retain clients through service rather than rates.",
 who="Qui peut agir : les superviseurs (tests de résistance « agentiques », suivi des flux) ; les législateurs (conditions d'accès des agents aux comptes) ; les banques (offre, liquidité) ; les fournisseurs d'agents (garde-fous contre les mouvements simultanés) ; les clients (choisir ce qu'ils délèguent).",
 who_en="Who can act: supervisors (agentic stress tests, flow monitoring); legislators (terms of agent access to accounts); banks (offer, liquidity); agent providers (safeguards against simultaneous moves); customers (choose what they delegate).",
 L=['SC-143', 'SC-144', 'SC-145', 'SC-110', 'SC-094'])

S['SC-109'] = dict(
 H=[('2028-12-31', .25), ('2030-12-31', .40), ('2035-12-31', .55)],
 event="D'ici la date indiquée, une entreprise qui détient plus de la moitié d'un marché de logiciel ou de service numérique perd au moins 15 points de part en trois ans au profit d'entrants appuyés sur l'IA, selon une autorité de concurrence ou une mesure indépendante.",
 event_en="By the date shown, a company holding more than half of a software or digital service market loses at least 15 points of share within three years to AI-based entrants, according to a competition authority or an independent measurement.",
 why="Pourquoi ces chiffres : le coût de reproduction s'effondre (le portage de Bun vers Rust, 535 000 lignes, a pris 11 jours d'agents), et la rente de la frontière des modèles est contestée vite ; mais la distribution, l'intégration à une plateforme et les données restent des remparts (effet mesuré du mode IA de Google).",
 why_en="Why these figures: the cost of reproduction is collapsing (porting Bun to Rust, 535,000 lines, took 11 days of agents) and the rent at the model frontier is contested quickly; but distribution, platform integration and data remain moats (measured effect of Google's AI Mode).",
 up="Ce qui ferait monter : un leader de logiciel d'entreprise qui recule nettement ; des obligations d'interopérabilité et de portabilité appliquées.",
 up_en="What would raise them: a leading enterprise software vendor clearly losing ground; interoperability and portability obligations enforced.",
 down="Ce qui ferait baisser : les dominants rachètent les entrants ; l'avantage passe aux données et à la distribution, pas au code.",
 down_en="What would lower them: incumbents buy the entrants; the advantage shifts to data and distribution, not code.",
 who="Qui peut agir : les autorités de concurrence (interopérabilité, portabilité, contrôle des rachats d'entrants) ; les acheteurs publics et privés (plusieurs fournisseurs, réversibilité) ; les entrants ; les dominants (s'ouvrir ou se fermer).",
 who_en="Who can act: competition authorities (interoperability, portability, review of entrant acquisitions); public and private buyers (several suppliers, reversibility); entrants; incumbents (open up or lock in).",
 L=['SC-111', 'SC-146', 'SC-110', 'SC-016'])

S['SC-110'] = dict(
 H=[('2028-12-31', .15), ('2030-12-31', .35), ('2035-12-31', .60)],
 event="D'ici la date indiquée, une mesure indépendante établit que plus d'un quart des achats en ligne d'un grand pays (États-Unis, Chine, pays de l'UE) sont lancés ou conclus par un assistant d'IA.",
 event_en="By the date shown, an independent measurement establishes that more than a quarter of online purchases in a major country (United States, China, an EU country) are initiated or completed by an AI assistant.",
 why="Pourquoi ces chiffres : la concentration des recommandations est déjà mesurée (dans 20 catégories sur 100, un produit est cité en premier dans plus de 75 % des réponses) et des achats directs dans les assistants sont lancés ; mais la part des achats réellement passés par un assistant n'est pas mesurée et reste faible.",
 why_en="Why these figures: concentration of recommendations is already measured (in 20 categories out of 100, one product is cited first in more than 75% of answers) and direct checkout in assistants is launching; but the share of purchases actually made through an assistant is not measured and remains small.",
 up="Ce qui ferait monter : un grand commerçant publie la part de ses ventes venues d'assistants ; les paiements délégués à des agents se standardisent.",
 up_en="What would raise them: a large retailer publishes the share of its sales coming from assistants; payments delegated to agents become standard.",
 down="Ce qui ferait baisser : la défiance des consommateurs (SC-138) ; des règles de neutralité du classement ; des erreurs d'achat très visibles.",
 down_en="What would lower them: consumer distrust (SC-138); ranking neutrality rules; highly visible purchasing errors.",
 who="Qui peut agir : les autorités de concurrence et de consommation (transparence du classement, règlement européen sur les marchés numériques) ; les fournisseurs d'assistants ; les commerçants et marques (données produits ouvertes) ; les acheteurs professionnels (diversifier leurs sources).",
 who_en="Who can act: competition and consumer authorities (ranking transparency, EU Digital Markets Act); assistant providers; retailers and brands (open product data); professional buyers (diversify their sources).",
 L=['SC-109', 'SC-024', 'SC-108', 'SC-138'])

S['SC-111'] = dict(
 H=[('2028-12-31', .20), ('2030-12-31', .40), ('2035-12-31', .60)],
 event="D'ici la date indiquée, au moins trois des dix plus grands éditeurs de logiciels d'entreprise tirent plus de 30 % de leurs revenus d'une facturation à l'usage ou au résultat (hors infrastructure de nuage), d'après leurs comptes publiés.",
 event_en="By the date shown, at least three of the ten largest enterprise software vendors derive more than 30% of their revenue from usage- or outcome-based billing (excluding cloud infrastructure), according to their published accounts.",
 why="Pourquoi ces chiffres : 32 % des répondants d'une enquête mondiale de 2026 ont renoncé à acheter un logiciel pour le construire avec des agents, et les éditeurs chinois d'ERP basculent vers des produits à agents ; mais les annonces de remplacement se dégonflent (Klarna) et les contrats pluriannuels par poste changent lentement.",
 why_en="Why these figures: 32% of respondents to a 2026 global survey gave up buying software to build it with agents, and Chinese ERP vendors are shifting to agent-based products; but replacement announcements deflate (Klarna) and multi-year per-seat contracts change slowly.",
 up="Ce qui ferait monter : un grand éditeur abandonne la licence par poste ; les revenus par poste baissent dans les comptes.",
 up_en="What would raise them: a major vendor abandons per-seat licensing; per-seat revenue falls in the accounts.",
 down="Ce qui ferait baisser : les clients préfèrent des coûts prévisibles ; les éditeurs ajoutent l'IA en option payante au poste.",
 down_en="What would lower them: customers prefer predictable costs; vendors add AI as a paid per-seat option.",
 who="Qui peut agir : les éditeurs (modèle de prix) ; les DSI et acheteurs (négocier l'usage, la réversibilité, la propriété des données) ; les entreprises de services numériques (facturer au livrable) ; les auditeurs et normalisateurs comptables (reconnaissance des revenus à l'usage).",
 who_en="Who can act: vendors (pricing model); CIOs and buyers (negotiate usage, reversibility, data ownership); IT services firms (bill per deliverable); auditors and accounting standard-setters (recognition of usage revenue).",
 L=['SC-146', 'SC-109', 'SC-107'])

S['SC-137'] = dict(
 H=[('2027-12-31', .15), ('2029-12-31', .40), ('2032-12-31', .60)],
 event="D'ici la date indiquée, une autorité (CNIL ou autre autorité européenne de protection des données, inspection du travail, tribunal) sanctionne au moins une organisation pour avoir utilisé, sans le déclarer, une inférence d'émotions ou de traits de personnalité tirée de textes ou de transcriptions dans une décision sur des personnes (recrutement, évaluation, crédit).",
 event_en="By the date shown, an authority (CNIL or another European data protection authority, labour inspectorate, court) sanctions at least one organisation for using, without disclosing it, an inference of emotions or personality traits drawn from texts or transcripts in a decision about people (hiring, appraisal, credit).",
 why="Pourquoi ces chiffres : l'usage officieux est massif (en France, 67 % des salariés de bureau utilisateurs passent par des outils non fournis ; jusqu'à 40 % des agents publics ; près d'un salarié sur deux dans 47 pays reconnaît un usage contraire aux règles). Mais la capacité reste faible (corrélation maximale de 0,27) et, par définition, l'usage caché se détecte mal : une sanction suppose une plainte ou une fuite.",
 why_en="Why these figures: unofficial use is widespread (in France, 67% of office workers who use AI go through tools not provided by their employer; up to 40% of public servants; nearly one employee in two across 47 countries admits use contrary to the rules). But the capability remains weak (maximum correlation of 0.27) and, by definition, hidden use is hard to detect: a sanction requires a complaint or a leak.",
 up="Ce qui ferait monter : une fuite ou une plainte sur un outil de recrutement ; des contrôles ciblés de la CNIL ; l'application des obligations de l'AI Act pour le recrutement (haut risque).",
 up_en="What would raise them: a leak or a complaint about a hiring tool; targeted CNIL inspections; enforcement of AI Act obligations for hiring (high risk).",
 down="Ce qui ferait baisser : des outils institutionnels encadrés qui réduisent l'usage fantôme ; des journaux d'usage obligatoires qui dissuadent.",
 down_en="What would lower them: governed institutional tools that reduce shadow use; mandatory usage logs that deter.",
 who="Qui peut agir : les employeurs (fournir des outils encadrés, tenir un registre des usages) ; la CNIL et les autorités de contrôle ; les représentants du personnel ; les éditeurs (journaux d'usage) ; chaque personne (droit d'accès du RGPD, article 15).",
 who_en="Who can act: employers (provide governed tools, keep a register of uses); the CNIL and supervisory authorities; staff representatives; vendors (usage logs); every person (GDPR right of access, article 15).",
 L=['SC-141', 'SC-138', 'SC-067'])

S['SC-138'] = dict(
 H=[('2027-12-31', .30), ('2030-12-31', .45)],
 event="D'ici la date indiquée, la part des Américains « plus inquiets qu'enthousiastes » face à l'IA dépasse 60 % dans l'enquête du Pew Research Center (52 % en juin 2026).",
 event_en="By the date shown, the share of Americans 'more concerned than excited' about AI exceeds 60% in the Pew Research Center survey (52% in June 2026).",
 why="Pourquoi ces chiffres : l'inquiétude monte (37 % en 2021, 50 % en 2025, 52 % en 2026) et la confiance est basse (46 % dans 47 pays ; perceptions positives en France en recul de 5 points). Mais l'usage progresse vite (48 % des Français) et l'ambivalence domine plutôt que le rejet ; huit points de plus en trois ans restent un rythme élevé.",
 why_en="Why these figures: concern is rising (37% in 2021, 50% in 2025, 52% in 2026) and trust is low (46% across 47 countries; positive perceptions in France down 5 points). But usage is growing fast (48% of French people) and ambivalence dominates rather than rejection; eight more points in three years would still be a fast pace.",
 up="Ce qui ferait monter : des licenciements massifs attribués à l'IA ; un accident ou un scandale très visible ; la montée du chômage des débutants.",
 up_en="What would raise them: mass layoffs attributed to AI; a highly visible accident or scandal; rising unemployment among entry-level workers.",
 down="Ce qui ferait baisser : des gains visibles et partagés ; des salariés associés aux choix ; des règles qui rassurent.",
 down_en="What would lower them: visible and shared gains; employees involved in decisions; reassuring rules.",
 who="Qui peut agir : les entreprises (associer les salariés, partager les gains) ; les États (filets de sécurité, information honnête) ; les laboratoires (transparence) ; les médias et éducateurs (expliquer sans affoler).",
 who_en="Who can act: companies (involve employees, share gains); governments (safety nets, honest information); labs (transparency); media and educators (explain without alarm).",
 L=['SC-142', 'SC-137', 'SC-150', 'SC-147'])

S['SC-139'] = dict(
 H=[('2027-06-30', .20), ('2027-12-31', .35), ('2028-12-31', .60), ('2030-12-31', .80)],
 event="D'ici la date indiquée, un tiers indépendant mesure plus de 50 % de réussite d'un modèle d'IA sur un banc d'essai de conception matérielle proche de la production (HWE-Bench ou équivalent au niveau système ; 8,15 % en mars 2026).",
 event_en="By the date shown, an independent third party measures more than 50% success for an AI model on a production-like hardware design benchmark (HWE-Bench or a system-level equivalent; 8.15% in March 2026).",
 why="Pourquoi ces chiffres : les cartes électroniques avancent vite (schémas réussis à 81 %, routage de 95 à 100 %, plus de 100 puces en fabrication avec un outil d'IA), et les bancs de code sont passés de moins de 5 % à plus de 70 % en deux ans. Mais les bancs proches de la production restent bas (8 %, 34 %, 0 % au niveau système). L'horizon de Clément (environ six mois, soit mi-2027) est donc possible sans être le plus probable.",
 why_en="Why these figures: circuit boards are advancing fast (81% successful schematics, 95 to 100% routing, more than 100 chips taped out with an AI tool), and coding benchmarks went from under 5% to over 70% in two years. But production-like benchmarks remain low (8%, 34%, 0% at system level). Clément's horizon (about six months, i.e. mid-2027) is therefore possible but not the most likely.",
 up="Ce qui ferait monter : un saut publié sur HWE-Bench ou CVDP ; une puce conçue de bout en bout par des agents qui passe en production commerciale.",
 up_en="What would raise them: a published jump on HWE-Bench or CVDP; a chip designed end to end by agents reaching commercial production.",
 down="Ce qui ferait baisser : les résultats restent confinés aux bancs simples ; la vérification et la certification ralentissent l'adoption.",
 down_en="What would lower them: results stay confined to simple benchmarks; verification and certification slow adoption.",
 who="Qui peut agir : les éditeurs d'outils de conception électronique (publier des bancs constants) ; les fondeurs (règles de validation) ; les écoles d'ingénieurs (former à la vérification) ; les États (souveraineté de la conception) ; les PME d'électronique (s'équiper ou se faire distancer).",
 who_en="Who can act: electronic design tool vendors (publish constant benchmarks); foundries (validation rules); engineering schools (train in verification); governments (design sovereignty); electronics SMEs (equip themselves or fall behind).",
 L=['SC-146', 'SC-141', 'SC-140'])

S['SC-140'] = dict(
 H=[('2027-12-31', .25), ('2028-12-31', .45), ('2030-12-31', .65)],
 event="D'ici la date indiquée, au moins un acteur ayant investi plus de 10 milliards de dollars dans les modèles ou les centres de calcul d'IA fait défaut, se restructure sous la pression de ses créanciers ou est vendu en dessous de ce qu'il a coûté.",
 event_en="By the date shown, at least one player that invested more than $10 billion in AI models or compute centres defaults, restructures under creditor pressure or is sold below its cost.",
 why="Pourquoi ces chiffres : environ 700 milliards de dollars d'investissements prévus en 2026 par les quatre grands du nuage, des puces amorties en trois à six ans, et en Chine 36,8 % seulement du calcul d'IA offert réellement utilisé, avec des centres abandonnés. Mais les plus gros financent sur leurs bénéfices, et les acteurs fragiles sont souvent rachetés plutôt que liquidés.",
 why_en="Why these figures: about $700 billion of planned 2026 capital spending by the four largest cloud providers, chips depreciated over three to six years, and in China only 36.8% of offered AI compute actually used, with abandoned centres. But the largest players finance from profits, and fragile players are often bought rather than liquidated.",
 up="Ce qui ferait monter : une hausse des taux ; une baisse des prix du calcul ; un financement par la dette qui se tend ; une génération de puces qui rend la précédente obsolète plus tôt.",
 up_en="What would raise them: higher interest rates; falling compute prices; tighter debt financing; a chip generation that makes the previous one obsolete sooner.",
 down="Ce qui ferait baisser : des revenus de l'IA qui rattrapent les dépenses ; des rachats amicaux qui évitent tout défaut.",
 down_en="What would lower them: AI revenue catching up with spending; friendly acquisitions that avoid any default.",
 who="Qui peut agir : les prêteurs et investisseurs (exiger des amortissements réalistes) ; les régulateurs financiers (exposition des banques à la dette de l'IA) ; les États (aides conditionnées à l'usage réel) ; les entreprises clientes (éviter de dépendre d'un acteur fragile).",
 who_en="Who can act: lenders and investors (demand realistic depreciation); financial regulators (bank exposure to AI debt); governments (subsidies conditional on actual use); client companies (avoid depending on a fragile player).",
 L=['SC-016', 'SC-107', 'SC-139'])

S['SC-141'] = dict(
 H=[('2028-12-31', .20), ('2030-12-31', .40), ('2035-12-31', .60)],
 event="D'ici la date indiquée, l'Union européenne ou un grand pays adopte une règle (loi, accord collectif national ou décision d'une cour suprême) qui encadre la propriété ou la rémunération du savoir-faire d'un salarié capté par l'IA (double numérique, enregistrement des gestes).",
 event_en="By the date shown, the European Union or a major country adopts a rule (law, national collective agreement or supreme court ruling) governing the ownership or remuneration of an employee's know-how captured by AI (digital twin, recording of gestures).",
 why="Pourquoi ces chiffres : la captation est déjà mesurée (+15 % de productivité en moyenne, +30 % chez les moins expérimentés) et massive (de 100 000 à un million d'heures de vidéo de gestes) ; les doubles numériques de salariés font débat. Mais aucun texte ne traite encore la propriété de ce savoir, et le droit avance lentement.",
 why_en="Why these figures: capture is already measured (+15% productivity on average, +30% for the least experienced) and massive (from 100,000 to one million hours of gesture video); employee digital twins are debated. But no text yet addresses ownership of this know-how, and the law moves slowly.",
 up="Ce qui ferait monter : un conflit social ou un procès sur un double numérique ; une négociation de branche sur la captation.",
 up_en="What would raise them: a labour dispute or lawsuit over a digital twin; an industry negotiation on capture.",
 down="Ce qui ferait baisser : le sujet reste traité par contrat, entreprise par entreprise ; la captation se fait hors de l'Europe.",
 down_en="What would lower them: the issue stays handled by contract, company by company; capture happens outside Europe.",
 who="Qui peut agir : les partenaires sociaux (accords sur la captation et le partage) ; les législateurs ; les entreprises (charte de captation, consentement, rémunération) ; les salariés ; les fournisseurs de robots et de données d'entraînement.",
 who_en="Who can act: social partners (agreements on capture and sharing); legislators; companies (capture charter, consent, remuneration); employees; robot and training-data providers.",
 L=['SC-137', 'SC-142', 'SC-139'])

S['SC-142'] = dict(
 H=[('2027-12-31', .40), ('2030-12-31', .55)],
 event="D'ici la date indiquée, Eurostat, l'OCDE ou un institut statistique national mesure qu'au moins la moitié des actifs d'un grand pays utilisent l'IA générative au travail, alors que moins d'un tiers d'entre eux ont reçu une formation fournie par leur employeur.",
 event_en="By the date shown, Eurostat, the OECD or a national statistics institute measures that at least half of a major country's workers use generative AI at work, while fewer than a third of them have received training provided by their employer.",
 why="Pourquoi ces chiffres : l'usage dépasse déjà l'encadrement (en France, 67 % des salariés utilisateurs passent par des outils non fournis) et la diffusion grand public va plus vite que l'ordinateur et internet. Mais au travail, l'IA générative ne s'est pas diffusée plus vite que l'ordinateur (27 % contre 25 %), et la mesure conjointe usage-formation reste rare.",
 why_en="Why these figures: use already outpaces governance (in France, 67% of employees who use AI go through tools not provided by their employer) and consumer diffusion is faster than for computers and the internet. But at work, generative AI has not spread faster than the computer (27% versus 25%), and joint measurement of use and training remains rare.",
 up="Ce qui ferait monter : un usage au travail qui dépasse 50 % dans une enquête officielle ; des budgets de formation stables.",
 up_en="What would raise them: workplace use above 50% in an official survey; flat training budgets.",
 down="Ce qui ferait baisser : des plans de formation massifs financés (OPCO, fonds publics) ; des outils qui forment en même temps qu'ils servent.",
 down_en="What would lower them: large funded training plans (training funds, public money); tools that teach while they work.",
 who="Qui peut agir : les employeurs (former au rythme de l'outil) ; les États et les financeurs de la formation ; les écoles ; les éditeurs (outils qui expliquent) ; chacun (prendre le temps de comprendre).",
 who_en="Who can act: employers (train at the pace of the tool); governments and training funders; schools; vendors (tools that explain); everyone (taking time to understand).",
 L=['SC-141', 'SC-138', 'SC-107', 'SC-146'])

S['SC-146'] = dict(
 H=[('2027-12-31', .55), ('2028-12-31', .75)],
 event="D'ici la date indiquée, GitHub ou une mesure indépendante établit que plus de 60 % des demandes de fusion (pull requests) sur les dépôts publics sont commencées par un agent (plus de 40 % en septembre 2026, 17 % en mars).",
 event_en="By the date shown, GitHub or an independent measurement establishes that more than 60% of pull requests on public repositories are started by an agent (over 40% in September 2026, 17% in March).",
 why="Pourquoi ces chiffres : la part a plus que doublé en six mois, les coûts baissent (un agent ouvert annoncé à 1 $ par million de jetons) et des portages entiers se font en jours. Mais la progression mesurée est continue plutôt que par sauts (METR), le jugement humain reste nécessaire à la relecture, et une part du code ne passe jamais par des dépôts publics.",
 why_en="Why these figures: the share more than doubled in six months, costs are falling (an open agent announced at $1 per million tokens) and whole ports are done in days. But measured progress is continuous rather than stepwise (METR), human judgment remains necessary for review, and part of the code never goes through public repositories.",
 up="Ce qui ferait monter : un nouveau relevé Octoverse au-dessus de 50 % ; des équipes de une ou deux personnes qui livrent des produits entiers.",
 up_en="What would raise them: a new Octoverse reading above 50%; teams of one or two people shipping entire products.",
 down="Ce qui ferait baisser : des incidents de sécurité liés au code d'agents ; des règles de relecture obligatoire ; un plafond de qualité.",
 down_en="What would lower them: security incidents linked to agent code; mandatory review rules; a quality ceiling.",
 who="Qui peut agir : les entreprises (relecture, sécurité, emploi des débutants) ; les écoles (apprendre à spécifier et à relire) ; les développeurs ; les plateformes (mesurer et publier) ; les États (emploi des jeunes diplômés).",
 who_en="Who can act: companies (review, security, entry-level jobs); schools (learn to specify and review); developers; platforms (measure and publish); governments (young graduates' employment).",
 L=['SC-111', 'SC-109', 'SC-139', 'SC-142'])

SPECTRE = ("Les quatre fiches SC-147 à SC-150 forment un spectre ; en 2040, ordres de grandeur : statu quo concentré 40 %, issue A 20 %, issue B 12 %, "
           "et 28 % pour une situation qu'aucune ne décrit nettement.")
SPECTRE_EN = ("The four files SC-147 to SC-150 form a spectrum; by 2040, orders of magnitude: concentrated status quo 40%, outcome A 20%, outcome B 12%, "
              "and 28% for a situation none of them clearly describes.")
QUI4 = ("Qui peut agir : les législateurs et gouvernements (fiscalité du capital et du calcul, fonds de richesse, transferts) ; les entreprises "
        "(partage de la valeur, intéressement, actionnariat salarié) ; les syndicats ; les fonds souverains ; les laboratoires d'IA (fonds proposés, "
        "accès au calcul) ; les citoyens (vote, épargne).")
QUI4_EN = ("Who can act: legislators and governments (taxation of capital and compute, wealth funds, transfers); companies (value sharing, profit "
           "sharing, employee ownership); unions; sovereign funds; AI labs (proposed funds, access to compute); citizens (vote, savings).")

S['SC-147'] = dict(
 H=[('2035-12-31', .45), ('2040-12-31', .40)],
 event="À la date indiquée, aux États-Unis, la part du patrimoine des 10 % les plus riches est entre 71 et 78 %, le revenu médian réel dépasse celui de 2026, et aucun dispositif nouveau de redistribution des gains de l'IA ne dépasse 2 % du PIB.",
 event_en="At the date shown, in the United States, the wealth share of the top 10% is between 71% and 78%, real median income exceeds its 2026 level, and no new mechanism redistributing AI gains exceeds 2% of GDP.",
 why="Pourquoi ces chiffres : c'est la trajectoire centrale des économistes interrogés (73,2 % en 2030, 75 % en 2050) et l'inertie politique la favorise. Mais elle n'est pas stable si l'IA progresse vite (80 % en 2050 dans le scénario rapide). " + SPECTRE,
 why_en="Why these figures: this is the central trajectory of the economists surveyed (73.2% in 2030, 75% in 2050) and political inertia favours it. But it is not stable if AI progresses fast (80% in 2050 in the fast scenario). " + SPECTRE_EN,
 up="Ce qui ferait monter : des ajustements modestes votés (taxe ciblée, aides) ; une croissance qui continue de profiter un peu au revenu médian.",
 up_en="What would raise them: modest adjustments passed (targeted tax, support); growth that still slightly benefits median income.",
 down="Ce qui ferait baisser : une accélération forte des capacités (vers B) ou une réforme de grande ampleur (vers A).",
 down_en="What would lower them: a strong acceleration of capabilities (towards B) or a large-scale reform (towards A).",
 who=QUI4, who_en=QUI4_EN, L=['SC-148', 'SC-149', 'SC-150', 'SC-016', 'SC-017'])

S['SC-148'] = dict(
 H=[('2030-12-31', .45)],
 event="D'ici la date indiquée, aux États-Unis, l'indice de la part du travail reste sous 95 (base 100 en 2017) chaque année de 2027 à 2030 et l'emploi des professions intermédiaires de bureau recule, sans récession attribuée à l'IA.",
 event_en="By the date shown, in the United States, the labour share index stays below 95 (2017 = 100) every year from 2027 to 2030 and middle-skill office employment declines, without a recession attributed to AI.",
 why="Pourquoi ces chiffres : la part du travail est déjà à 93,7, son plus bas depuis 1947, et les soupapes (dette record, prix des actifs) amortissent le choc. Mais l'enquête officielle ne voit pas encore de consommation en K et la dette des ménages est stable ; une récession pour d'autres causes brouillerait la mesure. " + SPECTRE,
 why_en="Why these figures: the labour share is already at 93.7, its lowest since 1947, and the safety valves (record debt, asset prices) cushion the shock. But the official survey does not yet show K-shaped consumption and household debt is stable; a recession from other causes would blur the measurement. " + SPECTRE_EN,
 up="Ce qui ferait monter : le chômage des diplômés et des débutants qui monte lentement ; une dette publique qui finance la demande.",
 up_en="What would raise them: slowly rising unemployment among graduates and entry-level workers; public debt financing demand.",
 down="Ce qui ferait baisser : un rebond de la part du travail ; un choc brutal qui force une réaction rapide.",
 down_en="What would lower them: a rebound in the labour share; an abrupt shock that forces a rapid response.",
 who=QUI4, who_en=QUI4_EN, L=['SC-147', 'SC-149', 'SC-150', 'SC-019'])

S['SC-149'] = dict(
 H=[('2035-12-31', .10), ('2040-12-31', .20)],
 event="D'ici la date indiquée, un dispositif nouveau de redistribution des gains de l'IA (dividende, fonds de richesse, taxe sur l'automatisation, parts de calcul) de plus de 2 % du PIB fonctionne dans au moins un pays du G7 ou en Chine.",
 event_en="By the date shown, a new mechanism redistributing AI gains (dividend, wealth fund, automation tax, compute shares) worth more than 2% of GDP operates in at least one G7 country or China.",
 why="Pourquoi ces chiffres : l'idée circule (fonds public proposé par OpenAI, parts de calcul évoquées par Altman, public américain favorable au revenu universel à 47,9 %), mais les économistes jugent sa mise en œuvre très improbable (0,4 %) et aucune taxe dédiée n'existe. Possible par choix politique, souvent après une crise. " + SPECTRE,
 why_en="Why these figures: the idea is circulating (public fund proposed by OpenAI, compute shares floated by Altman, 47.9% of Americans in favour of universal basic income), but economists consider implementation very unlikely (0.4%) and no dedicated tax exists. Possible through political choice, often after a crisis. " + SPECTRE_EN,
 up="Ce qui ferait monter : une crise sociale liée à l'emploi ; un premier fonds alimenté par les entreprises d'IA ; un vote populaire.",
 up_en="What would raise them: a jobs-related social crisis; a first fund fed by AI companies; a popular vote.",
 down="Ce qui ferait baisser : la concurrence fiscale entre pays ; une croissance qui masque la question.",
 down_en="What would lower them: tax competition between countries; growth that masks the issue.",
 who=QUI4, who_en=QUI4_EN, L=['SC-147', 'SC-148', 'SC-150', 'SC-017'])

S['SC-150'] = dict(
 H=[('2035-12-31', .07), ('2040-12-31', .12)],
 event="À la date indiquée, aux États-Unis, la part du patrimoine des 10 % les plus riches dépasse 80 % et l'indice de la part du travail passe sous 85 (base 100 en 2017), avec un revenu médian réel stagnant ou en baisse.",
 event_en="At the date shown, in the United States, the wealth share of the top 10% exceeds 80% and the labour share index falls below 85 (2017 = 100), with real median income flat or falling.",
 why="Pourquoi ces chiffres : c'est ce que prévoient les économistes dans le scénario rapide (80 % en 2050), mais ils jugent ce scénario le moins probable (14 %). Et l'objection de Clément tient : des rentiers qui se vendent entre eux ne font pas une économie de croissance, l'issue serait stagnante ou transitoire. " + SPECTRE,
 why_en="Why these figures: this is what economists forecast in the fast scenario (80% in 2050), but they consider that scenario the least likely (14%). And Clément's objection holds: rentiers selling to one another do not make a growth economy, so the outcome would be stagnant or transitional. " + SPECTRE_EN,
 up="Ce qui ferait monter : une accélération des capacités (SC-005) ; une concentration du calcul ; l'absence de toute redistribution.",
 up_en="What would raise them: an acceleration of capabilities (SC-005); concentration of compute; no redistribution at all.",
 down="Ce qui ferait baisser : une redistribution (issue A) ; une diffusion des modèles ouverts et du calcul ; une réaction sociale (SC-138).",
 down_en="What would lower them: redistribution (outcome A); diffusion of open models and compute; a social reaction (SC-138).",
 who=QUI4, who_en=QUI4_EN, L=['SC-147', 'SC-148', 'SC-149', 'SC-016', 'SC-005'])
