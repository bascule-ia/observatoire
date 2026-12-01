# Veille Bascule IA, décembre 2026 : consigne commune aux explorateurs

Bascule IA (bascule-ia.org) est un observatoire ouvert des impacts de l'IA, en France d'abord, puis en Europe, puis dans le monde. Nous sommes le 1er décembre 2026. Ta mission : explorer UNE famille de sources, nommée dans ta consigne, et rapporter des connaissances vérifiées, structurées pour être intégrées. Tu ne modifies aucun dépôt : tu écris seulement dans tes dossiers de sortie.

## Méthode (exploration récursive, qualité avant quantité)
1. Pars des pages d'entrée données, vérifie qu'elles existent (code HTTP, date), puis trouve les documents originaux : programmes, rapports, working papers, présentations, vidéos, transcriptions.
2. Lis les documents intégraux quand ils sont accessibles. Ne te contente pas d'un résumé si l'original est lisible. Extrais le texte des PDF (`pdftotext` s'il est installé, sinon python).
3. Identifie les auteurs, intervenants et affiliations, les publications citées et les sources primaires, ainsi que les autres travaux des auteurs les plus pertinents. Remonte d'un ou deux niveaux, pas plus.
4. Relie chaque connaissance aux scénarios existants (liste : `briefs/SCENARIOS-133.json`, identifiants SC-…) et propose, seulement si c'est justifié, un scénario émergent absent du référentiel.
5. Déduplique : les URL déjà connues de Bascule sont dans `briefs/URLS-EXISTANTES.txt`, les acteurs déjà au registre dans `briefs/ACTEURS-EXISTANTS.json` (identifiants ACT-…). Pour un acteur existant, réutilise son identifiant.
6. Cherche activement ce qui CONTREDIT les hypothèses (par exemple : pas de croissance sans emploi mesurée, pas d'effet de l'IA sur les bank runs, effets d'emploi faibles).

## Règles strictes
- **Aucune invention.** Pas de donnée, de publication, de citation, de date, de conclusion ni de probabilité inventée. Ce qui n'est pas trouvé est écrit « non trouvé » ou « non documenté ».
- **Nature de chaque affirmation** : distingue fait observé, résultat d'expérimentation, donnée statistique, projection économique, hypothèse, opinion d'expert et scénario prospectif. Une prédiction n'est jamais un fait. L'exposition d'un métier n'est ni l'automatisation d'une tâche, ni la disparition d'un emploi.
- **Ressources attendues.** Une ressource annoncée mais pas encore publiée (replay, rapport, transcription) est « attendue », jamais « acquise ». Pour les conférences de décembre 2026 encore à venir, note la date, le programme connu et les canaux où le contenu paraîtra.
- **Transcriptions.** Distingue la transcription officielle (publiée par l'organisateur), la transcription automatique (sous-titres générés par la plateforme) et celle produite par un agent. Tu peux récupérer les sous-titres publics d'une vidéo s'ils sont accessibles sans connexion. Sinon, note « transcription non accessible ».
- **Accès.** Utilise `curl -s -m 30 -A "research-client"`. Tu peux charger WebSearch via ToolSearch (« select:WebSearch ») : un résultat de recherche n'est qu'une piste, il faut ouvrir et lire la page. Sur un 403, un Cloudflare, un défi anti-robot, un paywall ou un formulaire : ne contourne pas (ni autre User-Agent, ni miroir, ni compte), note « accès refusé » ou « payant ».
- **Aucun contact.** Pas de mail, pas de formulaire, pas d'inscription, aucune dépense, aucune identité d'utilisateur dans les requêtes.
- **Personnes.** Tu peux nommer un chercheur ou un intervenant quand une source le nomme (programme, publication, page officielle), en citant cette source et sa date. N'infère aucune proximité idéologique ni aucune influence de la seule participation à un même événement. Une relation entre acteurs doit être documentée par une source : co-publication, affiliation, financement écrit, programme commun.
- **Droits.** Enregistre les pages lues (brut et .txt) pour la traçabilité. Pour les documents sous droits, l'analyse et des extraits courts suffisent (passages de 300 caractères au plus).
- Ne lance pas de sous-agent. Pour tes fichiers temporaires, utilise uniquement ton dossier privé : `/tmp/claude-0/-home-user/c88c0367-6e61-596e-a95f-6a384ed39ca4/scratchpad/veille-<CODE>/`.

## Sortie
Les sources vont dans `/home/user/bascule_paquet/veille-2026-12/sources/<CODE>/`, chaque page en brut et en .txt. Le résultat va dans `/home/user/bascule_paquet/veille-2026-12/resultats/<CODE>.json`, au format :

```json
{
 "famille": "<CODE>",
 "date_exploration": "2026-12-01",
 "pages_entree": [{"url","http","constat"}],
 "documents": [{
   "id": "DOC-<CODE>-001", "titre", "auteurs": [], "institutions": [], "date_publication", "url", "doi",
   "type": "rapport|working paper|article|vidéo|transcription|présentation|programme|page institutionnelle|jeu de données|discours",
   "langue", "perimetre_geographique", "methodologie", "population_etudiee",
   "donnees_quantitatives": [{"valeur","unite","grandeur","territoire","periode","nature": "donnée statistique|résultat d'expérimentation|projection|estimation","passage","fichier_local"}],
   "conclusions_principales": [{"texte","nature": "fait observé|résultat d'expérimentation|donnée statistique|projection économique|hypothèse|opinion d'expert|scénario prospectif","passage","fichier_local"}],
   "limites_methodologiques", "incertitudes", "sources_contradictoires": [],
   "acteurs_associes": ["ACT-… existants ou NEW-<CODE>-…"], "scenarios_associes": [{"id":"SC-…","lien":"renforce|fragilise|documente|neutre","explication"}],
   "statut_acces": "acquis (lu en entier)|acquis (extraits)|attendu|accès refusé|payant|introuvable",
   "transcription": "officielle|automatique|non accessible|sans objet",
   "conditions_reutilisation", "date_derniere_verification": "2026-12-01", "fichier_local", "sha256"
 }],
 "acteurs": [{
   "id": "ACT-existant ou NEW-<CODE>-…", "nom", "nature": "institution internationale|institution européenne|institution publique nationale|banque centrale|régulateur|université|laboratoire|économiste|sociologue|chercheur en IA|philosophe|prospectiviste|entreprise technologique|entreprise industrielle|syndicat|organisation professionnelle|association|think tank|organisateur de conférences|producteur de données",
   "pays_perimetre", "rattachement", "role_ecosysteme_ia", "domaines_expertise": [], "publications_principales": [{"titre","date","url"}],
   "donnees_produites": [], "conferences_interventions": [{"evenement","date","titre_intervention","source"}],
   "financement_documente", "positions_publiques": [{"texte","source","passage"}], "desaccords_documentes": [],
   "scenarios_associes": [], "site_officiel", "canaux_suivi": [{"type": "rss|newsletter|youtube|page publications|dépôt|calendrier|données ouvertes","url"}],
   "source_identification": {"url","date","passage"}
 }],
 "relations": [{"de","type": "affiliation|copublication|financement|programme commun|relation institutionnelle|convergence scientifique|divergence scientifique","vers","source","passage"}],
 "scenarios_emergents": [{"titre","description","pourquoi_absent_du_referentiel","sources": [],"scenarios_voisins": []}],
 "contradictions": [{"hypothese","pour": [], "contre": [], "sources": []}],
 "ressources_attendues": [{"titre","date_attendue","canal","url_a_surveiller"}],
 "canaux_veille": [{"acteur","type","url"}],
 "inaccessibles": [{"url","cause"}],
 "trois_echelles": {"individuelle": [], "entreprises": [], "collective": [], "propagations": []},
 "bilan": "10 lignes maximum"
}
```

Chaque `passage` est copié mot pour mot (300 caractères au plus) et se retrouve tel quel dans `fichier_local`. À la fin, réponds en 12 lignes au plus : les comptes, les trois découvertes les plus significatives, ce que tu n'as pas pu faire et sa cause réelle.
