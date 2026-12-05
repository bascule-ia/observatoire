# Lot entrant : pièces de la nuit du 5 décembre 2026, 2 h 37 (filière B)

**Non intégré** : pièces déposées et passages relus, prêts à verser par un passage Bascule IA. Aucune ligne de `dist/` n'a été modifiée. Empreintes des originaux : `pieces/SHA256-ORIGINAUX.txt` (les textes sont des extractions `pdftotext`, numéro de page en tête de ligne pour les papiers NBER).

## 1. Insee Première n° 2108 (projections de population à l'horizon 2070)

Pièce attendue par la partie 2 de [B-METHODE-AIDANTS-PROJECTIONS.md](../../../../docs/pro/fin-de-quota/B-METHODE-AIDANTS-PROJECTIONS.md). Page : https://www.insee.fr/fr/statistiques/9004289 (Blanpain, Pointet, Thélot). Texte : `pieces/insee-ip2108-projections-2070.txt` ; tableur cellule par cellule : `pieces/insee-ip2108-tableur-cellules.txt`.

| Valeur (scénario central) | 2030 | 2040 | 2050 | Cellule |
|---|---|---|---|---|
| Population, millions | 69,526 | 69,732 | 69,082 | Figure 1a, D65 / D75 / D85 |
| 65 ans ou plus, millions | 16,452 | 18,571 | 19,37 | Figure 5, J65 / J75 / J85 |
| dont 80 ans ou plus, millions | 5,216 | 6,708 | 7,648 | Figure 5, K65 / K75 / K85 (relevé du sous-agent, non relu) |
| Rapport de dépendance, pour 100 | 42,97 | 48,63 | 51,89 | Figure 6, C64 / C74 / C84 (feuille décalée d'une ligne : A64 = 2030) |

Relu mot pour mot dans le texte : « En 2026, 22 % de la population a 65 ans ou plus » ; définition : « Le rapport de dépendance démographique mesure le nombre de personnes de 65 ans ou plus, majoritairement retraitées, pour 100 personnes de 20 à 64 ans ». Scénario central : fécondité 1,45 à partir de 2028, espérance de vie en 2070 de 89,5 ans (femmes) et 86,7 ans (hommes), solde migratoire de + 150 000 par an. **Champ : France y compris Mayotte depuis 2014** (l'exercice n° 1881 était hors Mayotte). Aucune part des 65 ans ou plus publiée pour 2030-2050 : les parts 23,7 / 26,6 / 28,0 % restent des **calculs Bascule**. Pas de tranches 75-84 et 85 ans ou plus. Date du PDF : 5/06/2026 (métadonnées) ; date de mise en ligne du 8/06 non relue.

## 2. Papiers NBER de novembre versés par leur seul résumé : texte complet trouvé pour 4 sur 8

Documents déjà au corpus (lot `veille-2026-12-05-nuit6`, statut « acquis (résumé seul) »). Versions publiques et légales, aucun blocage contourné.

- **w36050, Jones et Tonetti, automatisation et maillons faibles** (page de l'auteur, « November 2026 — Version 1.0 », même résumé) : « When AI is a continuation of broad historical patterns, growth rates reach only 4.8% by 2075. » (p. 4) ; « capital task productivity has grown about 5 percentage points per year faster than labor task productivity in the U.S. economy » (p. 1). **Lien d'intérêts** : C. Jones est affilié « Stanford GSB and Anthropic » ; le papier est publié à titre personnel. Anthropic édite aussi l'outil qui a fait cette veille : à signaler dans la fiche.
- **w36057, Graham, Harvey et Jha, « CFOs Meet LLMs »** (arXiv 2606.13812, 15/11/2026, même résumé) : « LLM score significantly predicts the CFO's reported optimism (t = 18.0), and accounts for 27% of the total variation in individual responses. » (p. 10). Aucun conflit d'intérêts déclaré.
- **w36084, Gorodnichenko et Heil, conseil d'une IA et inflation** (page de l'auteur, 22/11/2026, même résumé) : « 79 percent of respondents ask about their own financial decisions » (p. 3) ; sans conversation avec l'IA, un point d'inflation attendue en plus augmente les achats durables prévus de 0,21 log ; avec, −0,02 (p. 3). Étude pré-enregistrée ; utilise l'API d'OpenAI.
- **w36045, Mohnen et Gans, AlphaFold2** : seulement une **version antérieure** (papier de conférence du 15/06/2026, 530 495 protéines contre 530 471 dans le résumé NBER) : « total experimental deposits rose by 41% and follow-up deposits on previously studied proteins rose by 64%. By contrast, first depositions for previously unsolved proteins did not rise » (p. 1). À citer comme version de juin.
- **Non trouvés** : w36003 (Barwick et al.), w36021 (Sacerdote et Parris-Bacon), w36032 (Van Nieuwerburgh et Su), w36035 (Björkegren, Lagakos, VanVuren). Ne pas confondre w36003 avec arXiv 2510.12049, autre papier de deux des mêmes auteurs.

## À faire par le passage qui intègre

1. Copier `veille-2026-12-05-nuit7/integrer_nuit7.py` pour enrichir DOC-VEI-0239 à 0250 (statut « acquis (texte complet) » pour w36050, w36057, w36084 ; « version antérieure » pour w36045), passages retrouvés mot pour mot dans ces pièces (le texte `pdftotext` coupe les lignes : chercher sur le texte joint).
2. Ajouter les références de projection (suffixe `PROJ26`) selon la méthode, avec un script qui touche à la fois `dist/exports-v13/sources_references.csv` et `references` de `dist/atlas-v13-data.js` (aucun script d'ajout de références `REF-` n'existe encore ; 22 champs identiques dans les deux).
