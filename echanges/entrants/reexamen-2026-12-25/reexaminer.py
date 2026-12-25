"""Réexamen du 2026-12-25 : 12 probabilités de scénarios et précisions de seuil, validé par Clément RICHIN (donnees.json).
Ancienne estimation gardée dans observatory_estimate.history et affichée sur la fiche (FR et EN). Rang, verdicts et
probabilité héritée inchangés (assertion). Idempotent. Usage, depuis la racine :
python3 -I -B echanges/entrants/reexamen-2026-12-25/reexaminer.py"""
import hashlib, importlib.util, json, pathlib, re, sys

sys.dont_write_bytecode = True
ICI = pathlib.Path(__file__).resolve().parent
R = ICI.parents[2]
spec = importlib.util.spec_from_file_location('estimer', R / 'echanges/entrants/rattrapage-2026-12-21-referentiel/estimer.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
DATE, AVANT = '2026-12-25', '2026-12-21'
PAR = 'Claude (Anthropic), réexamen du 2026-12-25, probabilités estimées par Claude et validées par Clément RICHIN'
S = json.loads((ICI / 'donnees.json').read_text(encoding='utf-8'))
P = R / 'referentiel/scenarios-top100.json'
data = json.loads(P.read_text(encoding='utf-8'))
E = {x['id']: x for x in data['entries']}
fige = lambda: {k: json.dumps([x.get('rank'), x.get('probability'), x.get('tracking')]) for k, x in E.items()}
avant = fige()
e = M.e

for sid, v in S.items():
    o = E[sid]['observatory_estimate']
    if 'history' in o:
        continue
    o['history'] = [{k: o[k] for k in ('date', 'event', 'event_en', 'event_by_horizon', 'why', 'why_en', 'raise_if', 'raise_if_en', 'lower_if', 'lower_if_en')}]
    o['event'] += v['add']; o['event_en'] += v['add_en']
    o['validated_by'] = 'Clément RICHIN'
    if 'H' in v:
        nouveau = {d: v['H'][d[:4]] / 100 for d in o['event_by_horizon']}
        assert len(nouveau) == len(v['H']), sid
        o.update({k: v[k] for k in ('why', 'why_en', 'raise_if', 'raise_if_en', 'lower_if', 'lower_if_en')})
        o['event_by_horizon'], o['date'] = nouveau, DATE
        o['review_sources'] = v['sources']
        o['previous'] = 'Estimation du %s : %s.' % (AVANT, ', '.join('%s %d %%' % (d[:4], round(p * 100)) for d, p in o['history'][0]['event_by_horizon'].items()))
        quoi = 'observatory_estimate (réexamen : %s)' % ', '.join('%s %d %%' % (d[:4], round(p * 100)) for d, p in nouveau.items())
    else:
        o['threshold_clarified'] = DATE
        quoi = 'observatory_estimate (seuil précisé, chiffres inchangés)'
    E[sid]['changes'].append({'date': DATE, 'by': PAR, 'what': quoi})
assert avant == fige()
resume = 'Réexamen du 2026-12-25 : 12 probabilités changées et seuils précisés (' + ', '.join(sorted(S)) + '), validé par Clément RICHIN.'
if not any(c.get('summary') == resume for c in data['changelog']):
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary': resume})
txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
P.write_bytes(txt.encode('utf-8'))
(R / 'dist/data/scenarios.json').write_bytes(txt.replace('\n', '\r\n').encode('utf-8'))
p = R / 'dist/data/evaluations.json'
ev = p.read_bytes().decode('utf-8')
p.write_bytes(re.sub(r'("canonical_sha256": ")[0-9a-f]{64}(")', lambda m: m[1] + hashlib.sha256(txt.encode('utf-8')).hexdigest() + m[2], ev, count=1).encode('utf-8'))

for en in (False, True):
    T = M.titres(en)
    pct = (lambda p: '%d%%' % round(p * 100)) if en else (lambda p: '%d %%' % round(p * 100))
    for sid, v in S.items():
        o = E[sid]['observatory_estimate']
        cle = {'event': 'event', 'why': 'why', 'up': 'raise_if', 'down': 'lower_if', 'who': 'actors'}
        d = {a + s: o[b + s] for a, b in cle.items() for s in ('', '_en')}
        d.update(H=list(o['event_by_horizon'].items()), L=o['related'])
        h = M.bloc(sid, d, en, T)
        if 'H' in v:
            vieux = ' ; '.join('%s %s' % (M.lib(k, en), pct(x)) for k, x in o['history'][0]['event_by_horizon'].items())
            liens = ' · '.join('<a href="%s">%s</a>' % (e(s['url']), e(s['url'].split('/')[2])) for s in v['sources'])
            note = (('Re-examined on %s: probability estimated by Claude and validated by Clément RICHIN. Previous estimate (%s): %s. Rank and assessment unchanged.' if en
                     else 'Réexaminée le %s : probabilité estimée par Claude et validée par Clément RICHIN. Ancienne estimation (%s) : %s. Rang et évaluation inchangés.')
                    % (DATE, AVANT, vieux))
            note = e(note) + (' Sources: ' if en else ' Sources : ') + liens
        else:
            note = e(("Estimated on %s; threshold clarified on %s, validated by Clément RICHIN; figures unchanged." if en
                      else "Estimée le %s ; seuil précisé le %s, validé par Clément RICHIN ; chiffres inchangés.") % (AVANT, DATE))
        h, n = re.subn(r'<p class="fnote">.*?</p>', lambda m: '<p class="fnote">' + note + '</p>', h, count=1, flags=re.S)
        assert n == 1
        f = str(R / ('dist/en/scenarios' if en else 'dist/scenarios') / (sid.lower() + '.html'))
        cible = '<section><h2>Historical audit of the file</h2>' if en else '<section><h2>Audit historique du dossier</h2>'
        M.poser(f, sid, h, cible)
print('ok', len(S))
