# Intégration des fiches bancaires de Dot (Kerbl, OeNB), 4 décembre 2026

Source : le lot [kerbl-2026-12-03](../kerbl-2026-12-03/README.md), quatre fiches préparées et vérifiées par Dot (GPT) le 3 décembre 2026 d'après Stefan Kerbl, *Good AI – bad for banks?* (Oesterreichische Nationalbank, Financial Stability Report 50, 2025, § 3.1 à 3.4). Demande de Clément du 4 décembre 2026 : les intégrer sans doublon et sans écraser les numéros déjà publiés.

| Ancien repère du lot | Décision | Pourquoi |
|---|---|---|
| SC-137 IA modérée : choc de confiance bancaire | **SC-143** | Mécanisme distinct (fausse information ou fraude avant vérification) ; SC-108 traite d'agents qui déplacent les dépôts avec des informations exactes |
| SC-138 IA puissante et rapide : choc du crédit | **SC-144** | Canal propre aux banques (défauts des débiteurs) ; SC-020 est un scénario macrofinancier général |
| SC-139 IA générale : choc de gouvernance | **SC-145** | Vu depuis la supervision financière ; recoupe SC-098 et SC-003, signalés dans l'évaluation |
| SC-140 Hiver de l'IA : correction des valorisations | **Rattaché à SC-114** (source secondaire et signal) | Même mécanisme que SC-114 (déception sur les gains, correction financière) : une nouvelle fiche ferait doublon |

SC-137 à SC-142 désignent les hypothèses de Clément publiées le 4 décembre ; SC-143 était le premier numéro libre au catalogue en ligne au moment de l'intégration. Variantes d'un même article : ni étapes successives ni confirmations indépendantes. Aucune probabilité ni échéance prédite.

Chaîne rejouable depuis la racine de CAP : `ajouter_kerbl.py` → `python3 tools/bascule_ia_scenarios.py rank` → `python3 -B docs/pro/bascule-ia/evaluation/evaluate.py` (dossiers 143 à 145 dans `scenarios.psv`, source `oenb-kerbl`) → `python3 -B docs/pro/bascule-ia/fusion/build.py` (rattachements dans `connections.py` et `impact_pathways.py`) → `installer_pages.py docs/pro/bascule-ia/fusion/dist`.
