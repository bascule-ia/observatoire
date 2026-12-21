"""21/12/2026 : première estimation de l'observatoire pour SC-005 « Explosion récursive » (jugement de Claude, révisable), demandée par
Clément le 21/12 (point de la semaine). La probabilité héritée (médiane d'experts de Müller et Bostrom, 50 % d'ici 2040) reste dans
`probability`, inchangée : l'estimation va dans un champ à part, `observatory_estimate`, avec événement vérifiable, probabilités par
horizon, raisons, ce qui ferait monter ou baisser, qui peut agir et liens. Rang, verdicts et probabilité héritée inchangés (assertion).
Pose aussi un bloc dans les pages FR et EN de SC-005. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-point-semaine/estimer_sc005.py [--ecrire]"""
import argparse, html, json, os

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')) + '/'
DATE = '2026-12-21'
PAR = "Claude (Anthropic), point de la semaine validé par Clément le 21/12/2026, par PR"
H = [('2027-12-31', 0.15, 'Fin 2027', 'End 2027'), ('2028-12-31', 0.30, 'Fin 2028', 'End 2028'),
     ('2030-12-31', 0.45, 'Fin 2030', 'End 2030'), ('2035-12-31', 0.60, 'Fin 2035', 'End 2035')]
T = {
 'event': ("D'ici la date indiquée, un évaluateur indépendant (METR, Epoch AI, un institut public de sécurité de l'IA…) établit que l'IA mène "
           "plus de la moitié de la R&D en IA d'au moins un laboratoire de pointe, et que l'indice de capacités de ce laboratoire progresse au "
           "moins trois fois plus vite que sa tendance 2024-2025 pendant douze mois de suite."),
 'event_en': ("By the date shown, an independent assessor (METR, Epoch AI, a public AI safety institute…) establishes that AI leads more than "
              "half of the AI R&D of at least one frontier lab, and that this lab's capabilities index grows at least three times faster than "
              "its 2024-2025 trend for twelve months in a row."),
 'why': ("Pourquoi ces chiffres : en 2026, l'IA mène déjà 26 % de la R&D d'Anthropic (moins de 1 % en février) et l'indice de capacités "
         "progresse environ deux fois plus vite que sa tendance (2,2 selon le laboratoire, 1,9 selon METR) ; le goût de recherche expérimental "
         "double tous les 3 mois sur un banc d'essai. Mais le gain de capacité par dollar baisse (Garicano et Imas : −69 %), doubler une équipe "
         "d'agents ne double pas la vitesse, et le calcul, l'électricité et les expériences réelles restent des goulots. Le seuil de trois fois "
         "est donc plausible sans être acquis, et il peut aussi être freiné volontairement."),
 'why_en': ("Why these figures: in 2026, AI already leads 26% of Anthropic's R&D (under 1% in February) and the capabilities index is growing "
            "about twice as fast as its trend (2.2 according to the lab, 1.9 according to METR); experimental research taste doubles every 3 "
            "months on a benchmark. But capability gained per dollar is falling (Garicano and Imas: −69%), doubling an agent team does not "
            "double its speed, and compute, electricity and real-world experiments remain bottlenecks. The threefold threshold is therefore "
            "plausible but not a given, and it can also be slowed on purpose."),
 'raise_if': ("Ce qui ferait monter : un évaluateur indépendant mesure plus de 2,5 fois la tendance ; la part de R&D menée par l'IA dépasse "
              "50 % dans un laboratoire ; le gain de capacité par dollar remonte ; un deuxième laboratoire publie des mesures comparables."),
 'raise_if_en': ("What would raise them: an independent assessor measures more than 2.5 times the trend; the share of R&D led by AI exceeds "
                 "50% in one lab; capability gained per dollar rises again; a second lab publishes comparable measurements."),
 'lower_if': ("Ce qui ferait baisser : la part de R&D menée par l'IA plafonne ; les évaluateurs ramènent l'accélération sous 1,5 fois ; une "
              "pénurie de calcul ou d'électricité ; un accord entre laboratoires ou une règle publique qui retarde l'usage interne des nouveaux modèles."),
 'lower_if_en': ("What would lower them: the share of R&D led by AI plateaus; assessors bring the acceleration back below 1.5 times; a "
                 "shortage of compute or electricity; an agreement between labs or a public rule that delays internal use of new models."),
 'actors': ("Qui peut agir : les laboratoires (publier la part de leur R&D menée par l'IA ; attendre avant d'utiliser un nouveau modèle pour "
            "leur propre recherche : 1 à 3 mois d'attente décalent le seuil de 3 à 9 mois selon les économistes d'Anthropic) ; les évaluateurs "
            "indépendants (mesurer à partir des modèles internes) ; les États (exiger la déclaration des modèles utilisés en interne, encadrer "
            "l'accès au calcul) ; les entreprises et administrations (se préparer à des capacités qui changent plus vite que leurs cycles de décision)."),
 'actors_en': ("Who can act: labs (publish the share of their R&D led by AI; wait before using a new model for their own research: waiting 1 "
               "to 3 months delays the threshold by 3 to 9 months according to Anthropic's economists); independent assessors (measure from "
               "internal models); governments (require disclosure of models used internally, govern access to compute); companies and public "
               "bodies (prepare for capabilities that change faster than their decision cycles)."),
}
LIENS = ['SC-001', 'SC-008', 'SC-146', 'SC-055', 'SC-126', 'SC-098']
EST = dict(type='jugement_claude_revisable', date=DATE, event_by_horizon={d: p for d, p, _, _ in H}, related=LIENS,
           previous="Aucune estimation de l'observatoire avant le 21/12/2026 ; la valeur héritée (Müller et Bostrom, 50 % d'ici 2040) reste dans « probability ».",
           **T)


def bloc(en):
    k = (lambda c: T[c + '_en']) if en else (lambda c: T[c])
    e = lambda s: html.escape(s, quote=True)
    titre = "Observatory estimate (Claude's judgement, revisable)" if en else "Estimation de l'observatoire (jugement de Claude, révisable)"
    barres = ''.join('<div class="dx-bar"><span>%s</span><span class="dx-track"><span class="dx-fill" style="width:%d%%"></span></span><b>%d %%</b></div>'
                     % (fe if en else ff, round(p * 100), round(p * 100)) if not en else
                     '<div class="dx-bar"><span>%s</span><span class="dx-track"><span class="dx-fill" style="width:%d%%"></span></span><b>%d%%</b></div>'
                     % (fe, round(p * 100), round(p * 100)) for d, p, ff, fe in H)
    pref = '/en' if en else ''
    liens = ' · '.join('<a href="%s/scenarios/%s">%s</a>' % (pref, s.lower(), s) for s in LIENS)
    note = ("Estimated on %s. The inherited value above (Müller and Bostrom's expert median) is kept unchanged." if en
            else "Estimée le %s. La valeur héritée ci-dessus (médiane d'experts de Müller et Bostrom) est conservée telle quelle.") % DATE
    return ('<!-- BASCULE ESTIMATION SC-005 START --><style>.dx-card{padding:1rem 1.1rem;border:1px solid #e2dccf;border-radius:12px;margin:1rem 0;background:#fff}'
            '.dx-bar{display:grid;grid-template-columns:7.5rem 1fr 3rem;gap:.6rem;align-items:center;margin:.45rem 0}'
            '.dx-track{display:block;background:#efeae0;border-radius:99px;height:.9rem;overflow:hidden}.dx-fill{display:block;height:100%;background:#17959b}</style>'
            '<section id="estimation"><h2>' + titre + '</h2><div class="dx-card"><p>' + e(T['event_en'] if en else T['event']) + '</p>' + barres +
            '<p>' + e(k('why')) + '</p><p>' + e(k('raise_if')) + '</p><p>' + e(k('lower_if')) + '</p><p>' + e(k('actors')) + '</p>'
            '<p>' + ('Related: ' if en else 'Liens : ') + liens + '</p><p class="fnote">' + e(note) + '</p></div></section>'
            '<!-- BASCULE ESTIMATION SC-005 END -->')


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    for s in LIENS:
        assert s in E, s
    e = E['SC-005']
    avant = {k: (x.get('rank'), json.dumps(x.get('probability')), json.dumps(x.get('tracking'))) for k, x in E.items()}
    if e.get('observatory_estimate') != EST:
        e['observatory_estimate'] = EST
        e['changes'].append({'date': DATE, 'by': PAR, 'what': "observatory_estimate (première estimation de l'observatoire : 15 % fin 2027, 30 % fin 2028, 45 % fin 2030, 60 % fin 2035 ; valeur héritée conservée)"})
        data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR,
            'summary': ("SC-005 : première estimation de l'observatoire (jugement de Claude, révisable) sur un événement vérifiable (l'IA mène plus de la "
                        "moitié de la R&D d'un laboratoire de pointe et l'indice progresse trois fois plus vite que sa tendance pendant un an) : 15 % fin "
                        "2027, 30 % fin 2028, 45 % fin 2030, 60 % fin 2035. Probabilité héritée (Müller et Bostrom), rang et verdicts inchangés.")})
    assert avant == {k: (x.get('rank'), json.dumps(x.get('probability')), json.dumps(x.get('tracking'))) for k, x in E.items()}
    print('SC-005 :', {d: p for d, p, _, _ in H})
    if not a.ecrire:
        return
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    for en, f, cible in ((False, 'dist/scenarios/sc-005.html', '<section><h2>Audit historique du dossier</h2>'),
                         (True, 'dist/en/scenarios/sc-005.html', '<section><h2>Historical audit of the file</h2>')):
        h = open(R + f, encoding='utf-8').read()
        d, fin = h.find('<!-- BASCULE ESTIMATION SC-005 START -->'), h.find('<!-- BASCULE ESTIMATION SC-005 END -->')
        if d >= 0:
            h = h[:d] + h[fin + len('<!-- BASCULE ESTIMATION SC-005 END -->'):]
        i = h.find(cible); assert i >= 0, f
        h = h[:i] + bloc(en) + h[i:]
        open(R + f, 'w', encoding='utf-8').write(h); print('page :', f)


if __name__ == '__main__':
    main()
