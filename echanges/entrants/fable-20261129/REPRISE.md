# Point de reprise

**État au 29 novembre 2026.** Les 39 fiches sont traitées dans cette passe : mécanisme, énoncés, acteurs, passages. Dernière fiche terminée : `TH-VALEUR-C3`. Aucune fiche n'est en cours.

## Ce qui n'est pas fait

1. **Contexte long des passages.** Chaque passage a été lu dans sa ligne (environ 400 caractères). Pour les 22 passages « à préciser » et le passage « non relu en contexte », relire le paragraphe entier. Liste : `sources/PASSAGES.csv`, colonne « interprétation relue ».
2. **Champs non relus dans cette passe** : bénéficiaires, pénalisés, signaux observables, compléments.
3. **Recherche hors pièces.** Aucune. Priorités, par ordre d'utilité :
   - règle qui lie le statut de dispositif médical à l'usage revendiqué (santé, assistants généralistes) ;
   - règle sur la fin des missions d'intérim et le licenciement collectif (industrie, robots humanoïdes) ;
   - origine des 38 % et 19 % de développement interne (organisations) ;
   - base du calcul des 29 milliards d'euros (commerce par agents) ;
   - affiliations des auteurs de l'essai sur les assistants et la solitude ;
   - date de promulgation de la loi d'août 2026 sur la vidéoprotection.
4. **Acteurs absents** (33 lacunes) : à ajouter seulement après vérification de leur rôle sur source officielle.
5. **Seconde passe sur le rendu** : attend les textes et chiffres réellement affichés.
6. **216 définitions** : comparées aux pièces disponibles, pas à l'actualité récente.

## Pour reprendre

- Notes de lecture, une entrée par fiche : `methode/notes/n01.py` à `n14.py`.
- Afficher une fiche avec ses passages en contexte : `python methode/voir.py TH-…` (demande le corpus complet, non joint ; les pièces citées sont dans `sources/pieces/`).
- Reconstruire le lot : `methode/construire.py` (chemins du poste de travail d'origine).
- Prochaine action utile : traiter le point 3, puis relire les 23 passages du point 1.
