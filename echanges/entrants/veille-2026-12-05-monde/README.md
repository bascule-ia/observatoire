# Lot entrant : passe mondiale du 5 décembre 2026

Demande de Clément (5/12/2026, 12 h 34) : « aller chercher toutes les études sur le sujet à l'échelle monde », sans se limiter à la France, à l'Europe ou aux États-Unis. Suite de `veille-2026-12-05-asie/`.

**Intégré** le 5/12/2026 : 29 documents (DOC-VEI-0326 à 0354), 113 données chiffrées et 69 conclusions retrouvées mot pour mot dans `lot-*/pieces/` ; 24 scénarios enrichis ; signaux chiffrés supplémentaires sur SC-146, SC-112 et SC-134 (`relier_monde.py`). Aucune probabilité, aucun rang ni verdict modifié.

- Lot D, Japon, Corée, Chine : KDI, IPA, RIETI, Banque du Japon, Conseil de politique économique, Livre blanc économique 2026 (partiel), fiches Kimi K3.1 Pro et MiniMax M3.1 Flash (déclaré).
- Lot E, Amérique latine : ILIA 2026 (CEPAL-CENIA), Banque mondiale, Banxico, Brasscom, FGV IBRE (page de présentation), OIT.
- Lot F, Afrique et Moyen-Orient : Autorité israélienne de l'innovation (3 documents), Banque d'Israël-IDI, AWS-UAE AI Office (sondage commandé par une entreprise), WageIndicator Kenya (57 répondants).
- Lot G, Océanie, Asie, Canada : Statistique Canada (2), Banque de réserve d'Australie (2), Banque du Canada (partiel), Pakistan Business Council, ISIS Malaisie, PIDS Philippines (seconde main : versé à la base, pas aux scénarios), loi IA du Vietnam.

Limites : Afrique presque sans source primaire lisible ; BID, Banco Central de Chile, FMI Israël, Jobs and Skills Australia bloqués ; chômage des 16-24 ans chinois de l'automne connu seulement par la presse (17,2 % en octobre).

Rejouer : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-05-monde/integrer_monde.py --cap . --ecrire` puis `relier_monde.py`.
