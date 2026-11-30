# Bloc A3 : les titulaires nommés sont-ils toujours en fonction ?

Lot du 29 novembre 2026, pour Clément. La date du dossier est le 27 novembre 2026.

**Indépendance.** Ce lot n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit. Cinq agents Claude ont vérifié chacun environ 25 entrées, avec une consigne commune (`methode/BRIEF.md`). Claude Opus a ensuite :
- contrôlé les 172 passages et les 172 empreintes ;
- harmonisé deux personnes citées dans deux entrées ;
- appliqué une règle de décision uniforme (`methode/assembler.py`).

**Statut.** Ce sont des propositions. Aucun nom n'est retiré ni ajouté dans le site, le dépôt ou le référentiel.

## Périmètre

Le registre des acteurs (`acteurs/ACTEURS-PAR-EVENEMENT-QUALIFIES.csv`) compte 427 lignes avec un « nom conservé ». Elles correspondent à 126 entrées distinctes, soit 172 personnes. Chaque personne a été cherchée sur une source officielle datée, la plus récente possible.

## Résultat (`VERIFICATION-DES-TITULAIRES-172-PERSONNES.csv`)

| Verdict sur pièce | Personnes | Proposition finale |
|---|---|---|
| en fonction : source officielle datée récente (1er juin 2026 ou après) | 110 | garder le nom |
| en fonction : site de l'organisation, daté | 28 | garder le nom avec mention de la source |
| en fonction : source officielle datée ancienne (avant le 1er juin 2026) | 16 | rôle seul (7), ou nom au passé avec la date (9) quand la fonction est par nature passée : rapporteur, commission d'enquête close |
| affiché sans date | 13 | rôle seul : faute de source officielle datée, le mandat le demande |
| plus en fonction | 5 | rôle seul ; successeur proposé quand une source officielle datée l'atteste |

Résultat global des propositions :
- garder le nom : 110 ;
- avec mention de la source : 29, dont Bret Taylor après harmonisation ;
- nom au passé : 9 ;
- rôle seul : 20 ;
- rôle seul avec successeur proposé : 3 ;
- cas mixte : 1. Vincent Strubel garde son nom pour la direction de l'ANSSI, mais sa présidence du GIP ACYMA n'est pas attestée.

`PROPOSITION-PAR-LIGNE-427.csv` reporte ces propositions sur chacune des 427 lignes du registre.

### Les cinq personnes qui ne sont plus en fonction

| Entrée | Situation | Successeur proposé |
|---|---|---|
| N061 | Clara Chappaz n'est plus ambassadrice pour le numérique et l'IA. | Adrien Abecassis, nommé au Conseil des ministres du 24/08/2026 (compte rendu de l'Élysée). Le lien de succession vient de la presse. |
| N108 | Anne Le Hénanff, rapporteure à l'Assemblée, est devenue ministre déléguée. | Vincent Thiébaut, attesté comme rapporteur au compte rendu de l'AN du 09/11/2026. |
| N037 | Jean-François Longeot ne préside plus la commission de l'aménagement du territoire du Sénat. | Pascal Martin, d'après la convocation du 26/11/2026 et la composition mise à jour le 29/11/2026. |
| N040, N108 | Patrick Chaize n'est plus sénateur : il est absent de la liste officielle du 29/11/2026. | Aucun. Son rôle de rapporteur reste exact à sa date : nom au passé. |

### Erreurs et précisions relevées par les relecteurs (non vérifiées une seconde fois par Opus)

- **N116** : seul l'amendement I-3426 vient de Mme Hignet et du groupe LFI. I-1729 et I-2894 ont d'autres auteurs.
- **N012** : le titre exact est « ministre de l'Action et des Comptes publics ».
- **Requalifications.** Ces sources sont officielles, et non de simples sites d'organisation : l'ANSM (N103), la CNDP (N032), l'ANR (N090) et la délibération de Mulhouse Alsace Agglomération (N030).
- **Échéances à surveiller :**
  - fin du mandat du gouverneur de Californie début janvier 2027 ;
  - fin du mandat du président de l'Autorité de la concurrence début 2027 ;
  - nouvelle mandature du CNB en 2027 (élus publiés le 25/11/2026) ;
  - proposition de renouvellement du directeur général de France Travail (Élysée, 13/11/2026) ;
  - fin du mandat de la présidence de France Universités en décembre 2026, d'après un résumé de recherche non vérifié.
- **N117** : la vice-présidente de l'Observatoire des délais de paiement est citée dans le dossier par son initiale et son nom, dans le champ « rôle ». Le relecteur l'a vérifiée. Je ne propose pas de développer son prénom : le dossier ne l'affiche pas.

## Contrôles et pièces

- Les 172 passages sont retrouvés dans le `.txt` de leur pièce, et les 172 empreintes concordent (`rejouer.py`).
- `sources/pages/lot0` à `lot4` contiennent les pièces brutes et leurs extractions texte.
- **Pièces brutes non jointes.** Quatre PDF de plus de 5 Mo (126 Mo en tout) ne sont pas dans l'archive. Leurs extractions texte y sont, et leurs SHA-256 sont listés dans `BRUTS-NON-JOINTS.csv`. `rejouer.py` vérifie l'empreinte de ces pièces sur cette liste.
- **Accès refusés, non contournés.** Les sites concernés sont : info.gouv.fr, economie.gouv.fr, education.gouv.fr, enseignementsup-recherche.gouv.fr, legifrance.gouv.fr, ameli.fr, bpifrance.fr, banque-france.fr, medef.com, et les pages de la Commission européenne (429). S'y ajoutent les défis anti-robots de vie-publique.fr, cyber.gouv.fr, cybermalveillance.gouv.fr et travail-emploi.gouv.fr. Une autre source a été trouvée pour chaque personne concernée.
- **Incident de travail.** Deux agents ont partagé un temps un script temporaire. Deux fichiers parasites ont été écrits dans le dossier du lot 2, puis retirés. Ils ne figurent pas dans l'archive. Le manifeste ne liste que les fichiers livrés.

## Ce qui reste

- Il n'existe aucune source officielle datée après juin 2026 pour sept personnes, proposées en rôle seul : Ferguson, Carcillo, Raymond, Jossa, Prévost, Notin et Farge Di Maria.
- Michelle Bowman figure au procès-verbal du FOMC du 18/11/2026, mais sans son titre.
- Treize personnes ne sont affichées que sur des pages sans date : conseils d'OpenAI et d'Anthropic (sources intéressées), Agirc-Arrco, CFTC, Snitem.
- Non vérifiés séparément : la présidence du CERS (Christine Lagarde), la présidence de l'ACPR et le siège au HCSF (Emmanuel Moulin), la présidence du FPC (Andrew Bailey).
- La direction générale de l'Apec n'a aucun nom dans le dossier ; elle n'a pas été traitée.

## Rejouer

```bash
python3 -I rejouer.py
```
