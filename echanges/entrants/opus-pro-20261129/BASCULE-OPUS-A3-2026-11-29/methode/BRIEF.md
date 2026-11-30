# Mission : vérifier que des titulaires nommés sont toujours en fonction (bloc A3)

Contexte : observatoire français "Bascule" sur les effets de l'IA. Date du dossier : 27 novembre 2026. Aujourd'hui : 29 novembre 2026.
Ton fichier d'entrée : /home/user/bascule_paquet/opus-2026-11-29/A3/travail/lotN.json (N donné dans ta consigne).
Chaque entrée : id, nom_affiche (peut contenir plusieurs personnes), role, institution, justificatif (source actuelle), pertinence (datation actuelle).

## À faire, pour CHAQUE personne nommée dans chaque entrée
Trouver une source OFFICIELLE DATÉE, la plus récente possible (idéalement datée entre le 1er juin et le 29 novembre 2026), qui montre que la personne occupe bien la fonction indiquée.
Sources officielles : Journal officiel, sites de l'Élysée / gouvernement / ministères, Assemblée nationale, Sénat, autorités et agences publiques (leurs communiqués, décisions, rapports datés), institutions européennes, banques centrales. Pour une organisation privée ou syndicale, son propre communiqué daté compte comme « site de l'organisation » (à marquer comme tel).
Ordre utile : 1) relire le justificatif actuel ; 2) chercher un document officiel daté récent (communiqué, compte rendu de séance, décision, rapport annuel daté) ; 3) vérifier qu'il n'y a pas de successeur.

## Règles strictes
- Réseau : utiliser `curl -s -m 30 -A "research-client"`. Tu peux charger l'outil WebSearch via ToolSearch ("select:WebSearch") ; un résultat de recherche n'est qu'une piste : il faut ouvrir et lire la page.
- Sur 403 / Cloudflare / refus : NE PAS contourner (pas d'autre User-Agent, pas de miroir de contournement). Noter « accès refusé ».
- Aucun contact, aucune dépense, aucune identité d'utilisateur dans les requêtes.
- N'introduis aucun nouveau nom, sauf un successeur attesté par une source officielle datée ; marque-le comme proposition.
- La presse et les résumés de recherche sont marqués « presse » / « résumé de recherche », jamais « officielle ».
- Ne modifie aucun fichier hors de tes dossiers de sortie.

## Pièces
Enregistre chaque page utilisée comme preuve dans /home/user/bascule_paquet/opus-2026-11-29/A3/paquet/sources/pages/lotN/ :
le brut (.html ou .pdf) et une extraction texte (.txt), nommés `<id>_<court>.ext`. Pour un PDF, utilise `pdftotext` s'il est installé, sinon python. Calcule le SHA-256 du brut.

## Sortie
Écris /home/user/bascule_paquet/opus-2026-11-29/A3/travail/resultat_lotN.csv (UTF-8, séparateur `;`, une ligne par PERSONNE) avec les colonnes :
id;personne;fonction vérifiée;verdict;source;date de la source;nature de la source;passage exact;fichier local;sha256;proposition;remarque

verdict ∈ :
- « en fonction : source officielle datée récente » (datée du 1er juin 2026 ou après)
- « en fonction : source officielle datée ancienne » (datée d'avant le 1er juin 2026, rien de plus récent trouvé)
- « affiché sans date » (page officielle ou de l'organisation sans date, consultée le 29/11/2026)
- « en fonction : site de l'organisation daté » (communiqué daté de l'organisation elle-même, non officiel au sens strict)
- « plus en fonction » (préciser le successeur et sa source dans remarque)
- « accès refusé »
- « non trouvé »

proposition ∈ : « garder le nom » (seulement avec une source officielle datée récente, ou un site de l'organisation daté récent à mentionner) ; « garder le nom avec mention de la source » ; « rôle seul » ; « remplacer par le successeur (proposition) ».
passage exact = copie verbatim (≤ 300 caractères) du texte de la page enregistrée qui atteste la fonction ; il doit se retrouver tel quel dans ton fichier .txt.

À la fin, réponds en 10 lignes maximum : nombre de personnes par verdict, cas notables (successeurs, refus d'accès), et ce que tu n'as pas pu faire.
