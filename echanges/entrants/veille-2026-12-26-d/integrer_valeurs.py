"""25/12/2026 : valeurs datées plus récentes, vérifiées à la source. L'ancienne valeur reste ; on ajoute une phrase FR/EN avec réserve
aux signaux ou éléments contradictoires des scénarios liés au document. Aucune probabilité, aucun scénario nouveau. Idempotent.
Écarté : DOC-VEI-0067, usage de l'IA au travail (même série que DOC-VEI-0189, déjà reprise ici).
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-d/integrer_valeurs.py
"""
import hashlib, importlib.util, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('l', ICI + '/integrer_veille.py')
l = importlib.util.module_from_spec(spec); spec.loader.exec_module(l)
R, esc = l.R, l.esc
VALEURS = json.load(open(ICI + '/valeurs.json', encoding='utf-8'))


def ajouts():
    A = {}
    for d in VALEURS:
        src = {'url': d['url'], 'author': d['auteur'], 'title': d['titre'], 'date': d['date'], 'reading': d['lecture'], 'consulted': l.DATE,
               'note': 'Valeur actualisée (%s). Passage vérifié à la source.' % d['document']}
        for c in d['cibles']:
            e = A.setdefault(c['sc'], {'signals': [], 'counterevidence': [], 'sources': []})
            e[c['champ']].append((d['fr'], d['en']))
            if all(s['url'] != d['url'] for s in e['sources']):
                e['sources'].append(dict(src, document=d['document']))
    return A


def referentiel(A):
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    fige = lambda: [json.dumps([e.get('rank'), e.get('probability'), e.get('tracking'), e.get('observatory_estimate')]) for e in E.values()]
    avant, fait = fige(), []
    for sid, aj in A.items():
        e, neuf = E[sid], False
        for champ in ('signals', 'counterevidence'):
            for fr, _ in aj[champ]:
                if fr not in e[champ]:
                    e[champ].append(fr); neuf = True
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(
            {k: v for k, v in s.items() if k != 'document'} for s in aj['sources'] if s['url'] not in urls)
        if neuf:
            e['changes'].append({'date': l.DATE, 'by': l.PAR, 'what': 'signals, counterevidence, secondary_sources (valeurs datées actualisées)'})
            fait.append(sid)
    assert avant == fige()
    if fait:
        data['changelog'].append({'date': l.DATE, 'version': data.get('schema_version'), 'by': l.PAR, 'summary':
            'Valeurs datées actualisées sur %d scénarios, anciennes valeurs conservées. Aucune probabilité changée.' % len(fait)})
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    return fait


def pages(A):
    M = R + 'traduction/memoire-en.json'
    mem = json.load(open(M, encoding='utf-8'))
    n = 0
    for sid, aj in A.items():
        for en, rel in enumerate(('dist/scenarios/', 'dist/en/scenarios/')):
            f = R + rel + sid.lower() + '.html'
            h = h0 = open(f, encoding='utf-8', newline='').read()
            for champ in ('signals', 'counterevidence'):
                h = l.poser(h, champ, [t[en] for t in aj[champ]], en)
            bloc = ''
            for s in aj['sources']:
                if 'href="%s"' % esc(s['url']) in h:
                    continue
                note = ('Updated value, checked on 25 December 2026 (%s). Record: exports-v13/documents.csv.' if en else
                        'Valeur actualisée, vérifiée le 25 décembre 2026 (%s). Fiche : exports-v13/documents.csv.') % s['document']
                bloc += ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
                         % (esc(s['url']), esc(s['author']), esc(s['title']), s['date'], esc(l.NATURE[s['reading']][en] + l.DATE), esc(note)))
            i = h.find('<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution'))
            assert i >= 0, f
            fin = h.find('</section>', i)
            h = h[:fin] + bloc + h[fin:]
            if h != h0:
                open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
        for champ in ('signals', 'counterevidence'):
            for fr, en_ in aj[champ]:
                mem['fr_en'][fr] = en_
    json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return n


if __name__ == '__main__':
    A = ajouts()
    print('scénarios', referentiel(A))
    print('pages', pages(A))
    # empreinte lue par les contrôles
    P = R + 'dist/data/evaluations.json'
    t = open(P, encoding='utf-8', newline='').read()
    h = hashlib.sha256(open(R + 'dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    open(P, 'w', encoding='utf-8', newline='').write(re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, t))
