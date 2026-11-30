# -*- coding: utf-8 -*-
"""Contrôle par programme les passages cités des sources officielles sur les pages enregistrées le 28 novembre 2026.
Usage : python3 controler_sources.py DOSSIER_DES_PAGES SORTIE.csv"""
import sys, os, re, html, csv, subprocess
D, OUT = sys.argv[1], sys.argv[2]
def texte(f):
    p = os.path.join(D, f)
    if f.endswith('.pdf'): s = subprocess.run(['pdftotext', p, '-'], capture_output=True).stdout.decode('utf-8', 'ignore')
    else: s = html.unescape(re.sub(r'<[^>]+>', ' ', open(p, encoding='utf-8', errors='ignore').read()))
    return norm(s)
def norm(s): return re.sub(r'\s+', ' ', s.replace('\xa0', ' ').replace('’', "'").replace('­', '')).strip().lower()
CT = 'https://code.travail.gouv.fr/code-du-travail/'
P = [
 ('S01', 'Obligation de publication', 'l2231-5-1.html', CT + 'l2231-5-1', 'Code du travail, art. L. 2231-5-1', "Les conventions et accords de branche, de groupe, interentreprises, d'entreprise et d'établissement sont rendus publics et versés dans une base de données nationale, dont le contenu est publié en ligne dans un standard ouvert aisément réutilisable."),
 ('S02', 'Noms des négociateurs et signataires retirés', 'l2231-5-1.html', CT + 'l2231-5-1', 'Code du travail, art. L. 2231-5-1', "Ils sont publiés dans une version ne comportant pas les noms et prénoms des négociateurs et des signataires."),
 ('S03', 'Les parties peuvent écarter une partie de l’accord de la publication', 'l2231-5-1.html', CT + 'l2231-5-1', 'Code du travail, art. L. 2231-5-1', "les parties peuvent acter qu'une partie de la convention ou de l'accord ne doit pas faire l'objet de la publication prévue au premier alinéa"),
 ('S04', 'L’employeur peut occulter des éléments', 'l2231-5-1.html', CT + 'l2231-5-1', 'Code du travail, art. L. 2231-5-1', "L'employeur peut occulter les éléments portant atteinte aux intérêts stratégiques de l'entreprise."),
 ('S05', 'Accords exclus de la publication', 'l2231-5-1.html', CT + 'l2231-5-1', 'Code du travail, art. L. 2231-5-1', "Les accords d'intéressement, de participation, les plans d'épargne d'entreprise, interentreprises, les plans d'épargne pour la retraite collectif ou les plans d'épargne retraite d'entreprise collectifs ainsi que les accords mentionnés aux articles L. 1233-24-1 et L. 2254-2 ne font pas l'objet de la publication prévue au présent article."),
 ('S06', 'L. 1233-24-1 vise l’accord fixant le contenu d’un plan de sauvegarde de l’emploi', 'l1233-24-1.html', CT + 'l1233-24-1', 'Code du travail, art. L. 1233-24-1', "un accord collectif peut déterminer le contenu du plan de sauvegarde de l'emploi"),
 ('S07', 'L. 2254-2 vise l’accord de performance collective', 'l2254-2.html', CT + 'l2254-2', 'Code du travail, art. L. 2254-2', "un accord de performance collective peut"),
 ('S08', 'La rupture conventionnelle collective relève d’un autre article, absent de la liste d’exclusion', 'l1237-19.html', CT + 'l1237-19', 'Code du travail, art. L. 1237-19', "Un accord collectif peut déterminer le contenu d'une rupture conventionnelle collective excluant tout licenciement"),
 ('S09', 'Publication partielle signalée ; accords étendus publiés en entier', 'r2231-1-1.html', CT + 'r2231-1-1', 'Code du travail, art. R. 2231-1-1', "Les conventions ou accords étendus sont publiés dans une version intégrale. Les autres conventions ou accords sont publiés avec l'indication, le cas échéant, que cette publication est partielle."),
 ('S10', 'L’acte de non-publication est motivé', 'r2231-1-1.html', CT + 'r2231-1-1', 'Code du travail, art. R. 2231-1-1', "Cet acte indique les raisons pour lesquelles la convention ou l'accord ne doit pas faire l'objet d'une publication intégrale."),
 ('S11', 'Dépôt sur une téléprocédure', 'd2231-4.html', CT + 'd2231-4', 'Code du travail, art. D. 2231-4', "sont déposés sur la plateforme de téléprocédure du ministère du travail"),
 ('S12', 'Une version publiable est jointe au dépôt', 'd2231-7.html', CT + 'd2231-7', 'Code du travail, art. D. 2231-7', "D'une version publiable mentionnée à l'article L. 2231-5-1"),
 ('S13', 'Accords de performance collective non rendus publics', 'accords-de-performance-collective.html', 'https://code.travail.gouv.fr/fiche-ministere-travail/accords-de-performance-collective', 'Ministère du travail, fiche', "compte tenu des informations confidentielles qu'ils sont susceptibles de comporter"),
 ('S14', 'Certains accords ne sont pas publiés', 'consulter-accord.html', 'https://code.travail.gouv.fr/fiche-service-public/comment-consulter-un-accord-dentreprise', 'Service-public, fiche', "Certains accords ne font pas l'objet d'une publication sur internet."),
 ('S15', 'La base commence aux accords conclus le 1er septembre 2017', 'pres.pdf', 'https://echanges.dila.gouv.fr/OPENDATA/ACCO/%20DILA_ACCO_Presentation_20171212.pdf', 'DILA, fiche de la base ACCO, 12 décembre 2017', "La base contient les accords d'entreprise conclus à"),
 ('S16', 'Diffusion au fil de l’eau, selon les envois de l’administration', 'pres.pdf', 'https://echanges.dila.gouv.fr/OPENDATA/ACCO/%20DILA_ACCO_Presentation_20171212.pdf', 'DILA, fiche de la base ACCO, 12 décembre 2017', "au fur et à mesure de leur envoi par la"),
 ('S17', 'Texte intégral au format docx ou odt', 'pres.pdf', 'https://echanges.dila.gouv.fr/OPENDATA/ACCO/%20DILA_ACCO_Presentation_20171212.pdf', 'DILA, fiche de la base ACCO, 12 décembre 2017', "Le texte intégral au format docx ou odt"),
 ('S18', 'La base diffuse aussi modifications et suppressions', 'pres.pdf', 'https://echanges.dila.gouv.fr/OPENDATA/ACCO/%20DILA_ACCO_Presentation_20171212.pdf', 'DILA, fiche de la base ACCO, 12 décembre 2017', "leur suppression"),
 ('S19', 'Accords de branche étendus sur Légifrance', 'modalites-de-depot-dextension-et-de-diffusion-des-accords-interprofessionnels-et-de-branche.html', 'https://code.travail.gouv.fr/fiche-ministere-travail/modalites-de-depot-dextension-et-de-diffusion-des-accords-interprofessionnels-et-de-branche', 'Ministère du travail, fiche', "Le texte des conventions collectives de branche nationales étendues ainsi que leurs avenants et annexes sont disponibles sur le"),
 ('S20', 'Accords de branche non étendus au bulletin officiel', 'modalites-de-depot-dextension-et-de-diffusion-des-accords-interprofessionnels-et-de-branche.html', 'https://code.travail.gouv.fr/fiche-ministere-travail/modalites-de-depot-dextension-et-de-diffusion-des-accords-interprofessionnels-et-de-branche', 'Ministère du travail, fiche', "les accords de branche non étendus sont consultables dans le bulletin officiel des conventions collectives"),
 ('S21', 'Périmètre de la base KALI', 'kalipres.pdf', 'https://echanges.dila.gouv.fr/OPENDATA/KALI/DILA_KALI_Presentation_20170824.pdf', 'DILA, fiche de la base KALI, 24 août 2017', "certaines conventions collectives nationales n'ayant pas fait l'objet d'une extension"),
]
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['repere', 'objet', 'source', 'url', 'date_de_consultation', 'passage', 'controle', 'page_enregistree']); ok = 0
    for r, o, fi, u, s, p in P:
        t = texte(fi) if os.path.exists(os.path.join(D, fi)) else ''; v = norm(p) in t; ok += v
        w.writerow([r, o, s, u, '2026-11-28', p, 'retrouvé par programme sur la page enregistrée' if v else 'NON RETROUVÉ', fi])
        if not v: print('NON RETROUVÉ', r, fi)
    for r, o, s, u, p in [
        ('S22', 'Fonction publique : publication par l’autorité signataire, régime distinct', 'Code général de la fonction publique, art. R. 226-4', 'https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000044416551/LEGISCTA000050548679', "L'autorité administrative ou territoriale signataire d'un accord procède à sa publication par voie numérique"),
        ('S23', 'Nombre d’accords affiché par Légifrance le jour de la consultation', 'Légifrance, liste des accords d’entreprise', 'https://www.legifrance.gouv.fr/liste/acco', '406934 résultat(s) trouvé(s)'),
        ('S24', 'Champs de recherche proposés par Légifrance', 'Légifrance, recherche dans le fonds des accords d’entreprise', 'https://www.legifrance.gouv.fr/search/acco?tab_selection=acco', 'Dans les titres ; Dans les contenus des textes ; Par date (signature, publication) ; Par SIRET - Raison sociale ; Par thème')]:
        w.writerow([r, o, s, u, '2026-11-28', p, 'relayé par un outil de lecture ; non contrôlé par programme (Légifrance refuse la requête directe)', ''])
print('passages contrôlés', ok, 'sur', len(P))
