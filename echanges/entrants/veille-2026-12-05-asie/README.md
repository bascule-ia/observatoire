# Lot entrant : chasse Chine et Asie du 5 décembre 2026

Demande de Clément (5/12/2026, 12 h 11) : repartir à la chasse à l'étranger, en particulier dans les publications asiatiques et chinoises, jamais explorées.

**Intégré** le 5/12/2026 : 22 documents (DOC-VEI-0304 à 0325), 48 données chiffrées et 53 conclusions retrouvées mot pour mot dans `lot-*/pieces/` ; 23 scénarios enrichis ; SC-146 et SC-112 reçoivent en plus des signaux chiffrés (`relier_sc146.py`). Aucune probabilité, aucun rang ni verdict modifié.

- Lot A, Chine et code : CAICT (AI4SE 2026), MIIT (plan « IA+logiciel », 2/09/2026), DeepSeek, Tencent Cloud/Omdia (déclaré). Le document du BNS du lot A doublonnait le lot B : retiré.
- Lot B, Chine, travail et politique : Conseil des affaires de l'État (avis IA et emploi, 23/10/2026), BNS (20/10 et 16/11/2026), CNNIC (copie tierce du PDF), NDRC (plan emploi 2026-2030), Université de Pékin. La dépêche Xinhua sur le règlement des plateformes est de seconde main : versée à la base, pas aux scénarios.
- Lot C, reste de l'Asie : Banque de Corée (18/08 et 08/06/2026), ministère de la Main-d'œuvre de Singapour, NASSCOM (février, 04/11 et 04/12/2026), NITI Aayog, Livre blanc japonais 2026, ADBI, OIT.

Rejouer : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-05-asie/integrer_asie.py --cap . --ecrire` puis `relier_sc146.py`.
