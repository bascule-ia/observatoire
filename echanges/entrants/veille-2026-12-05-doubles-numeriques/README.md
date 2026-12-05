# Lot entrant : doubles numériques des personnes (5/12/2026)

Demande de Clément du 4/12/2026 (« le sujet du double virtuel, comme les virtual RH qu'on voit en ce moment »), lancée le 5/12. Trois figures : le **recruteur virtuel** (entretien mené par un agent vocal ou un avatar), le **candidat virtuel** (avatar qui reproduit la voix et le visage du candidat), le **clone de salarié** (savoir d'une personne « distillé » dans un agent qui reste après son départ).

**Intégré** le 5/12/2026 : 10 documents (DOC-VEI-0363 à 0372), 9 données chiffrées et 17 conclusions retrouvées mot pour mot dans `lot-K/pieces/` ; 5 scénarios enrichis (SC-023, SC-126, SC-130, SC-138, SC-141) ; 1 contradiction et 3 sources inaccessibles versées. Aucune probabilité, aucun rang ni verdict modifié.

## Ce qui est mesuré, ce qui ne l'est pas

| | Mesuré | Non mesuré |
|---|---|---|
| Recruteur virtuel | +12 % d'offres avec un agent vocal, décision humaine (expérience randomisée, 70 000 candidats, un employeur aux Philippines) | Effet en France, sur des postes qualifiés, avec décision automatisée ; effet sur l'emploi des recruteurs |
| Ressenti des candidats | Déclaratif seulement : 26 % font confiance à l'IA pour les évaluer (Gartner) ; 38 % ont quitté un processus à cause d'un entretien IA, image de l'employeur meilleure pour 38 %, moins bonne pour 34 % (Greenhouse) | Effet causal sur la confiance |
| Candidat virtuel | 6 % des candidats déclarent une fraude à l'entretien (Gartner, 2025) ; témoignages (Semafor) | Fréquence réelle des avatars ; la prévision « un profil sur quatre faux en 2028 » n'a pas de méthode publiée |
| Clone de salarié | Un cas en Chine, avec accord du salarié (China Daily) | Savoir conservé, accès facilité (côté entreprise) ; propriété du double, rémunération, usage après départ, fraude par usurpation (côté personnes) : tout est **non mesuré** |
| Droit | Californie : clause de réplique numérique inapplicable sans usage précis et sans avocat ou syndicat (AB 2602, depuis le 1/01/2025) | Rien de primaire en France ; aucun cas jugé sur un clone de salarié |

Pas de nouvel événement : aucune mesure française ne permet encore d'en fixer le seuil. Les événements du recrutement (pratique `f-rh-et-recrutement-cas-2`) restent inchangés. Clone de Mark Zuckerberg pour les salariés de Meta : presse seulement, non versé. Chiffre « 91 % des recruteurs » (relayé par la presse) introuvable chez Greenhouse : remplacé par le 90 % du communiqué.

Rejouer (une seule fois) : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-05-doubles-numeriques/integrer_doubles.py --cap . --ecrire`, puis `python3 -B docs/pro/bascule-ia/evaluation/evaluate.py` et recopie d'`assessments.json` vers `bascule-ia/dist/data/evaluations.json` (CRLF).
