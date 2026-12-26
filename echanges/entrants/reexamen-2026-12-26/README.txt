Réexamen du 26/12/2026 : 23 points approuvés par Clément. Les chiffres sont des jugements de Claude, révisables, pas des mesures.
Script : appliquer.py (FR et EN, rejouable), puis echanges/outils/accueil_vivant.py.
Référence V13 intacte : evenements.csv, observatoire.json, estimations_par_seuil.csv, estimations_selon_un_choix.csv (donc aussi atlas-v13-data.js, qui les recopie).

Constatés (prévision close) : EVT-ORG-C3 au 23/12, EVT-STA-A1 au 24/12, EVT-ORG-B1 au 08/12. La loi compte pour une seule réussite (EVT-ORG-C3).
Faits relus à la source le 26/12 : dossier du Sénat (loi n° 2026-1234), Commission européenne (AWS, Azure), METR, Anthropic, FDA, Eurostat, étude AgileBuyer.
43 % (Numeum) : lu dans la presse, non relu.

Choix faits à l'application, à revoir si besoin :
- « moins de 5 % » : codé 4, fourchette 0 à 10.
- Branches « si / sinon » retirées : EVT-AUT-C2 (contradictoires avec 85 %), EVP-PAS2-E1, EVT-STA-B2.
- Déficit numérique : la page écrit « 2024 et 2025 » (Eurostat : 6,0 puis 7,4 milliards), et non « depuis 2025 ».

Non appliqué :
- « Deuxième incident reconnu en 2027 » (EVT-AUT-C2) : gardé, sa reformulation changeait le seuil du signal.
- Demande des chiffres manquants aux organismes : rien n'a été envoyé.
- Part de 3,4 % (semaine de quatre jours) : à revérifier avant tout retrait.
- atlas-v11 et atlas-v13 (archives et copie de la référence) : fichiers inchangés ; l’exploration détaillée reprend les textes à jour par appliquer-exploration.py (couche d’affichage, FR seulement : la page n’existe pas en anglais).
