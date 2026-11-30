# Titulaires nommés au registre : contrôle des lignes qui ont une adresse de source

29 novembre 2026. Complément au lot `Bascule-IA-CLOTURE-FABLE-ETAPE-3-2026-11-29.zip` ; à fusionner dans la prochaine livraison cumulative. Rien n'est appliqué au site ni au dépôt.

Source : `REGISTRE-ACTEURS-DETAILLE.json` du paquet de reprise (empreinte `9feda722cd1e7a54028e819d494e926e0924cc8d997d658cc3c52805ed3523b7`), 710 lignes dont 250 avec une adresse.

## Ce qui a été fait

Les 170 adresses distinctes ont été ouvertes le 29 novembre 2026 : 167 ont répondu, 2 n'existent plus, 1 a refusé l'accès. Pour chaque ligne et chaque personne nommée, un programme a cherché le nom sur la page, puis les mots de la fonction ou de l'institution à moins de 260 caractères du nom. L'extrait est joint.

Unités : 249 lignes du registre traitées, soit 274 couples acteur-personne et 246 personnes distinctes. Une ligne peut nommer plusieurs personnes ; une personne peut figurer sur plusieurs lignes.

## Résultat, par couple acteur-personne

| Constat | Couples | Proposition |
|---|---|---|
| Nom et fonction dans le même passage, source officielle | 174 | Conserver le nom |
| Nom et fonction dans le même passage, site de l'organisation ou autre source | 54 | Conserver le nom en indiquant la nature de la source |
| Nom absent de la page consultée | 22 | À revérifier ; rôle seul en attendant |
| Page non lue (refus, page vide, document trop volumineux, adresse disparue) | 20 | Non vérifié dans cette session ; rôle seul en attendant |
| Nom retrouvé, fonction non établie dans le passage | 3 | Rôle seul jusqu'à relecture |
| Nom de famille seul retrouvé | 1 | Rôle seul |

Fichiers : `TITULAIRES-VERIFIES.csv` (une ligne par ligne du registre et par personne) et `PAR-ACTEUR-ET-PERSONNE.csv`.

## Ce que ce contrôle vaut

- **Le rapprochement nom-fonction est fait par programme.** J'ai lu moi-même 57 extraits : tous les cas douteux, et un échantillon de 26 cas jugés bons par le programme. Dans cet échantillon, 24 montrent clairement le nom avec sa fonction et 2 non (un tableau, un organigramme en colonnes) ; ces deux-là sont reclassés. Il faut donc s'attendre à quelques faux positifs parmi les 228 « nom et fonction retrouvés » : la colonne « lecture » dit quels extraits j'ai lus.
- **La page est celle d'aujourd'hui.** Elle établit que le nom y figure le 29 novembre 2026. Pour 112 couples, la source porte une date (dans l'adresse ou près du nom). Pour les autres, la seule date sûre est celle de ma consultation.
- **La date saisie au registre n'est pas utilisée** comme preuve.
- **Un nom absent ne prouve pas une erreur.** Dans 22 cas la page a pu changer, ou l'adresse renvoie à une page générale (une commission, un organigramme) et non au passage d'origine. Pour la plupart, le nom figure dans la copie locale de la pièce collectée auparavant.
- **Source officielle** : sites de l'État, du Parlement, de l'Union européenne, des autorités indépendantes et d'organisations internationales. Les sites d'entreprises, de syndicats ou de fédérations sont classés « site de l'organisation » : ils valent pour leur propre dirigeant, pas comme source publique.

## Ce qui n'est pas couvert

- Les 460 lignes du registre sans adresse : non examinées. Je ne conclus rien sur elles.
- La vérification que chaque personne exerce encore la fonction à une date postérieure à la source.
- Les pages elles-mêmes ne sont pas jointes : leur empreinte et l'extrait le sont.

Contrôles : `python rejouer.py`.
