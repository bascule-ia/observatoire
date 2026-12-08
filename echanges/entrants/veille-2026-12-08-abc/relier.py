"""Mathématiques obtenues avec Claude (Levent Alpöge, Anthropic) : hypothèse de Riemann vérifiée en Lean (20-21/11/2026)
et annonce de la conjecture abc et de Vojta (07/12/2026, énoncés seuls). Demande de Clément du 08/12/2026 (capture Reddit).
Copie de veille-2026-12-07-positifs/relier.py. Relie à SC-004 seulement. Aucune probabilité, aucun rang ni verdict changé (assertion). Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-08-abc/relier.py
"""
import html, json, os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-08'
PAR = "Claude (Anthropic), vérification demandée par Clément le 08/12/2026, par PR"
QUOI = 'signals, counterevidence, secondary_sources (preuves mathématiques obtenues avec Claude)'
RESUME = ("SC-004 : hypothèse de Riemann prouvée avec Claude et vérifiée en Lean (20-21/11/2026), annonce de la conjecture abc "
          "et de Vojta (07/12/2026, énoncés seuls, preuves non publiées), chacune avec sa limite et le conflit d'intérêts. Aucune probabilité changée.")


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


LEAN = src('https://leanprover-community.github.io/blog/posts/riemann-hypothesis/', 'Lean FRO et Mathlib Initiative',
           "Déclaration commune sur la preuve de l'hypothèse de Riemann par Levent Alpöge", '2026-11-21', 'primaire',
           "Lu. Certifie l'énoncé (comparé à RiemannHypothesis de Mathlib) et la preuve (noyau Lean et vérificateurs indépendants). N'explique pas les mathématiques.")
SCIAM = src('https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/',
            'Scientific American', 'The AI Riemann hypothesis proof is true, independent mathematicians confirm', '2026-11-20', 'secondaire',
            "Lu (mis à jour le 21/11). Cite A. Sutherland (MIT) : « la probabilité que quelque chose cloche est à peu près nulle ».")
WIKI = src("https://en.wikipedia.org/wiki/Alp%C3%B6ge's_proof_of_the_Riemann_hypothesis", 'Wikipédia (anglais)',
           "Alpöge's proof of the Riemann hypothesis", '2026-12-07', 'secondaire',
           "Lu le 08/12 : rôle de Claude (version interne, guidée), tailles des versions Lean, critiques (Granville, Radziwiłł, Sarnak), position du Clay Institute (04/12).")
POST = src('https://x.com/__alpoge__/status/2130080183470411888', 'Levent Alpöge (Anthropic)',
           'Annonce : abc, Roth et Mordell effectifs, Vojta, Zilber-Pink, etc., « heavily heavily using Claude »', '2026-12-07', 'primaire',
           "Texte du message lu (07/12/2026, 23 h 21 UTC).")
ARCH = src('https://alpo.ge/statements_only.tar.gz', 'Levent Alpöge', 'statements_only : énoncés Lean des résultats annoncés', '2026-12-07', 'primaire',
           "Archive téléchargée et lue le 08/12 : 41 fichiers .lean, 7 424 lignes ; chaque théorème se termine par « := sorry » (preuve absente).")
I10X = src('https://i10x.ai/news/abc-conjecture-proof-claim-claude-levent-alpoge-what-is-out', 'i10x',
           'Anthropic Mathematician Claims abc Conjecture Proof With Claude: What Is Out So Far', '2026-12-08', 'secondaire',
           "État au 08/12 : aucun article ni preuve publiés ; rappel de Scholze et Stix (2018) sur Mochizuki.")

AJOUTS = {
    'SC-004': {
        'signals': [
            "2026-12-08 · Vérifié par machine, pas encore compris par les humains : le 20/11/2026, Levent Alpöge (mathématicien chez Anthropic) publie une "
            "preuve de l'hypothèse de Riemann, l'un des sept problèmes du millénaire, obtenue en guidant une version interne de Claude du 6/10 au 16/11 et "
            "entièrement écrite en Lean. Le 21/11, le Lean FRO et la Mathlib Initiative certifient l'énoncé et la preuve ; plusieurs vérificateurs "
            "indépendants l'acceptent. — Lean FRO et Mathlib Initiative (21/11/2026) ; Scientific American (20-21/11/2026)",
            "2026-12-08 · Déclaré, non vérifié : le 07/12/2026, Alpöge annonce avec un collègue anonyme, « en utilisant énormément Claude », des preuves de "
            "la conjecture abc (ouverte depuis 1985), de Roth et Mordell effectifs, de la conjecture de Vojta et d'autres résultats de théorie des nombres. "
            "Seuls les énoncés sont publics : 41 fichiers Lean dont chaque preuve est remplacée par « sorry ». — L. Alpöge, X (07/12/2026) et archive "
            "statements_only (lue le 08/12/2026)",
        ],
        'counterevidence': [
            "2026-12-08 · Vérifié n'est pas compris : aucun exposé lisible par un humain n'est paru en revue au 07/12/2026 ; la preuve d'origine fait environ "
            "17 millions de lignes Lean. A. Granville et M. Radziwiłł critiquent l'absence de compréhension, P. Sarnak s'inquiète de voir des entreprises "
            "d'IA s'approprier des théorèmes, et le Clay Institute attendra au moins deux ans avant d'examiner le prix. Le gain pour la société n'est pas "
            "mesuré. — Wikipédia, « Alpöge's proof of the Riemann hypothesis » (lu le 08/12/2026)",
            "2026-12-08 · Annonce, pas preuve : pour abc, preuves et définition centrale non publiées, collègue anonyme, part de Claude non chiffrée, aucun "
            "mathématicien indépendant n'a confirmé au 08/12/2026. La précédente preuve annoncée d'abc (Mochizuki, 2012) reste contestée (Scholze et Stix, "
            "2018). Conflit d'intérêts : Alpöge travaille chez Anthropic, qui fabrique Claude, l'agent qui rédige cette fiche. — i10x (08/12/2026) ; "
            "archive statements_only",
        ],
        'sources': [LEAN, SCIAM, WIKI, POST, ARCH, I10X],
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
        e['changes'].append({'date': D, 'by': PAR, 'what': QUOI})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': RESUME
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
