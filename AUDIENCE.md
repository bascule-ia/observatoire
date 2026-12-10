# Mesure d’audience Bascule IA
Le build Cloudflare Pages exécute `node echanges/outils/preparer-audience.cjs`. Le script injecte la mesure et son lien d’information dans les pages actives FR/EN et génère les listes de dimensions valides. Ne pas commiter les fichiers générés. La fonction /api/audience est la seule route dynamique et utilise `BASCULE_AUDIENCE` (D1, juridiction UE). Voir le schéma sous echanges/outils. Ne pas activer Worker Logs sur la collecte.
Les recherches libres ne sont jamais transmises. Un libellé de métier n’est mesuré que s’il appartient au catalogue, qu’il correspond exactement à la saisie ou qu’une fiche a été ouverte. Un échec de recherche est compté sans enregistrer son texte.
Les pages sont comptées, non les personnes. Le temps visible est un proxy, arrondi par tranches de cinq secondes, plafonné à dix minutes, envoyé quand la page est quittée : il ne mesure ni l’attention ni une durée de visite.
Consultation privée : Cloudflare > D1 > bascule-audience > Console. Par exemple :
```sql
SELECT evenement, page, dimension, SUM(nombre) AS total,
ROUND(1.0*SUM(secondes)/SUM(nombre),1) AS secondes_visibles_moyennes
FROM audience WHERE jour >= date('now','-6 days')
GROUP BY evenement,page,dimension ORDER BY total DESC LIMIT 100;
```
Le service ne fournit pas de lecture HTTP publique. GPC et DNT sont respectés. Lien public vers le refus sur chaque page instrumentée. Conservation glissante de 90 jours lors de la collecte. En cas d’arrêt prolongé, supprimer les compteurs arrivés à échéance dans la console D1.
