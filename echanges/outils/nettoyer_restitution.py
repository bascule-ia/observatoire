"""Sépare le discours de restitution des métadonnées du chantier.
Les données et les archives restent intactes ; seuls les gabarits visibles changent.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]

def nettoyer_explorateur(html):
    if 'function nomActeurLecteur(' not in html:
        html=html.replace('function render(){', "function nomActeurLecteur(n){return /^titulaire[s]? non vérifié/i.test(n||'')?'Titulaire non confirmé':n==='non applicable'?'':n}\nfunction attributionLecteur(t){return /^par construction/i.test(t||'')?'L’événement concerne un usage de l’IA ; son effet n’est pas mesuré ici.':t}\nfunction render(){",1)
    html=html.replace('esc(a.n)', 'esc(nomActeurLecteur(a.n))')
    html=html.replace("esc(e.attr||'Non renseignée')", "esc(attributionLecteur(e.attr)||'Non renseignée')")
    start = html.find('  // couverture')
    end = html.find("  $('#c1').innerHTML", start)
    if start >= 0 and end > start:
        html = html[:start] + "  $('#cov').innerHTML='';\n" + html[end:]
    changes = {
        'décrit · sans événement daté propre': 'Probabilité non estimée',
        'Événement à définir': 'Probabilité non estimée',
        'Aucun événement daté n’est estimé pour ce chemin dans le référentiel. Ci-dessous : ce qui concerne toute la pratique.': 'Les événements ci-dessous concernent l’ensemble de cette activité, pas ce chemin seul.',
        "more('gap:'+ch.id,'Ce qui manque')": "more('gap:'+ch.id,'Comprendre ce chemin')",
        "k=type==='gap'?'Chemin à compléter':'Chemin possible'": "k='Chemin possible'",
        '<h3>Ce qui manque</h3><p>Le référentiel V13 décrit ce chemin et la décision qui l’oriente, mais ne lui associe encore aucun événement daté : pas de seuil, pas d’échéance, donc pas de probabilité. Aucune n’est inventée ici.</p><p>Pour le compléter : définir un événement observable propre à ce chemin (indicateur, seuil, population, échéance, critère de constat), puis l’estimer et le sourcer comme les 216 autres.</p><h3>En attendant, ce qui concerne toute la pratique</h3>': '<h3>Probabilité non estimée</h3><p>Aucune probabilité n’est disponible pour ce chemin. Les événements suivants concernent l’ensemble de cette activité ; leurs probabilités ne sont pas celles de ce chemin.</p><h3>Événements liés à cette activité</h3>',
        'sans événement daté propre': 'probabilité non estimée',
        'statut non relu': 'niveau de preuve non établi',
        'statut de preuve non relu': 'niveau de preuve non établi',
        'Grandeur retenue après audit': 'Ce que l’on sait de l’ampleur',
        'Non établie dans les pièces': 'Non établie par les données disponibles',
        'non auditée': 'à interpréter avec prudence',
        ' (non auditées)': '',
        'Scénario du référentiel prospectif : présélection à auditer, sans probabilité calibrée. Il éclaire la pratique ; il ne remplace pas un événement daté.': 'Ce scénario éclaire une possibilité. Aucune probabilité calibrée ne lui est associée.',
        'Ce libellé figure parmi les conséquences du corpus, mais il dit ce que la mesure ne permet pas de savoir ; il ne décrit ni un bénéfice ni un risque. Il est donc affiché à part. Ce classement est une proposition d’affichage à valider ; le corpus n’est pas modifié.': 'Cette limite indique ce que les données ne permettent pas de conclure. Elle ne constitue ni un bénéfice ni un risque.',
        'Ce libellé mêle un risque possible et une limite de preuve ; il est conservé parmi les risques.': 'Ce risque reste incertain : les données disponibles ne permettent pas de le mesurer.',
        'Aucune fiche de conséquence approfondie pour cet événement à ce jour.': 'Les conséquences de cet événement ne sont pas établies par les données disponibles.',
        'Lien non reproduit : le contrôle des secrets du dépôt prend cette adresse publique pour une clé (arbitrage en attente). Chercher la source par son organisme et son libellé.': 'Lien indisponible. La source reste identifiable par son titre et son organisme.',
        " <span class=\"code\">${esc(s.o)}</span>": '',
        '<p class="code" style="margin-top:16px">${esc(e.id)}</p>': '',
        "${pl(f.pj.length,'passage ajouté')} (vérification)": 'Extraits des sources',
        "${x.f?' · '+esc(x.f):''}": '',
        'Les noms et rôles n’ont pas tous été revérifiés : une relecture partielle est en cours. Ce rôle indique une capacité d’action. Il ne prouve ni soutien au scénario ni faute personnelle.': 'Les informations sur les titulaires sont datées. Un rôle indique une capacité d’action, pas un soutien au scénario ni une faute personnelle.',
        'Titulaires différents selon les lots :': 'Les sources mentionnent des titulaires différents :',
        "${pl(a.alt.length,'autre ligne')} pour ce rôle": 'Autres informations sur ce rôle',
        "${esc(y.lot)} · ${esc(y.th)} · vérifié le ${esc(y.v)}": "${esc(y.th)} · information datée du ${esc(y.v)}",
    }
    for old,new in changes.items():
        html = html.replace(old,new)
    html = re.sub(r'<h3>Provenance de cette fiche</h3><p class="lim">.*?</p>', '', html)
    return re.sub(r'(?m)^[ \t]+$', '', html)

def nettoyer_documents():
    for p in (ROOT/'dist').rglob('*.html'):
        html=p.read_text(encoding='utf-8')
        if 'data-bascule-page=' not in html:
            continue
        html=re.sub(r'<details class="bascule-relecture">.*?</details>', '', html, flags=re.S)
        html=re.sub(r"const note=document.createElement\('p'\);note.className='note source-snapshot';note.textContent='Parcours corrigés.*?document.querySelector\('header'\).after\(note\);", '', html)
        if p.name=='consequences-documentees.html':
            html=re.sub(r'<p>Audit du 28 novembre 2026.*?</p>', '<p>Comparez les effets possibles de l’IA, les personnes concernées et ce que les données permettent réellement de mesurer.</p>', html, count=1)
            html=re.sub(r'<p>Les corrections sont une lecture consultative de Claude.*?</p>', '<p>Les analyses sont assistées par IA. Le niveau de preuve et les limites sont indiqués pour chaque conséquence.</p>', html, count=1)
        html=re.sub(r'<p class="code">(?:PARCOURS-|TH-|EVT-|EVP-)[^<]*</p>', '', html)
        html=html.replace('La relecture du corpus se poursuit. ', '')
        html=html.replace('Conséquences : mesures auditées et douze fiches approfondies', 'Conséquences : données, sources et limites')
        html=html.replace('Support de discussion, 27 novembre 2026. Lecture de gauche à droite ; faites défiler horizontalement.', 'Explorez chaque parcours de gauche à droite en faisant défiler les colonnes.')
        html=html.replace('Audit des mesures et limites', 'Sources et limites des mesures')
        html=html.replace('Lecture des conséquences corrigée le 28 novembre 2026', 'Conséquences et données disponibles')
        html=html.replace('Les valeurs écartées restent dans l’export historique et le journal de l’audit. Leur retrait de la présentation ne révise pas la probabilité.', '')
        html=html.replace('Définition et probabilité historiques conservées. Ces réserves limitent leur interprétation ; aucune définition de remplacement n’est adoptée.', 'Ces limites doivent être prises en compte pour interpréter la probabilité.')
        p.write_bytes(html.encode('utf-8'))

    # Ces fichiers créent des blocs après le chargement des pages historiques.
    path=ROOT/'dist/consequences-lecture.js'
    js=path.read_text(encoding='utf-8')
    js=js.replace('Audit des mesures et limites','Sources et limites des mesures')
    js=js.replace('Lecture des conséquences corrigée le 28 novembre 2026','Conséquences et données disponibles')
    js=js.replace('Définition et probabilité historiques conservées. Ces réserves limitent leur interprétation ; aucune définition de remplacement n’est adoptée.','Ces limites doivent être prises en compte pour interpréter la probabilité.')
    js=js.replace('<p class="fine">Les valeurs écartées restent dans l’export historique et le journal de l’audit. Leur retrait de la présentation ne révise pas la probabilité.</p><a href="audit-consequences/audit/JOURNAL-AVANT-APRES.csv">Journal des grandeurs</a>','')
    path.write_bytes(js.encode('utf-8'))
    path=ROOT/'dist/fiches-consolidees-lecture.js'
    js=path.read_text(encoding='utf-8')
    js=js.replace("(a.verdict==='à préciser'?'À préciser : ':'Rôle corrigé : ')","'Limite : '")
    js=re.sub(r"'<p class=\"fine\">'\+esc\(p.total\).*?esc\(F.meta.lecture\)\+'</p></div>'", "'</div>'", js)
    path.write_bytes(js.encode('utf-8'))

if __name__=='__main__':
    for path in (ROOT/'variantes/claude-2026-11-29/index.html', ROOT/'dist/index.html'):
        text=nettoyer_explorateur(path.read_text(encoding='utf-8'))
        path.write_bytes(text.encode('utf-8'))
    nettoyer_documents()
    print('Gabarits de restitution nettoyés ; données inchangées.')
