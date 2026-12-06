"""6/12/2026 : publicité dans ChatGPT. Vérification d'un mème partagé par Clément (« le chiffre de 3 milliards de dollars par an
a été calculé en multipliant une journée par 365 »).
Lu en source primaire : annonce d'OpenAI « ChatGPT Ads expands across Europe » (18 août 2026, mise à jour du 31 août) ; lu dans la presse
professionnelle : Adweek (4 décembre 2026), qui rapporte les propos de Sarah Friar, directrice financière d'OpenAI, au sommet Axios AI+
du 3 décembre 2026. Ajoute DOC-VEI-0392 et DOC-VEI-0393, sept grandeurs contrôlées mot pour mot, deux liens à l'événement EVP-PMC2-A1,
deux liens à des scénarios (SC-093, SC-115) et leurs signaux.
Aucune probabilité, aucun état d'événement, aucun rang ni verdict modifié : EVP-PMC2-A1 paraît réalisé depuis fin août 2026 ;
son passage à « constaté avant l'estimation » attend l'accord de Clément. Idempotent.
Usage, depuis la racine du dépôt :
python3 -I echanges/entrants/veille-2026-12-06-pub-chatgpt/integrer_pub_chatgpt.py --openai <page.html> --adweek <page.html> [--ecrire]
"""
import argparse, csv, hashlib, html, io, json, os, re

D = '2026-12-06'
FAM = 'PUB-CHATGPT-2026-12-06'
PAR = "Claude (Anthropic), vérification demandée par Clément le 06/12/2026, par PR"
URL_OA = 'https://openai.com/index/chatgpt-ads-expands-across-europe/'
URL_AW = 'https://www.adweek.com/media/chatgpt-ads-hit-a-3b-run-rate-as-openais-growth-stalls/'
DOC_OA, DOC_AW = 'DOC-VEI-0392', 'DOC-VEI-0393'
SOURCE_AW = "ChatGPT Ads Hit a $3B Run Rate as OpenAI's Growth Stalls (Trishla Ostwal, Adweek, 2026-12-04 ; DOC-VEI-0393)"

VIDE = dict(doi='', acteurs_associes='', transcription='', conditions_reutilisation='', sha256_piece='', date_derniere_verification=D, familles_de_veille=FAM)
FICHES = [
    dict(VIDE, document=DOC_OA, titre='ChatGPT Ads expands across Europe (annonce, mise à jour du 31 août 2026)', auteurs='', institutions='OpenAI',
         date_publication='2026-08-18', url=URL_OA, type="annonce d'entreprise", langue='en', perimetre_geographique='31 pays européens, dont la France',
         methodologie='sans objet (annonce)', population_etudiee='Utilisateurs des offres gratuites (Free et Go) de ChatGPT ; annonceurs',
         conclusions_principales="[déclaré par une entreprise] Six mois après le test américain (février 2026), OpenAI ouvre la publicité dans ChatGPT à 31 pays européens, dont la France, la semaine suivant le 18 août 2026, d'abord par ses équipes, des agences et des partenaires techniques. | [déclaré] Mise à jour du 31 août 2026 : le libre-service (Ads Manager, ads.openai.com) est ouvert dans ces 31 pays. | [déclaré] Les annonces ne sont montrées qu'aux utilisateurs des offres Free et Go ; Plus, Pro et Enterprise restent sans publicité.",
         limites_methodologiques="Annonce de l'éditeur : la diffusion effective en France n'est pas mesurée par un tiers dans cette pièce.",
         incertitudes='', sources_contradictoires='', scenarios_associes='', statut_acces='acquis (lu en entier)'),
    dict(VIDE, document=DOC_AW, titre="ChatGPT Ads Hit a $3B Run Rate as OpenAI's Growth Stalls", auteurs='Trishla Ostwal', institutions='Adweek',
         date_publication='2026-12-04', url=URL_AW, type='article de presse professionnelle', langue='en', perimetre_geographique='mondial (OpenAI)',
         methodologie="Propos de Sarah Friar, directrice financière d'OpenAI, au sommet Axios AI+ (San Francisco, jeudi 3 décembre 2026), et chiffres de revenu rapportés par la presse.",
         population_etudiee='OpenAI (publicité dans ChatGPT, revenu total)',
         conclusions_principales="[déclaré par une entreprise] La publicité dans ChatGPT, lancée en février 2026, atteint 3 milliards de dollars en rythme annualisé ; Sarah Friar précise que le chiffre est annualisé à partir des dépenses d'une seule journée, le Cyber Monday (30 novembre), et qu'il « faudra un peu de temps » pour que ce rythme devienne stable. | [déclaré] Environ quatre mois plus tôt (31 août 2026), OpenAI annonçait 1 milliard de dollars annualisé ; plus de 100 000 annonceurs ont utilisé la plateforme. | [rapporté par la presse] OpenAI termine novembre à environ 50 milliards de dollars de revenu annualisé, à peu près comme deux mois plus tôt, près de 20 % sous sa prévision interne du quatrième trimestre.",
         limites_methodologiques="Un rythme annualisé n'est pas un revenu encaissé ; celui de 3 milliards repose sur une journée de pointe (environ 8,2 millions de dollars × 365, calcul de l'observatoire). Article en partie réservé aux abonnés : seule la partie publique est lue. Le chiffre de 50 milliards vient de sources anonymes (Wall Street Journal, repris par TechCrunch le 4/12/2026), pas de comptes audités.",
         incertitudes="Le palier de 2 milliards annualisés, cité par S. Friar (« moins d'un mois » avant le Cyber Monday), n'a pas été annoncé séparément. Le nombre de pays varie entre 89 et 90 dans l'article.",
         sources_contradictoires="Un mème diffusé début décembre 2026 présente le calcul comme un aveu ; c'est S. Friar elle-même qui a donné la base d'une journée (« I don't want to oversell it », selon TechCrunch, 4/12/2026).",
         scenarios_associes='SC-093 | SC-115', statut_acces='partiel (partie publique de l\'article, suite réservée aux abonnés)'),
]
QUANTI = [
    dict(document=DOC_OA, grandeur="Pays européens où la publicité dans ChatGPT est ouverte (dont la France)", valeur='31', unite='pays', territoire='Europe', periode='à partir de fin août 2026',
         nature='déclaré par une entreprise', passage='Next week, ChatGPT Ads will expand to 31 European countries, including Germany, France, Spain, Italy, Sweden, Norway, Denmark, the Netherlands, and Austria.', piece='openai'),
    dict(document=DOC_OA, grandeur="Ouverture du libre-service publicitaire de ChatGPT (Ads Manager) dans ces 31 pays", valeur='ouvert', unite='', territoire='Europe', periode='31 août 2026',
         nature='déclaré par une entreprise', passage='Self-service access to ChatGPT Ads through Ads Manager is now available across the 31 European markets announced below.', piece='openai'),
    dict(document=DOC_AW, grandeur="Revenu publicitaire de ChatGPT en rythme annualisé, calculé sur une seule journée (Cyber Monday)", valeur='3', unite='milliards de dollars par an (annualisé)', territoire='mondial', periode='30 novembre 2026',
         nature='déclaré par une entreprise', passage='recently hit $3 billion in annualized revenue, OpenAI CFO Sarah Friar said during Axios’ AI+ Summit in San Francisco on Thursday', piece='adweek'),
    dict(document=DOC_AW, grandeur="Revenu publicitaire de ChatGPT en rythme annualisé, palier précédent", valeur='1', unite='milliards de dollars par an (annualisé)', territoire='mondial', periode='fin août 2026',
         nature='déclaré par une entreprise', passage='That comes about four months after OpenAI said it hit $1 billion in annualized revenue', piece='adweek'),
    dict(document=DOC_AW, grandeur="Annonceurs ayant utilisé la publicité dans ChatGPT", valeur='plus de 100 000', unite='annonceurs', territoire='mondial', periode='début décembre 2026',
         nature='déclaré par une entreprise', passage='more than 100,000 advertisers have used the platform', piece='adweek'),
    dict(document=DOC_AW, grandeur="Revenu total d'OpenAI en rythme annualisé", valeur='environ 50', unite='milliards de dollars par an (annualisé)', territoire='mondial', periode='fin novembre 2026',
         nature='rapporté par la presse (sources anonymes)', passage='OpenAI ended November at about $50 billion in annualized revenue, roughly where it was two months earlier.', piece='adweek'),
    dict(document=DOC_AW, grandeur="Écart du revenu d'OpenAI à sa prévision interne du quatrième trimestre", valeur='près de -20', unite='%', territoire='mondial', periode='fin novembre 2026',
         nature='rapporté par la presse (sources anonymes)', passage='nearly 20% below its fourth-quarter revenue outlook', piece='adweek'),
]
CONTROLES_SUPPL = [('openai', 'ads will be shown only to users on the Free and Go plans'), ('openai', 'Originally published on August 18, 2026'),
                   ('adweek', 'Friar said the figure was annualized from ad spending on Cyber Monday, one of the busiest days of the year for retail advertising.'),
                   ('adweek', '“It will take a bit for that to become a steady run rate,” she said.'), ('adweek', 'ChatGPT’s ad business, which launched in February')]
EVENEMENTS = [
    dict(document=DOC_OA, evenement='EVP-PMC2-A1', lien='mesure_directe', grandeur='Publicité dans ChatGPT ouverte aux annonceurs en France', valeur='oui, depuis fin août 2026 (libre-service le 31 août)',
         passage='Next week, ChatGPT Ads will expand to 31 European countries, including Germany, France, Spain, Italy',
         explication="L'annonce d'OpenAI du 18 août 2026 (mise à jour du 31 août) nomme la France parmi 31 pays : le critère de l'événement paraît atteint dès fin août 2026, avant l'estimation du 27 novembre (60 %), dont la référence PUB-PMC-004 disait « la France et l'UE ne sont pas nommées ». Si Clément le valide, passer l'événement à « constaté avant l'estimation » (chiffre à l'historique, hors mesure de réussite), comme EVP-PD1-E1. État et probabilité inchangés dans ce lot.", date=D),
    dict(document=DOC_AW, evenement='EVP-PMC2-A1', lien='contexte', grandeur="Revenu publicitaire de ChatGPT en rythme annualisé (une journée)", valeur='3 milliards de dollars',
         passage='Friar said the figure was annualized from ad spending on Cyber Monday',
         explication="Ordre de grandeur mondial de la publicité dans un assistant d'IA ; chiffre annualisé sur une journée de pointe, pas un revenu encaissé ; aucune part française publiée.", date=D),
]
LIENS = [
    dict(document=DOC_AW, scenario='SC-115', lien='documente', explication="Revenu annualisé d'OpenAI à peu près stable à 50 milliards de dollars sur deux mois, près de 20 % sous sa prévision du quatrième trimestre (sources anonymes rapportées par la presse) : un cas d'écart entre revenus attendus et constatés, mécanisme décrit par le scénario ; une entreprise, deux mois, pas une tendance."),
    dict(document=DOC_AW, scenario='SC-093', lien='documente', explication="Le chiffre public de 3 milliards de dollars annualisés pour la publicité de ChatGPT repose sur une seule journée (Cyber Monday), précisé par la directrice financière elle-même ; illustre la fragilité des indicateurs annualisés qui soutiennent les valorisations, sans mesurer de bulle."),
]
SIGNAUX = {
    'SC-115': ["2026-12-06 · Rapporté par la presse : OpenAI termine novembre 2026 à environ 50 milliards de dollars de revenu annualisé, à peu près comme deux mois plus tôt, près de 20 % sous sa prévision interne du quatrième trimestre (sources anonymes, pas de comptes audités). — " + SOURCE_AW],
    'SC-093': ["2026-12-06 · Déclaré : la publicité dans ChatGPT atteint « 3 milliards de dollars annualisés » le 30 novembre 2026, un chiffre calculé sur la seule journée du Cyber Monday (environ 8,2 millions de dollars × 365) ; la directrice financière d'OpenAI dit elle-même ne pas vouloir le survendre. Palier précédent : 1 milliard fin août 2026. — " + SOURCE_AW],
}
TITRES = ('Signaux à surveiller', 'Signals to watch')


def texte(f):
    t = open(f, encoding='utf-8', errors='ignore').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))


def lire_csv(f):
    src = open(f, encoding='utf-8', newline='').read()
    return next(csv.reader(io.StringIO(src), delimiter=';')), list(csv.DictReader(io.StringIO(src), delimiter=';'))


def ecrire_csv(f, champs, lignes):
    with open(f, 'w', encoding='utf-8', newline='') as h:
        w = csv.DictWriter(h, fieldnames=champs, delimiter=';', lineterminator='\r\n'); w.writeheader(); w.writerows(lignes)


def page(f, ajouts):
    h = open(f, encoding='utf-8').read(); h0 = h
    for t in TITRES:
        tag = '<h3>%s</h3>' % t
        if tag not in h:
            continue
        bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in ajouts if html.escape(v, quote=True) not in h)
        if bloc:
            i = h.find(tag) + len(tag)
            fin = min(x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0)
            h = h[:fin] + bloc + h[fin:]
    if h != h0:
        open(f, 'w', encoding='utf-8').write(h)
    return h != h0


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--openai', required=True); ap.add_argument('--adweek', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
    pieces = {'openai': texte(a.openai), 'adweek': texte(a.adweek)}
    controles = [(q['piece'], q['passage']) for q in QUANTI] + CONTROLES_SUPPL + [('openai' if e['document'] == DOC_OA else 'adweek', e['passage']) for e in EVENEMENTS]
    for p, s in controles:
        assert s in pieces[p], s
    print('passages retrouvés :', len(controles))
    if not a.ecrire:
        return
    K = R + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    if any(d['document'] in (DOC_OA, DOC_AW) for d in k['documents']):
        print('déjà intégré'); return
    assert all(d['document'] < DOC_OA for d in k['documents'] if d['document'].startswith('DOC-VEI-')), 'identifiant déjà pris : choisir le suivant'
    E = R + 'dist/exports-v13/'
    qs = [{x: v for x, v in q.items() if x != 'piece'} for q in QUANTI]
    for q in qs:
        q['passage_verifie'] = 'oui'
    for t, ajout in (('documents', FICHES), ('donnees_quantitatives', qs), ('documents_scenarios', LIENS), ('documents_evenements', EVENEMENTS)):
        c, l = lire_csv(E + t + '.csv'); l += [{x: r.get(x, '') for x in c} for r in ajout]; ecrire_csv(E + t + '.csv', c, l)
    fichiers = json.load(open(E + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(E + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t in ('documents', 'donnees_quantitatives', 'documents_scenarios', 'documents_evenements'):
        n = len(lire_csv(E + t + '.csv')[1])
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = n
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(n)
    json.dump(fichiers, open(E + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(E + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    k['documents'] += FICHES; k['donnees_quantitatives'] += qs; k['documents_scenarios'] += LIENS; k['documents_evenements'] += EVENEMENTS
    if FAM not in k['meta'].get('familles', [FAM]):
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': D, 'famille': FAM, 'objet':
        "Publicité dans ChatGPT : annonce européenne d'OpenAI (DOC-VEI-0392, France incluse depuis fin août 2026) et chiffre de 3 milliards de dollars annualisés sur une journée (DOC-VEI-0393).",
        'controle_des_passages': {'passage retrouvé': len(controles)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8')); S = {e['id']: e for e in data['entries']}
    avant = {i: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for i, e in S.items()}
    for sid, sig in SIGNAUX.items():
        e = S[sid]
        e['signals'] += sig
        e['secondary_sources'].append({'url': URL_AW, 'author': 'Trishla Ostwal (Adweek)', 'title': FICHES[1]['titre'], 'date': '2026-12-04',
                                       'reading': 'presse professionnelle', 'consulted': D, 'note': 'Vérification du 6 décembre 2026 (DOC-VEI-0393) : documente le scénario, sans le trancher. Fiche : exports-v13/documents.csv.'})
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, secondary_sources (publicité ChatGPT, revenu OpenAI)'})
    data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                              'summary': 'SC-093 et SC-115 : chiffre publicitaire de ChatGPT annualisé sur une journée et revenu d\'OpenAI stable à 50 milliards de dollars annualisés reliés. Aucune probabilité changée.'})
    assert avant == {i: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for i, e in S.items()}
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, sig in SIGNAUX.items() for rel in ('scenarios/', 'en/scenarios/') if page(R + 'dist/' + rel + sid.lower() + '.html', sig)]
    json.dump({'pieces': {'openai': URL_OA, 'adweek': URL_AW}, 'lues_le': D,
               'sha256_texte_normalise': {p: hashlib.sha256(t.encode('utf-8')).hexdigest() for p, t in pieces.items()},
               'passages_retrouves': [s for _, s in controles]},
              open(os.path.dirname(os.path.abspath(__file__)) + '/CONTROLE.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('écrit ; pages :', pages)


if __name__ == '__main__':
    main()
