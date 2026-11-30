"""Relecture éditoriale des 32 propositions dites définies, sans adoption ni estimation.
Les avis portent sur la relation entre la définition proposée et le chemin.
Ils ne certifient pas les sources, non rouvertes dans cette relecture.
"""
import csv
import json
import pathlib
import sys

AVIS = {
 'f-direction-cas-2:maintien': ('contexte', "L'achat d'IA tous usages ne mesure pas la façon d'élaborer un business plan ou une décision d'investissement."),
 'f-direction-cas-4:maintien': ('proxy', "La variable regroupe automatisation de flux et aide à la décision ; elle ne distingue pas le pilotage en comité de direction."),
 'f-finance-et-comptabilite-cas-4:maintien': ('perimetre', "Le titre vise les très petites structures, la population toutes les entreprises assujetties. Choisir une plateforme ne mesure ni une saisie sans IA ni l'automatisation de ses traitements."),
 'f-finance-et-comptabilite-cas-2:maintien': ('proxy', "L'usage de l'IA dans l'ensemble comptabilité/contrôle/gestion financière n'isole pas la clôture et ne distingue pas assistance et délégation."),
 'f-finance-et-comptabilite-cas-1:retrait': ('contexte', "Une hausse des dossiers de médiation du crédit ne constate pas le retrait d'un outil d'IA de financement."),
 'f-commercial-et-vente-cas-4:maintien': ('contexte', "Des projets de recrutement ne démontrent ni maintien effectif des postes ni absence de transformation du téléconseil par l'IA."),
 'f-commercial-et-vente-cas-4:assistance': ('proxy', "La reconnaissance vocale tous usages et secteurs confondus n'isole pas le téléconseil commercial ni l'assistance humaine."),
 'f-commercial-et-vente-cas-2:maintien': ('proxy', "Marketing ou ventes est un champ plus large que la prospection ; la mesure ne distingue pas le mode d'usage de l'IA."),
 'f-commercial-et-vente-cas-2:delegation': ('contexte', "Les alertes pour sollicitations abusives ne mesurent ni la part attribuable à l'IA ni une délégation de la prospection."),
 'f-commercial-et-vente-cas-2:retrait': ('contexte', "Des sanctions sur la prospection ne constatent pas une décision de retour en arrière sur un usage d'IA."),
 'f-marketing-et-communication-cas-3:maintien': ('contexte', "L'emploi du design est une grandeur sectorielle toutes causes, pas une mesure du maintien d'une production de contenu sans IA."),
 'f-marketing-et-communication-cas-3:assistance': ('proxy', "La variable mélange langage écrit, parlé et code, avec un secteur plus large que les agences. Elle n'isole pas l'assistance à la production de contenu."),
 'f-marketing-et-communication-cas-2:maintien': ('contexte', "La part d'un moteur dans les visites ne détermine pas si l'acquisition et le référencement sont restés inchangés, y compris avec de l'IA intégrée au moteur."),
 'f-marketing-et-communication-cas-2:assistance': ('contexte', "Une concentration du marché publicitaire ne mesure pas l'assistance par IA dans les pratiques d'acquisition."),
 'f-marketing-et-communication-cas-1:maintien': ('contexte', "Le total des investissements de communication est une mesure de marché nominale ; il ne mesure pas un maintien des méthodes de marque et positionnement."),
 'f-achats-cas-3:assistance': ('proxy', "L'IA administrative de tous les processus ne distingue pas les commandes et relances d'achats."),
 'f-production-et-operations-cas-3:maintien': ('proxy', "La reconnaissance d'images dans toutes les petites entreprises ne distingue pas qualité et maintenance, ni maintien d'une pratique donnée."),
 'f-production-et-operations-cas-2:maintien': ('proxy', "L'usage d'IA dans les processus de production ne décrit pas spécifiquement la planification."),
 'f-production-et-operations-cas-1:delegation': ('proxy', "L'adoption d'IA en production n'établit pas une délégation des décisions ou de la gestion des capacités industrielles."),
 'f-logistique-cas-1:maintien': ('contexte', "Les projets de recrutement d'opérateurs ne mesurent pas la transformation du réseau d'entrepôts ; projets, recrutements réalisés et effectifs sont différents."),
 'f-logistique-cas-2:maintien': ('proxy', "L'IA logistique regroupe plusieurs usages ; elle n'isole pas prévision et approvisionnement."),
 'f-logistique-cas-2:delegation': ('proxy', "Adopter l'IA en logistique ne démontre pas que les arbitrages de stock et d'approvisionnement lui sont délégués."),
 'f-logistique-cas-3:maintien': ('contexte', "L'emploi routier est une mesure toutes causes ; un niveau maintenu ne démontre pas un maintien des méthodes de manutention et transport."),
 'f-service-client-cas-1:delegation': ('contexte', "Le total des demandes de médiation ne mesure pas une politique de relation client déléguée à l'IA."),
 'f-service-client-cas-3:sans_ia': ('contexte', "Des difficultés déclarées avec une administration ne démontrent pas la diffusion d'une autre voie sans IA. La reconduction de l'enquête avant l'échéance doit aussi être vérifiée."),
 'f-informatique-cas-3:maintien': ('contexte', "Les projets de recrutement de techniciens ne démontrent pas l'absence d'IA dans le support et l'exploitation."),
 'f-juridique-cas-3:sans_ia': ('proxy', "Un taux de conciliation peut renseigner une solution de règlement des conflits ; il ne mesure pas sa réalisation sans IA."),
 'f-juridique-cas-1:sans_ia': ('contexte', "Une modification du droit numérique n'est pas une méthode de conformité sans IA. Il faut identifier le texte exact, ses dates et un éventuel doublon avant toute estimation nouvelle."),
 'f-administration-et-secretariat-cas-1:maintien': ('contexte', "Une part d'effectifs dans une filière ne constate pas le maintien de l'organisation ou des outils des services support."),
 'f-administration-et-secretariat-cas-1:delegation': ('contexte', "Des suppressions prévues dans un projet de budget ne mesurent ni des suppressions réalisées ni une délégation à l'IA."),
 'f-administration-et-secretariat-cas-2:maintien': ('proxy', "L'absence de projet d'IA à l'échelle d'une commune ne décrit pas précisément les outils administratifs ; la reconduction de cette mesure ponctuelle n'est pas établie."),
 'f-administration-et-secretariat-cas-2:sans_ia': ('contexte', "Le volume de réclamations et orientations auprès du Défenseur des droits ne mesure pas une voie de réponse administrative sans IA."),
}

if __name__ == '__main__':
    source, output = map(pathlib.Path, sys.argv[1:3])
    rows=json.loads(source.read_text(encoding='utf-8'))
    defined=[r for r in rows if r['statut']=='défini']
    assert {r['chemin'] for r in defined}==set(AVIS)
    result=[]
    for r in defined:
        nature, observation=AVIS[r['chemin']]
        result.append({'chemin':r['chemin'],'pratique':r['pratique'],'titre_propose':r['titre'],'nature_du_lien_retenue':nature,'observation_codex':observation,'sources_rouvertes':False,'definition_adoptee':False,'probabilite_creee':False})
    output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('32 propositions relues ; aucune adoption ni estimation. Un événement contextuel peut être conservé comme signal, sans devenir la mesure propre du chemin.')
