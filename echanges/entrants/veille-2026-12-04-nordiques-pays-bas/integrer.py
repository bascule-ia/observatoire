"""Pays nordiques et Pays-Bas : positions et mesures sur l'IA et le travail (4 décembre 2026).
Règle de Clément du 4/12/2026 : toute nouvelle donnée qui touche Bascule IA est intégrée, ancienne valeur gardée. Idempotent.
Lu à la source le 04/12/2026 : Humlum et Vestergaard (résumé RFBerlin DP 26078), ANE (page de l'enquête), SER (avis 25/03, PDF intégral),
Algemene Rekenkamer (page du rapport du 16/10/2024), Vilna pour le Conseil nordique des ministres (PDF intégral), SDU (pacte danois).
Repris de sources secondaires, à relire : avis de l'Autoriteit Persoonsgegevens de juillet 2020 (toeslagen), bilan 2025 du pacte danois (DI Digital, page refusée).
Non intégrés : KI-milliarden norvégien (recherche, pas mesure du travail ; page officielle refusée), sommet syndical nordique 2026 (page retirée, erreur 410),
stratégies suédoise et finlandaise (ne servent aucun impact déjà présent).
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
S = CAP + 'docs/pro/bascule-ia/evaluation/sources.json'
V = CAP + 'docs/pro/bascule-ia/evaluation/scenarios.psv'
D = '2026-12-04'
PAR = "Claude (Anthropic), veille pays nordiques et Pays-Bas du 04/12/2026 (règle de Clément), par PR"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


HUMLUM = src('https://ideas.repec.org/p/crm/wpaper/26078.html', 'Anders Humlum, Emilie Vestergaard (RFBerlin)',
             'Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI', '2026', 'primaire',
             "Enquêtes d'adoption reliées aux registres administratifs danois (version 2025 : NBER w33777, 25 000 salariés) ; "
             "doubles différences ; effets sur salaires et heures nuls, au-delà de 2 % exclus deux ans après ChatGPT. Résumé lu, article à relire.")
DST = src('https://www.dst.dk/analysis/53014-large-language-models-and-the-danish-labour-market', 'Danmarks Statistik',
          'Large language models and the Danish labour market', '2024-02-08', 'primaire',
          "Exposition potentielle aux grands modèles de langage par métier, secteur, sexe et revenu ; capacité technique, pas usage.")
ANE = src('https://nordicengineers.org/2025/04/bridging-the-nordic-ai-readiness-gap/', 'Association of Nordic Engineers (ANE)',
          'Bridging the Nordic AI Readiness Gap', '2025-04', 'primaire',
          "Enquête de décembre 2024 auprès d'ingénieurs et professionnels nordiques ; taille d'échantillon non indiquée sur la page ; organisation syndicale.")
VILNA = src('https://www.norden.org/sites/default/files/2026-06/Vilna_The%20impact%20of%20AI%20on%20working%20life_pre_study%20report.pdf.pdf',
            'Vilna et Public Partner pour le Conseil nordique des ministres (Hedin, Fredriksson, Brunell)',
            'The impact of AI on working life — pre-study for a forthcoming call for proposals', '2026-04-30', 'primaire',
            "Revue documentaire, 1 280 résumés académiques, 12 entretiens d'experts.")
PACTE = src('https://www.sdu.dk/en/om-sdu/institutter-centre/imada_matematik_og_datalogi/nyt_fra_imada/ai-kompetencepagt',
            'Syddansk Universitet (SDU)', 'Denmark Launches New AI Skills Pact (AI-kompetencepagten)', '2024-12-05', 'primaire',
            "Objectif : renforcer les compétences en IA d'un million de Danois d'ici 2028 (entreprises, communes, syndicats). "
            "Bilan 2025 (314 000 formations, 9 sur 10 hors salariés des partenaires) lu dans un résumé de DI Digital, à relire.")
SER = src('https://www.ser.nl/-/media/ser/downloads/adviezen/2025/ai-en-werk.pdf', 'Sociaal-Economische Raad (SER)',
          'AI en werk. Samen naar een werkende toekomst met AI (advies 25/03)', '2025-05', 'primaire',
          "Avis des partenaires sociaux et experts au gouvernement néerlandais ; chiffres cités : CBS 2024, AWVN 2024, NEA 2022.")
REK = src('https://www.rekenkamer.nl/publicaties/rapporten/2024/10/16/focus-op-ai-bij-de-rijksoverheid', 'Algemene Rekenkamer',
          'Focus op AI bij de rijksoverheid', '2024-10-16', 'primaire',
          "Déclarations de 70 organisations de l'État central ; 433 systèmes d'IA.")
AP = src('https://nos.nl/artikel/2426009', 'NOS (reprise de l\'Autoriteit Persoonsgegevens, juillet 2020)',
         'Belastingdienst gebruikte omstreden software om fraude op te sporen vaker', '2022', 'a_relire',
         "Avis de l'autorité néerlandaise de protection des données repris par la presse et des lettres au Parlement ; texte de l'avis à relire.")

AJOUTS = {
    'SC-129': {
        'signals': [
            "2026-12-04 · Danemark : en reliant des enquêtes d'usage aux registres administratifs, aucun effet des agents conversationnels sur les salaires ni sur les heures enregistrées ; un effet supérieur à 2 % est exclu deux ans après ChatGPT, alors que la plupart des employeurs des métiers exposés ont lancé des usages. — Humlum et Vestergaard, RFBerlin DP 26078 (2026)",
        ],
        'counterevidence': [
            "2026-12-04 · Les connaissances manquent plus qu'elles n'existent : la revue commandée par le Conseil nordique des ministres juge les lacunes « substantielles », supérieures à l'état des connaissances, et la recherche nordique ne pèse qu'un peu moins de 10 % des travaux examinés. L'absence d'effet mesuré n'est pas une absence d'effet. — Vilna pour le Conseil nordique des ministres (avril 2026)",
        ],
        'sources': [HUMLUM, VILNA],
        'tracking': {'date': D, 'verdict': 'compatible',
                     'observation': ("Données de registres danoises : salaires et heures inchangés à plus de 2 % près deux ans après ChatGPT, "
                                     "mais tâches déjà réorganisées ; les lacunes de connaissance restent jugées supérieures aux acquis (revue nordique 2026)."),
                     'cap_indicator': None, 'source': 'https://ideas.repec.org/p/crm/wpaper/26078.html'},
    },
    'SC-117': {
        'signals': [
            "2026-12-04 · Danemark : le travail se transforme avant que les revenus ne bougent. Les employeurs ajoutent des tâches de production de contenu, de supervision et d'intégration de l'IA ; les utilisateurs passent vers des métiers mieux payés où l'IA compte davantage, trop peu nombreux pour changer la moyenne. — Humlum et Vestergaard, RFBerlin DP 26078 (2026)",
            "2026-12-04 · L'exposition danoise suit le niveau de qualification : juristes et enseignement supérieur en tête, métiers du bâtiment en queue ; les femmes et les hauts revenus sont plus exposés. Exposition technique, pas usage. — Danmarks Statistik (février 2024)",
            "2026-12-04 · Le Danemark répond par la formation : pacte public-privé pour renforcer les compétences en IA d'un million de Danois d'ici 2028 (entreprises, communes, syndicats). Bilan 2025 annoncé à 314 000 formations, surtout hors salariés des partenaires (chiffre à relire). — SDU (2024) ; DI Digital (avril 2026, résumé)",
        ],
        'counterevidence': [],
        'sources': [HUMLUM, DST, PACTE],
        'tracking': None,
    },
    'SC-137': {
        'signals': [
            "2026-12-04 · L'usage devance les règles : dans les pays nordiques, 59 % des ingénieurs et professionnels interrogés utilisent des outils d'IA, 23 % disent avoir des règles complètes au travail et 8 % se sentent assez formés (enquête syndicale de décembre 2024). — Association of Nordic Engineers (2025)",
            "2026-12-04 · Pays-Bas : 28 % des salariés disent avoir vu le contrôle de leur travail par de nouvelles technologies augmenter dans l'année (enquête NEA 2022) ; les auteurs ne peuvent pas dire quelle technologie ni s'il s'agit de management algorithmique. — SER, avis « AI en werk » (mai 2025)",
        ],
        'counterevidence': [],
        'sources': [ANE, SER],
        'tracking': None,
    },
    'SC-126': {
        'signals': [
            "2026-12-04 · Pays-Bas, État central : 433 systèmes d'IA déclarés par 70 organisations ; pour plus de la moitié, bénéfices et risques n'ont pas été mis en balance ; 5 % seulement figurent au registre public des algorithmes ; pour 35 % de ceux en service, on ignore s'ils tiennent leurs promesses. — Algemene Rekenkamer (16/10/2024)",
            "2026-12-04 · Précédent néerlandais : le modèle de risque des allocations familiales (toeslagen) utilisait la nationalité pour choisir les dossiers à contrôler ; l'autorité de protection des données l'a jugé illégal et discriminatoire en juillet 2020. Modèle de score, pas IA générative. — Autoriteit Persoonsgegevens (2020), repris par la NOS (à relire)",
        ],
        'counterevidence': [],
        'sources': [REK, AP],
        'tracking': {'date': D, 'verdict': 'compatible',
                     'observation': ("Administration néerlandaise : plus de la moitié des 433 systèmes d'IA sans mise en balance des risques, "
                                     "5 % au registre public (Cour des comptes, 2024) ; précédent toeslagen."),
                     'cap_indicator': None, 'source': 'https://www.rekenkamer.nl/publicaties/rapporten/2024/10/16/focus-op-ai-bij-de-rijksoverheid'},
    },
    'SC-130': {
        'signals': [
            "2026-12-04 · Pays-Bas : le conseil économique et social (patronat, syndicats, experts) demande de ne pas attendre, car « beaucoup des effets futurs seront déterminés par des choix faits maintenant » ; quatre recommandations : investir dans l'IA, mettre le travail digne au centre, apprendre ensemble, anticiper les effets de répartition. — SER, avis « AI en werk » (mai 2025)",
            "2026-12-04 · Pays nordiques : la revue commandée par le Conseil nordique des ministres propose d'étudier si la codétermination et la négociation collective s'activent face à l'IA, et comment risques et bénéfices se répartissent selon le sexe, l'âge, le diplôme, l'origine et la taille d'entreprise. — Vilna pour le Conseil nordique des ministres (avril 2026)",
        ],
        'counterevidence': [],
        'sources': [SER, VILNA],
        'tracking': None,
    },
}

CLES = {
    'nordiques-travail': {"title": "Humlum et Vestergaard (RFBerlin DP 26078, 2026) ; Danmarks Statistik (2024) ; ANE (2025) ; Conseil nordique des ministres, pré-étude Vilna (2026)",
                          "url": "https://ideas.repec.org/p/crm/wpaper/26078.html",
                          "scope": "Résumé, pages et PDF lus le 04/12/2026 ; article danois complet et bilan du pacte danois à relire",
                          "finding": "Danemark : salaires et heures inchangés à plus de 2 % près deux ans après ChatGPT, tâches réorganisées ; pays nordiques : 59 % utilisent l'IA, 23 % ont des règles, 8 % se sentent formés ; lacunes de connaissance supérieures aux acquis."},
    'pays-bas-travail': {"title": "SER, avis « AI en werk » (mai 2025) ; Algemene Rekenkamer, Focus op AI bij de rijksoverheid (2024)",
                         "url": "https://www.ser.nl/-/media/ser/downloads/adviezen/2025/ai-en-werk.pdf",
                         "scope": "Avis du SER lu en entier, page du rapport de la Cour des comptes lue le 04/12/2026 ; avis toeslagen de 2020 à relire",
                         "finding": "Quatre recommandations du SER (investir, travail digne, apprendre, répartition) ; 433 systèmes d'IA dans l'État central, plus de la moitié sans mise en balance des risques, 5 % au registre public."},
}
PSV = {'117': ['nordiques-travail'], '129': ['nordiques-travail'], '126': ['pays-bas-travail'],
       '130': ['nordiques-travail', 'pays-bas-travail'], '137': ['nordiques-travail', 'pays-bas-travail']}


def main():
    data = json.load(open(P, encoding='utf-8'))
    fait = []
    for sid, a in AJOUTS.items():
        e = next(x for x in data['entries'] if x['id'] == sid)
        if a['signals'][0] in e['signals']:
            continue
        e['signals'] += a['signals']
        e['counterevidence'] += a['counterevidence']
        urls = {s['url'] for s in e['secondary_sources']}
        e['secondary_sources'] += [s for s in a['sources'] if s['url'] not in urls]
        quoi = 'signals, counterevidence, secondary_sources'
        if a['tracking']:
            e['tracking'].append(a['tracking']); quoi += ', tracking (suivi précédent gardé)'
        e['changes'].append({'date': D, 'by': PAR, 'what': quoi})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': ("Pays nordiques et Pays-Bas : SC-129, SC-117, SC-137, SC-126 et SC-130 enrichis (Humlum et Vestergaard, "
                                              "Danmarks Statistik, pacte danois, ANE, Conseil nordique des ministres, SER, Algemene Rekenkamer ; toeslagen à relire). "
                                              "Aucune probabilité changée.")})
        open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    t = open(S, encoding='utf-8').read()
    for cle, val in CLES.items():
        if '"%s"' % cle in t:
            continue
        i = t.index('    "acheter-construire":'); j = t.index('\n    }', i) + len('\n    }')
        t = t[:j] + ',\n    "%s": %s' % (cle, json.dumps(val, ensure_ascii=False)) + t[j:]
    json.loads(t)
    open(S, 'w', encoding='utf-8').write(t)
    lignes = open(V, encoding='utf-8').read().split('\n')
    for num, cles in PSV.items():
        k = next(n for n, l in enumerate(lignes) if l.startswith(num + '|'))
        for c in cles:
            if not lignes[k].split('|')[-1].split(',').count(c):
                lignes[k] += ',' + c
    open(V, 'w', encoding='utf-8').write('\n'.join(lignes))
    print('enrichis :', fait)


if __name__ == '__main__':
    main()
