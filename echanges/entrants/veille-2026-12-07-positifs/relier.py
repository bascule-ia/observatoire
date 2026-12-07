"""Résultats positifs publiés depuis le 07/11/2026 et absents de Bascule IA (demande de Clément du 07/12/2026 : « veille trop alarmiste »).
Copie de veille-2026-12-07-panel-ocde/relier.py. Pour chaque résultat : le gain ET sa limite ; « non mesuré » quand rien n'est mesuré.
Relie à SC-035, SC-100, SC-004, SC-118, SC-116. Aucune probabilité, aucun rang ni verdict changé (assertion). Idempotent.
Les pages sans signal affichent « Non renseignés » : la mention est retirée quand un signal arrive.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-07-positifs/relier.py
"""
import html, json, os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-07'
PAR = "Claude (Anthropic), recherche des résultats positifs demandée par Clément le 07/12/2026, par PR"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


LANCET = src('https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(26)01728-9/fulltext', 'Karolinska Institutet et hôpital universitaire Karolinska (équipe ScreenTrustMRI)',
             'ScreenTrustMRI : sélection par IA des femmes à qui proposer une IRM complémentaire après une mammographie négative (essai randomisé, NCT04832594)',
             '2026-11-30', 'secondaire',
             "The Lancet refuse la lecture automatique depuis le cloud : chiffres lus dans le compte rendu de CASRAI (02/12/2026) qui cite l'article et ses limites. "
             "Résultats intermédiaires déjà parus dans Nature Medicine (08/07/2024). À relire en source primaire.")
MARS = src('https://arxiv.org/abs/2511.21777', 'Gonzalo Mateo-Garcia, Itziar Irakulis-Loitxate, Manfredi Caltagirone et al.',
           'Artificial intelligence for methane detection: from continuous monitoring to verified mitigation (MARS-S2L)', '2026-11-25', 'primaire',
           "Résumé arXiv (v3, 24/04/2026) lu ; parution dans Environmental Science & Technology le 25/11/2026 (pubs.acs.org refuse la lecture automatique).")
OPENAI = src('https://github.com/openai/math/blob/main/history.md', 'OpenAI', 'openai/math : historique des résultats publiés (23/11, 24/11 et 04/12/2026)',
             '2026-12-04', 'primaire',
             "Historique lu. Résultats annoncés par OpenAI, ni relus par des pairs ni vérifiés par des spécialistes à cette date ; Lean ne couvre qu'une partie.")
I10X = src('https://i10x.ai/news/openai-smooth-4d-poincare-conjecture-exotic-four-spheres-lean', 'i10x', "Smooth 4D Poincaré Conjecture: OpenAI's Claim and Lean Proof",
           '2026-12-05', 'secondaire', "État de la vérification au 05/12/2026, 4 h 45 : aucune relecture de spécialiste publiée ; Lean et Comparator non lancés dans la demande de fusion.")
BOK = src('https://en.sedaily.com/economy/2026/11/17/two-in-three-korean-workers-now-use-ai-saving-37-hours-a', 'Banque de Corée, équipe de recherche sur l\'emploi (via Seoul Economic Daily et Aju Press)',
          'AI Diffusion and Productivity Effects: Wider, More Efficient, but Still Shallow', '2026-11-17', 'secondaire',
          "Rapport original non lu (en coréen) ; chiffres recoupés dans deux articles du 17/11/2026 (Seoul Economic Daily, traduit par IA, et Aju Press).")
BID = src('https://www.iadb.org/en/knowledge-resources/research-idb?id=2010&lang=en', 'Banque interaméricaine de développement (BID)',
          'From Digitalization to Artificial Intelligence: Turning Promises into Productivity (rapport phare 2026)', '2026-11-16', 'secondaire',
          "iadb.org refuse la lecture automatique : chiffres lus dans la presse du 16/11/2026 (Bloomberg Línea, Noticias SIN). À relire en source primaire.")
MOES = src('https://www.moes.gov.in/static/uploads/2026/08/5627acbd36e6772fb8f77a3e92964f51.pdf', "Ministère indien des Sciences de la Terre (Jitendra Singh, réponse écrite au Lok Sabha)",
           'Parliament Question: AI-Based Early Warning System', '2026-08-12', 'primaire',
           "PDF lu. Antérieur à la fenêtre du 07/11 mais absent de la base ; ajouté pour la mousson 2026.")

AJOUTS = {
    'SC-035': {
        'signals': [
            "2026-12-07 · Mesuré (essai randomisé, Suède, 59 810 femmes) : un score d'IA lu sur des mammographies négatives repère 7,6 % de femmes à haut risque ; "
            "chez celles tirées au sort pour une IRM complémentaire, les cancers découverts trop tard tombent de 26,1 à 4,8 pour 1 000 en 27 mois. "
            "— ScreenTrustMRI, The Lancet (30/11/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · Limites : un seul centre, 32 % des femmes invitées ont accepté, aucun effet encore mesuré sur la mortalité ni sur les coûts ; l'outil "
            "n'a pas d'autorisation clinique et deux investigateurs détiennent des parts de la société qui le développe. — ScreenTrustMRI, The Lancet (30/11/2026)",
        ],
        'sources': [LANCET],
    },
    'SC-100': {
        'signals': [
            "2026-12-07 · Mesuré (système en service) : un modèle d'IA qui lit les images satellites publiques a envoyé 2 776 alertes de fuites de méthane "
            "dans 25 pays ; six gros émetteurs persistants ont été colmatés et vérifiés, dont un site algérien qui rejetait environ 27 000 t de méthane par an "
            "depuis au moins dix ans. — Mateo-Garcia et al., MARS-S2L, Environmental Science & Technology (25/11/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · Limites : 78 % des panaches repérés sur des sites jamais vus, 8 % de fausses alertes ; six colmatages vérifiés pour 2 776 alertes, car "
            "détecter ne réduit rien si l'exploitant ou l'État n'agit pas. Effet sur le climat à l'échelle mondiale : non mesuré. — MARS-S2L (25/11/2026)",
        ],
        'sources': [MARS],
    },
    'SC-004': {
        'signals': [
            "2026-12-07 · Déclaré, non vérifié : en deux semaines, OpenAI annonce qu'un modèle interne a résolu plusieurs problèmes ouverts de mathématiques et "
            "d'informatique théorique : programmation linéaire en temps fortement polynomial (9e problème de Smale), VP différent de VNP, exposant de la "
            "multiplication de matrices, et des « sphères exotiques » qui réfuteraient la conjecture de Poincaré lisse en dimension 4. Si ces résultats tiennent, "
            "des outils d'optimisation utilisés partout (logistique, énergie, planification) en profiteraient. — OpenAI, dépôt openai/math (23/11, 24/11 et 04/12/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · Aucune relecture par des spécialistes publiée au 05/12/2026 ; la preuve Lean des sphères exotiques ne couvre que l'existence, avec un "
            "argument différent des articles, et n'avait pas été compilée dans la demande de fusion. Un résultat annoncé par un laboratoire n'est pas une "
            "découverte établie : à suivre jusqu'à la relecture. — i10x (05/12/2026) ; OpenAI, openai/math",
        ],
        'sources': [OPENAI, I10X],
    },
    'SC-118': {
        'signals': [
            "2026-12-07 · Corée, mesuré par enquête (16 342 actifs, août-sept. 2026) : 66,5 % utilisent l'IA générative au travail (51,8 % un an plus tôt, "
            "43 % aux États-Unis) ; le temps de travail économisé passe de 3,8 % à 9,2 %, soit 3,7 heures sur une semaine de 40 heures. — Banque de Corée, "
            "AI Diffusion and Productivity Effects (17/11/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · Temps gagné n'est pas production gagnée : corrélation de 0,08 entre heures économisées et volume de travail, de 0,09 avec la qualité ; "
            "selon l'équipe de la Banque de Corée, la productivité globale des facteurs ne monte pas de façon visible. Le gain de production de 2,6 % est "
            "hypothétique. — Banque de Corée (17/11/2026)",
        ],
        'sources': [BOK],
    },
    'SC-116': {
        'signals': [
            "2026-12-07 · Amérique latine, modélisé : avec une adoption large, l'IA ajouterait jusqu'à 5,1 % au PIB régional en dix ans (scénario le plus "
            "favorable), avec +2,3 % de productivité et +4,2 % de salaires en moyenne. — BID, rapport phare From Digitalization to AI (16/11/2026)",
            "2026-12-07 · Inde, déployé : pour la mousson 2026, des prévisions locales de début de mousson issues d'un modèle hybride IA-physique ont été "
            "envoyées par SMS à environ 52,8 millions d'agriculteurs dans 15 États et un territoire. — Ministère indien des Sciences de la Terre, réponse au "
            "Lok Sabha (12/08/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · Près de 80 % des entreprises latino-américaines utilisent l'IA, mais 23 % seulement en voient l'effet dans leurs comptes et 6 % un "
            "changement profond ; le gain suppose que les travailleurs passent vers des tâches en croissance. — BID (16/11/2026), lu dans la presse",
            "2026-12-07 · Non mesuré : le ministère indien écrit qu'aucune évaluation chiffrée n'a encore été faite de la contribution de ces prévisions par IA à "
            "la réduction des pertes de vies, de biens et de revenus. — Ministère indien des Sciences de la Terre (12/08/2026)",
        ],
        'sources': [BID, MOES],
    },
}
VIDE = '<p class="fnote">Non renseignés. Cette absence ne confirme pas le scénario.</p>'
TITRES = {'signals': ('Signaux à surveiller', 'Signals to watch'), 'counterevidence': ('Éléments contradictoires', 'Counterevidence')}


def page(f, aj):
    if not os.path.exists(f):
        return False
    h = open(f, encoding='utf-8').read(); h0 = h
    for champ, titres in TITRES.items():
        for t in titres:
            tag = '<h3>%s</h3>' % t
            if tag not in h:
                continue
            bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in aj[champ] if html.escape(v, quote=True) not in h)
            if not bloc:
                continue
            i = h.find(tag) + len(tag)
            if h.startswith(VIDE, i):
                h = h[:i] + h[i + len(VIDE):]
            fin = min([x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0])
            h = h[:fin] + bloc + h[fin:]
    if h != h0:
        open(f, 'w', encoding='utf-8').write(h)
    return h != h0


def main():
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    avant = {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
    fait = []
    for sid, aj in AJOUTS.items():
        e = E[sid]
        if aj['signals'][0] in e['signals']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(s for s in aj['sources'] if s['url'] not in urls)
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (résultats positifs depuis le 07/11/2026)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': "SC-035, 100, 004, 118, 116 : résultats positifs publiés depuis le 07/11/2026 (ScreenTrustMRI, méthane MARS-S2L, "
                                             "mathématiques annoncées par OpenAI, Banque de Corée, BID, mousson indienne), chacun avec sa limite. Aucune probabilité changée."
                                  })
        assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, aj in AJOUTS.items() for rel in ('scenarios/', 'en/scenarios/')
             if page(CAP + 'bascule-ia/dist/' + rel + sid.lower() + '.html', aj)]
    print('fait :', fait, 'pages :', pages)


if __name__ == '__main__':
    main()
