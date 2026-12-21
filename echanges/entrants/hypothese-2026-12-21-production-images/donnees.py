"""Données de l'hypothèse SC-182 « Après les mannequins, toute la production d'images ? » (Clément RICHIN, 21/12/2026), FR et EN."""
ID, SLUG, DATE = 'SC-182', 'production-images', '2026-12-21'
T_FR = "Après les mannequins, toute la production d'images ?"
T_EN = "After models, all image production?"
DESC_FR = "Si l'IA remplace déjà des mannequins, toute la chaîne des images (pub, cinéma, séries, animation, jeu vidéo, doublage) est-elle exposée ? Chemin, probabilités, liens, acteurs et signaux."
DESC_EN = "If AI already replaces fashion models, is the whole image chain (ads, film, series, animation, games, dubbing) exposed? Pathway, probabilities, links, actors and signals."
MECA_FR = ("Hypothèse de Clément (21/12/2026) : les mannequins remplacés par des images générées ne sont qu'un premier maillon. Toute la chaîne "
           "qui fabrique des images (photo, publicité, cinéma, séries, animation, effets visuels, jeu vidéo, doublage) repose sur des tâches que "
           "l'IA sait de plus en plus faire : un visage, un décor, un mouvement, une voix. Quand une minute de vidéo générée coûte une fraction "
           "d'une minute tournée, l'emploi peut baisser même si le nombre d'images explose.")
MECA_EN = ("Clément's hypothesis (21/12/2026): fashion models replaced by generated images are only the first link. The whole chain that makes "
           "images (photography, advertising, film, series, animation, visual effects, video games, dubbing) relies on tasks AI can increasingly "
           "do: a face, a set, a movement, a voice. When a minute of generated video costs a fraction of a filmed minute, employment can fall even "
           "as the number of images soars.")
CHEMIN = [
    ("Les images fixes", "Mannequins et photos produit générés dans la mode en ligne ; plus de 90 % des campagnes de Zalando au moins assistées par l'IA.", "en cours",
     "Still images", "Models and product photos generated in online fashion; over 90% of Zalando's campaigns at least AI-assisted.", "under way"),
    ("La vidéo courte et la voix", "En Chine, 95 % des 128 000 séries courtes du premier trimestre 2026 sont générées par IA ; une minute coûte environ 10 % d'une minute tournée.", "en cours",
     "Short video and voice", "In China, 95% of the 128,000 short dramas of Q1 2026 were AI-generated; a minute costs about 10% of a filmed minute.", "under way"),
    ("Effets visuels, animation, postproduction", "En France, 35 à 41 % des studios prévoient des destructions d'emplois, moins qu'en 2025 ; dans le monde, pas de remplacement visible mi-2026.", "craint",
     "Visual effects, animation, post-production", "In France, 35 to 41% of studios expect job losses, fewer than in 2025; worldwide, no visible replacement by mid-2026.", "feared"),
    ("Le jeu vidéo", "28 % des développeurs licenciés en deux ans et 52 % qui jugent l'IA néfaste, mais la vague vient surtout de la fin de l'effet pandémie.", "en tension",
     "Video games", "28% of developers laid off in two years and 52% who see AI as harmful, but the wave comes mostly from the post-pandemic correction.", "under strain"),
    ("Le long métrage et la série de prestige", "Le travail humain devient un label pour le haut de gamme, pendant que la production courante bascule.", "hypothèse",
     "Feature films and prestige series", "Human work becomes a label for the high end, while routine production shifts.", "hypothesis"),
]
EVT_FR = ("Événement suivi : d'ici la date indiquée, dans au moins un grand pays producteur d'images (États-Unis, Chine, Inde, Japon, Corée du Sud, "
          "France, Royaume-Uni), l'emploi du cinéma, de l'audiovisuel, de l'animation et du jeu vidéo est inférieur d'au moins 20 % à son niveau "
          "de 2025 selon la statistique publique, alors que le volume de contenus produits augmente.")
EVT_EN = ("Tracked event: by the date shown, in at least one major image-producing country (United States, China, India, Japan, South Korea, "
          "France, United Kingdom), employment in film, television, animation and video games is at least 20% below its 2025 level according to "
          "official statistics, while the volume of content produced rises.")
PROBA = {'2028-12-31': 0.15, '2030-12-31': 0.30, '2035-12-31': 0.45}
ISSUES = [  # issue 2030, total 100 %
    ('remplacement', 0.30, 'neg', "Remplacement : l'IA fait l'essentiel des images courantes et l'emploi baisse nettement : l'hypothèse de Clément",
     "Replacement: AI makes most routine images and employment falls sharply: Clément's hypothesis"),
    ('deux_vitesses', 0.45, 'neutre', "Deux vitesses : contenus de masse générés, œuvres de prestige humaines vendues comme telles",
     "Two speeds: mass content generated, prestige works made by humans and sold as such"),
    ('transformation', 0.25, 'pos', "Transformation : effectifs proches, beaucoup plus d'images, métiers changés",
     "Transformation: similar headcount, far more images, jobs changed"),
]
POURQUOI_FR = ("Pourquoi ces chiffres : les tâches visées sont déjà faisables (images fixes, séries courtes en Chine), mais l'emploi mesuré ne baisse "
               "pas encore nettement à cause de l'IA : accords syndicaux, droit à l'image et à la voix, attentes du public et règles de mention "
               "freinent, et une partie des licenciements a d'autres causes (fin de l'effet pandémie, budgets). La Chine, avec ses séries courtes, "
               "est le pays où le seuil peut être franchi le plus tôt.")
POURQUOI_EN = ("Why these numbers: the targeted tasks are already feasible (still images, short dramas in China), but measured employment is not yet "
               "falling sharply because of AI: union agreements, image and voice rights, audience expectations and disclosure rules slow it down, "
               "and part of the layoffs have other causes (post-pandemic correction, budgets). China, with its short dramas, is where the threshold "
               "could be crossed first.")
MONTER_FR = ("Ce qui ferait monter : un film ou une série entièrement générés qui réussissent auprès du grand public ; une statistique d'emploi du "
             "secteur en baisse pendant que la production monte ; des accords syndicaux ou des obligations de mention qui reculent ; une minute "
             "générée sous 1 % du coût d'une minute tournée.")
MONTER_EN = ("What would raise it: a fully generated film or series that succeeds with the general public; sector employment statistics falling "
             "while output rises; union agreements or disclosure rules rolled back; a generated minute below 1% of the cost of a filmed minute.")
BAISSER_FR = ("Ce qui ferait baisser : des règles de mention et de consentement (image, voix) appliquées ; un rejet du public pour les contenus "
              "générés (SC-138) ; des procès gagnés par les ayants droit sur les données d'entraînement ; des studios qui gardent leurs effectifs "
              "en produisant plus.")
BAISSER_EN = ("What would lower it: disclosure and consent rules (image, voice) enforced; audience rejection of generated content (SC-138); "
              "rights holders winning lawsuits over training data; studios keeping their staff while producing more.")
FAITS = [  # (chiffre, texte FR, texte EN, source)
    ('95 %', "des 128 000 séries courtes publiées en Chine au premier trimestre 2026 générées par IA ; trois fois plus de séries que sur toute l'année 2025",
     "of the 128,000 short dramas published in China in Q1 2026 were AI-generated; three times as many as in all of 2025", 'REF-IMG-002'),
    ('≈ 10 %', "coût d'une minute de vidéo générée (90 à 120 $) rapporté à une minute tournée avec des acteurs, en Chine",
     "cost of a minute of generated video ($90 to $120) relative to a minute filmed with actors, in China", 'REF-IMG-002'),
    ('> 90 %', "des campagnes de Zalando au moins assistées par l'IA, selon la marque ; Asos montre des mannequins générés sans le dire",
     "of Zalando's campaigns at least AI-assisted, according to the brand; Asos shows generated models without saying so", 'REF-IMG-001'),
    ('41,4 %', "des studios d'effets visuels français prévoient des destructions d'emplois (animation 35,7 %, postproduction 30 %), moins qu'en 2025",
     "of French visual-effects studios expect job losses (animation 35.7%, post-production 30%), fewer than in 2025", 'REF-IMG-003'),
    ('82,4 %', "des studios numériques français ont déjà testé des outils d'IA ; certains disent qu'elle crée des emplois",
     "of French digital studios have already tested AI tools; some say it creates jobs", 'REF-IMG-003'),
    ('28 %', "des développeurs de jeux licenciés au moins une fois en deux ans ; 52 % jugent l'IA générative néfaste pour le secteur (18 % deux ans plus tôt)",
     "of game developers laid off at least once in two years; 52% see generative AI as harmful to the industry (18% two years earlier)", 'REF-IMG-004'),
    ('0,1 %', "des postes des studios d'effets visuels et d'animation sont des postes d'IA ; pas de remplacement visible mi-2026, détourage +8,7 % en un an",
     "of roles at visual-effects and animation studios are AI roles; no visible replacement by mid-2026, roto/paint +8.7% in a year", 'REF-IMG-006'),
    ('21,4 %', "des emplois du cinéma, de la télévision et de l'animation aux États-Unis touchés d'ici 2026 selon une projection de 2024 (118 500 emplois) : à confronter aux chiffres réels",
     "of US film, TV and animation jobs affected by 2026 according to a 2024 projection (118,500 jobs): to be checked against actual figures", 'REF-IMG-005'),
]
FAVORABLE = [
    ("Faire un film, une série ou un jeu coûte beaucoup moins cher : de petites équipes et des pays moins riches peuvent produire.",
     "Making a film, series or game costs far less: small teams and less wealthy countries can produce."),
    ("Plus d'œuvres, dans plus de langues (doublage, sous-titres).", "More works, in more languages (dubbing, subtitles)."),
    ("Les artistes délèguent les tâches répétitives et gardent la direction artistique.", "Artists hand off repetitive tasks and keep the artistic direction."),
]
DEFAVORABLE = [
    ("Pertes d'emplois et de revenus pour les métiers d'exécution : mannequins, doubleurs, figurants, illustrateurs, animateurs.",
     "Job and income losses in execution roles: models, dubbing actors, extras, illustrators, animators."),
    ("Les débuts de carrière disparaissent : sans postes juniors, pas de relève (SC-112).", "Entry-level jobs disappear: without junior roles, no next generation (SC-112)."),
    ("Images générées sans mention : le public ne sait plus ce qui est vrai (SC-078) ; visages et voix réutilisés sans consentement.",
     "Generated images without disclosure: the public no longer knows what is real (SC-078); faces and voices reused without consent."),
]
SIGNAUX = [
    ("Emploi du secteur dans la statistique publique (États-Unis, France, Chine, Inde) comparé au volume de contenus produits.",
     "Sector employment in official statistics (US, France, China, India) compared with the volume of content produced."),
    ("Part des séries générées par IA en Chine (95 % des séries courtes au premier trimestre 2026) et passage aux séries longues.",
     "Share of AI-generated series in China (95% of short dramas in Q1 2026) and the move to long series."),
    ("Coût d'une minute de vidéo générée (90 à 120 $ en 2026) comparé à une minute tournée.", "Cost of a minute of generated video ($90 to $120 in 2026) compared with a filmed minute."),
    ("Baromètre du CNC chaque printemps : part des studios qui prévoient des destructions d'emplois (en baisse en 2026).",
     "CNC barometer every spring: share of studios expecting job losses (down in 2026)."),
    ("Enquête de la GDC chaque janvier : licenciements et opinion des développeurs de jeux sur l'IA.", "GDC survey every January: layoffs and game developers' views on AI."),
    ("Règles de mention des contenus générés et accords syndicaux sur les répliques numériques (acteurs, doubleurs, mannequins).",
     "Disclosure rules for generated content and union agreements on digital replicas (actors, dubbing actors, models)."),
]
ACTEURS = [
    ("États et régulateurs", "Imposer la mention des images générées et le consentement pour l'usage d'un visage ou d'une voix.",
     "States and regulators", "Require disclosure of generated images and consent for using a face or a voice."),
    ("Organismes de soutien (CNC, fonds régionaux, Afdas)", "Lier les aides à la transparence et à l'emploi ; financer la reconversion et la formation.",
     "Funding bodies (CNC, regional funds, Afdas)", "Tie support to transparency and employment; fund retraining and training."),
    ("Syndicats et guildes (acteurs, doubleurs, animateurs, mannequins)", "Négocier le consentement, la rémunération des répliques numériques et une part des gains.",
     "Unions and guilds (actors, dubbing actors, animators, models)", "Negotiate consent, pay for digital replicas and a share of the gains."),
    ("Studios et plateformes", "Choisir entre réduire les effectifs et produire plus ; dire au public ce qui est généré.",
     "Studios and platforms", "Choose between cutting staff and producing more; tell the public what is generated."),
    ("Marques et annonceurs", "Signaler les mannequins générés et rémunérer les personnes dont l'image a servi.",
     "Brands and advertisers", "Disclose generated models and pay the people whose likeness was used."),
    ("Écoles et formations", "Former à la direction artistique et aux outils, pas seulement à l'exécution.",
     "Schools and training", "Train for artistic direction and tools, not only execution."),
    ("Le public", "Choisir, quand la mention existe, entre contenus générés et œuvres faites par des humains.",
     "The public", "Choose, where disclosure exists, between generated content and works made by people."),
]
LIENS = [
    ('SC-117', "la thèse de la transformation, que ce secteur met à l'épreuve", "the transformation thesis, which this sector puts to the test"),
    ('SC-112', "les postes juniors de l'image, premiers touchés", "junior image jobs, the first hit"),
    ('SC-078', "des images générées sans mention brouillent le vrai et le faux", "generated images without disclosure blur true and false"),
    ('SC-138', "le rejet du public, frein possible", "public rejection, a possible brake"),
    ('SC-007', "le prix de la création d'images s'effondre", "the price of making images collapses"),
    ('SC-028', "la copie quasi gratuite d'une image ou d'une voix", "near-free copies of an image or a voice"),
    ('SC-150', "issue « deux vitesses » : prestige humain en haut, masse générée en bas", "the 'two speeds' outcome: human prestige above, generated mass below"),
    ('SC-022', "des œuvres faites par une ou deux personnes", "works made by one or two people"),
]
SUJETS = [('economie', 'Économie, travail et partage de la valeur', 'Economy, work and value sharing'),
          ('societe', 'Société, relations et apprentissage', 'Society, relationships and learning')]
SOURCES = [
    dict(id='REF-IMG-001', url=('https://www.bfmtv.com/tech/intelligence-artificielle/extremement-inquiets-nerveux-pour-leur-futur-les-mannequins-et-leurs-agences-'
                                 'craignent-d-etre-bientot-remplaces-par-l-intelligence-artificielle_AV-202612210355.html'),
         titre="BFM Tech : les mannequins et leurs agences craignent d'être bientôt remplacés par l'IA", date='2026-12-21', lecture='secondaire',
         fr="Reprise d'une enquête du Guardian (19/12) : cinq images de mannequins d'Asos testées, toutes détectées comme manipulées par l'IA, sans mention pour le client ; Zalando déclare plus de 90 % de campagnes au moins assistées par l'IA.",
         en="Report on a Guardian investigation (19/12): five Asos model images tested, all detected as AI-manipulated, with no notice to customers; Zalando says over 90% of its campaigns are at least AI-assisted.",
         lim_fr="Enquête du Guardian non lue directement ; une source interne ; les marques parlent de complément.", lim_en="Guardian investigation not read directly; one inside source; brands speak of a complement."),
    dict(id='REF-IMG-002', url='https://the-decoder.com/ai-generated-videos-are-already-displacing-actors-and-livestreamers-across-chinas-entertainment-industry/',
         titre="The Decoder : AI-generated videos are already displacing actors and livestreamers across China's entertainment industry", date='2026-08-29', lecture='secondaire',
         fr="128 000 séries courtes publiées en Chine au premier trimestre 2026, trois fois l'année 2025, dont 95 % générées par IA (China Netcasting Services Association) ; 690 000 emplois directs ; une minute de vidéo IA coûte 90 à 120 $, environ 10 % d'une production avec acteurs (Shen Yang, université Tsinghua, au Financial Times).",
         en="128,000 short dramas published in China in Q1 2026, three times all of 2025, 95% AI-generated (China Netcasting Services Association); 690,000 direct jobs; a minute of AI video costs $90 to $120, about 10% of a production with actors (Shen Yang, Tsinghua University, to the Financial Times).",
         lim_fr="Brève reprenant d'autres sources (association, Financial Times) ; pas de chiffre d'emplois perdus.", lim_en="Short item relaying other sources (association, Financial Times); no figure on jobs lost."),
    dict(id='REF-IMG-003', url='https://www.cnc.fr/documents/36995/2515955/Barom%C3%A8tre+des+usages+IA+-+Studios+num%C3%A9riques+-+juin+2026.pdf/c385eeff-49fe-f3d7-68f5-c5d159d22433?t=1782400158092',
         titre="CNC, Baromètre des usages de l'IA dans le cinéma et l'audiovisuel 2026, volet studios numériques", date='2026-06', lecture='primaire',
         fr="91 studios (animation, postproduction, effets visuels), enquête du 7 avril au 11 juin 2026 : 82,4 % ont testé l'IA ; prévoient des destructions d'emplois 35,7 % des studios d'animation (−12,7 points), 30 % de postproduction (−10,7) et 41,4 % d'effets visuels (−3,1) ; témoignages opposés (« 4 ETP créés en un an », « séparé d'un tiers de mes collaborateurs »).",
         en="91 studios (animation, post-production, visual effects), survey from 7 April to 11 June 2026: 82.4% have tested AI; job losses expected by 35.7% of animation studios (−12.7 points), 30% of post-production (−10.7) and 41.4% of visual effects (−3.1); opposing testimonies ('4 FTEs created in a year', 'let go a third of my staff').",
         lim_fr="Petit échantillon, évolutif d'une année à l'autre (dit par le CNC) ; anticipations, pas des emplois mesurés.", lim_en="Small sample that changes from year to year (as the CNC says); expectations, not measured jobs."),
    dict(id='REF-IMG-004', url='https://www.nikopik.com/jeu-video-ia-generative-licenciements-rapport-gdc/',
         titre="Nikopik : dans le jeu vidéo, l'IA générative avance au rythme des licenciements (rapport GDC State of the Game Industry 2026)", date='2026-01', lecture='secondaire',
         fr="2 300 professionnels : 28 % licenciés au moins une fois en deux ans ; 36 % utilisent l'IA générative ; 52 % la jugent néfaste pour le secteur (30 % un an plus tôt, 18 % deux ans plus tôt) ; 64 % chez les artistes visuels et techniques ; 74 % des étudiants inquiets pour leur emploi.",
         en="2,300 professionals: 28% laid off at least once in two years; 36% use generative AI; 52% see it as harmful to the industry (30% a year earlier, 18% two years earlier); 64% among visual and technical artists; 74% of students worried about jobs.",
         lim_fr="Reprise de presse du rapport de la GDC ; la vague de licenciements vient aussi de la correction d'après-pandémie.", lim_en="Press report on the GDC report; the layoff wave also comes from the post-pandemic correction."),
    dict(id='REF-IMG-005', url='https://animationguild.org/ai-and-animation/',
         titre="The Animation Guild / CVL Economics : Future Unscripted, the impact of generative AI on entertainment industry jobs", date='2024-01', lecture='primaire',
         fr="Enquête auprès de 300 dirigeants (novembre-décembre 2023) : 21,4 % des emplois du cinéma, de la télévision et de l'animation aux États-Unis (environ 118 500) auraient assez de tâches touchées pour être regroupés, remplacés ou supprimés d'ici 2026 ; 75 % disent que l'IA a déjà aidé à supprimer ou regrouper des postes.",
         en="Survey of 300 executives (November-December 2023): 21.4% of US film, television and animation jobs (about 118,500) would have enough tasks affected to be consolidated, replaced or eliminated by 2026; 75% say AI has already helped eliminate or consolidate jobs.",
         lim_fr="Projection commandée par des organisations de salariés ; pas une mesure ; échéance 2026 à confronter aux chiffres réels.", lim_en="Projection commissioned by worker organisations; not a measurement; 2026 deadline to be checked against actual figures."),
    dict(id='REF-IMG-006', url='https://postperspective.com/the-state-of-vfx-and-animation-might-surprise-you/',
         titre="postPerspective (Joseph Bell, Visual Effects & Animation World Atlas) : The state of VFX and animation might surprise you", date='2026-09-30', lecture='primaire',
         fr="Plus de 1,1 million de données : mi-2026, l'IA n'a ni remplacé ni créé un nombre notable de postes dans les studios d'effets visuels et d'animation ; postes d'IA = 0,1 % ; détourage +8,7 % en un an ; croissance nette en Inde, Espagne, France, Australie et Canada. La prédiction de 2023 (500 artistes ramenés à moins de 50 par film d'ici 2026) ne se voit pas dans les données.",
         en="Over 1.1 million data points: by mid-2026, AI had neither replaced nor created a notable number of roles at VFX and animation studios; AI roles = 0.1%; roto/paint +8.7% in a year; net growth in India, Spain, France, Australia and Canada. The 2023 prediction (500 artists cut to fewer than 50 per film by 2026) does not show in the data.",
         lim_fr="Studios traditionnels seulement ; Japon, Chine et Vietnam sous-représentés (dit par l'auteur).", lim_en="Traditional studios only; Japan, China and Vietnam under-represented (as the author says)."),
]
LIMITES_FR = ("Aucune statistique publique ne mesure encore la part de l'IA dans les pertes d'emplois du secteur ; plusieurs chiffres sont des "
              "anticipations ou des reprises de presse ; la Chine est mal couverte par les données d'emploi.")
LIMITES_EN = ("No official statistic yet measures AI's share of job losses in the sector; several figures are expectations or press reports; China is "
              "poorly covered by employment data.")
