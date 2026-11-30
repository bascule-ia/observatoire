# -*- coding: utf-8 -*-
import re
# ordre = priorité ; (code, libellé, motif)
FAM=[
('ETR','Populations et États étrangers, pays tiers',r'pays|états-unis|hors (de )?(l.ue|france|royaume|californie|états)|étranger|offshore|maroc|philippin|tunis|théâtres d.opérations|populations (civiles|visées|exposées aux armes|hors)|mondiaux|royaume-uni|non signataires|résidents des états'),
('FUT','Générations futures',r'générations futures|futurs? (salariés|patients|élèves|retraités)'),
('MIN','Mineurs, enfants et adolescents',r'mineur|enfant|adolescent|moins de (15|16|18)|jeunes utilisateurs'),
('ELE','Élèves, étudiants et parents',r'élève|étudiant|lycéen|parents|familles d.élèves|apprenti|alternant|doctorant'),
('PAT','Patients et usagers du système de santé',r'patient|malade|femmes dépistées|dépist|usagers du système de santé|résidents d.e|personnes soignées'),
('AGE','Personnes âgées, dépendantes ou handicapées, et leurs aidants',r'âgé|dépendan|handicap|aidant|retraité|ehpad|perte d.autonomie|seniors'),
('SOIG','Soignants et personnels de santé',r'soignant|infirm|aides?-soignant|interne|radiologue|manipulateur|secrétaires médicales|médecin|pharmacien|praticien'),
('DOM','Aides à domicile et salariés du médico-social',r'aides? à domicile|auxiliaires de vie|médico-social'),
('PUB','Agents publics',r'agents? (publics?|de catégorie|territoria|de l.état|de guichet|administratifs)|fonctionnaire|contractuels? (de|du) |enseignant|magistrat|greffier'),
('PREC','Intérimaires, salariés précaires, sous-traitants et prestataires',r'intérim|sous-traitan|prestataire|précaire|saisonnier|cdd|télé(conseiller|opérateur)|centres d.appels|salariés des tpe|petites entreprises sans'),
('PLAT','Travailleurs des plateformes et indépendants',r'livreur|chauffeur|plateforme[s]? (de livraison|d.emploi)|indépendant|auto-entrepreneur|micro-entrepreneur|pigiste|freelance|artisan'),
('AUT','Auteurs, traducteurs, artistes et journalistes',r'auteur|traduct|artiste|graphiste|illustrat|comédien|doublage|journaliste|photographe|créateur|rédact'),
('DEB','Débutants, jeunes diplômés, candidats et demandeurs d’emploi',r'débutant|jeunes? (diplômé|salarié|actif|chercheur|développeur|avocat|entrant)|candidat|demandeur|chômeur|stagiaire|collaborateur|élèves-avocats|juniors?'),
('SAL','Salariés en poste',r'salarié|employé|ouvrier|opérateur|travailleur|personnel|cadres?\b|technicien|caissi|vendeur|conducteur|manutention|préparateur|secrétaire|comptable|assistant|développeur|acheteur|commerciaux|conseiller'),
('CONS','Consommateurs, clients et utilisateurs',r'consommateur|client|utilisateur|cyberacheteur|abonné|acheteur en ligne|usagers? (des|d.un) (agent|assistant|service client)|épargnant|emprunteur|assuré|déposant|ménage|voyageur|locataire'),
('NUM','Personnes éloignées du numérique et usagers des services publics',r'éloigné|illectron|sans (accès|solution|équipement|smartphone)|non-recour|allocataire|usager|administré|justiciable|bénéficiaire|zones (peu denses|rurales|blanches)|habitants'),
('RIV','Riverains et habitants des territoires d’implantation',r'riverain|agricult|usagers de l.eau|vallée|territoire|commune[s]? (d.implantation|voisine|rurale|petite)|collectivit|élus locaux|maires'),
('PME','Petites entreprises, fournisseurs et concurrents',r'pme|tpe|petit[e]?s? (entreprise|fournisseur|éditeur|rédaction|structure|cabinet|commerce|exploitation|acteur)|fournisseur|start-up|concurrent|nouveaux entrants|sites indépendants|comparateur|intermédiaire|entreprises (auditées|clientes|déployeuses|utilisatrices)|déployeur|mainteneur|logiciels libres|commerçant|éditeurs? (de presse|indépendant)|rédactions locales|franchisé|exploitant'),
('LECT','Lecteurs, public de l’information et citoyens',r'lecteur|public|citoyen|électeur|opinion|contribuable|cotisant|société civile|population|personnes (surveillées|lésées|concernées|dont les données)|victime|tiers'),
('SCI','Chercheurs et communauté scientifique',r'chercheur|relecteur|laboratoires? (public|académique)|universit|scientifique|évaluateurs'),
('ACT','Actionnaires et investisseurs minoritaires',r'actionnaire|investisseur|porteur'),
('SOI','Mention « eux-mêmes », « elles-mêmes » ou « ensemble »',r'^(eux|elles)-mêmes|^ensemble$|^idem|^voir |^les mêmes'),
]
def familles(p):
    out=[c for c,_,m in FAM if re.search(m,p,re.I)]
    return out
def decoupe(x):
    return [p.strip(' .') for p in re.split(r'\s*;\s*|\.\s+',x) if len(p.strip(' .'))>3]
