"""Enrichit le référentiel des scénarios avec la veille du 1er décembre 2026, sans toucher aux verdicts ni aux rangs.

- docs/pro/bascule-ia/scenarios-top100.json : secondary_sources (documents acquis), signals (« renforce »),
  counterevidence (« fragilise »), changelog et sweep ; recopie identique dans bascule-ia/dist/data/scenarios.json.
- bascule-ia/dist/scenarios/sc-XXX.html et bascule-ia/dist/en/scenarios/sc-XXX.html : remplacement ciblé des
  blocs « Non renseignés » et ajout des sources, au même format que fusion/render_connections.py.
Usage : python3 -I enrichir_scenarios.py --cap <dépôt de travail>
"""
import argparse, html, json, os, re

V = '/home/user/bascule_paquet/veille-2026-12/'
DATE = '2026-12-01'


def esc(s):
    return html.escape(str(s if s is not None else ''), quote=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--cap', required=True); a = ap.parse_args()
    CAP = a.cap.rstrip('/') + '/'
    I = json.load(open(V + '_integration.json', encoding='utf-8'))['tables']
    docs = {d['document']: d for d in I['documents']}
    liens = {}
    for l in I['documents_scenarios']:
        d = docs.get(l['document'])
        if not d or not d['statut_acces'].startswith('acquis'):
            continue
        liens.setdefault(l['scenario'], []).append((l, d))
    P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    rangs_avant = {e['id']: e.get('rank') for e in data['entries']}
    enrichis = {}
    for e in data['entries']:
        L = liens.get(e['id'])
        if not L:
            continue
        connus = {s.get('url') for s in (e.get('primary_sources') or []) + (e.get('secondary_sources') or [])}
        ajout = {'secondary_sources': [], 'signals': [], 'counterevidence': []}
        for l, d in L:
            ref = '%s (%s, %s ; %s)' % (d['titre'], d['auteurs'] or d['institutions'] or 'auteur non précisé', d['date_publication'] or 'date non précisée', d['document'])
            txt = '%s · %s — %s' % (DATE, l['explication'] or 'lien relevé par la veille', ref)
            if l['lien'] == 'renforce':
                if txt not in (e.get('signals') or []):
                    ajout['signals'].append(txt)
            elif l['lien'] == 'fragilise':
                if txt not in (e.get('counterevidence') or []):
                    ajout['counterevidence'].append(txt)
            if d['url'] and d['url'] not in connus:
                connus.add(d['url'])
                ajout['secondary_sources'].append({'url': d['url'], 'author': d['auteurs'] or d['institutions'], 'title': d['titre'], 'date': d['date_publication'],
                    'reading': 'primaire' if 'en entier' in d['statut_acces'] else 'a_relire', 'consulted': DATE,
                    'note': 'Veille du 1er décembre 2026 (%s) : %s. Fiche : exports-v13/documents.csv.' % (d['document'], {'renforce': 'renforce le scénario', 'fragilise': 'fragilise le scénario'}.get(l['lien'], 'documente le scénario'))})
        for k, v in ajout.items():
            if v:
                e[k] = (e.get(k) or []) + v
        if any(ajout.values()):
            enrichis[e['id']] = ajout
    n_sig = sum(len(v['signals']) for v in enrichis.values()); n_con = sum(len(v['counterevidence']) for v in enrichis.values())
    n_src = sum(len(v['secondary_sources']) for v in enrichis.values())
    resume = ('Veille du 1er décembre 2026 (conférences et institutions : HEC/Adopt AI, MES/SUERF, Dauphine, CESifo, OCDE, Bercy, Sénat, OIT, Cedefop, '
              'Banque mondiale, FMI, BRI, Stanford, France Travail, Insee) : %d scénarios enrichis, %d sources secondaires, %d signaux, %d éléments contradictoires. '
              'Aucun verdict de suivi ni rang modifié ; scénarios émergents proposés à part (exports-v13/scenarios_emergents.csv), non ajoutés.') % (len(enrichis), n_src, n_sig, n_con)
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': 'Claude (Anthropic), veille du 01/12/2026 par PR', 'summary': resume})
    sw = data.get('sweep') or {}
    data['sweep'] = {**sw, 'date': DATE, 'by': 'Claude (Anthropic), veille du 01/12/2026 par PR',
                     'covered': ['HEC Paris / Adopt AI / Artefact', 'MES / SUERF', 'BCE', 'FMI', 'BRI', 'FSB', 'Université Paris-Dauphine', 'CESifo', 'OCDE',
                                 'Ministère de l’Économie', 'Sénat / DiPLab', 'OIT', 'Cedefop', 'Banque mondiale', 'Stanford Digital Economy Lab', 'France Travail', 'Insee', 'Banque de France'],
                     'result': resume}
    assert {e['id']: e.get('rank') for e in data['entries']} == rangs_avant
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    # pages
    pages = 0
    for sid, aj in enrichis.items():
        for rel in ('bascule-ia/dist/scenarios/', 'bascule-ia/dist/en/scenarios/'):
            f = CAP + rel + sid.lower() + '.html'
            if not os.path.exists(f):
                continue
            h = open(f, encoding='utf-8').read(); h0 = h
            for titre, champ in (('Signaux à surveiller', 'signals'), ('Signals to watch', 'signals'), ('Éléments contradictoires', 'counterevidence'), ('Counterevidence', 'counterevidence')):
                if not aj[champ]:
                    continue
                bloc = ''.join('<p>' + esc(v) + '</p>' for v in aj[champ])
                h = re.sub(r'(<h3>' + re.escape(titre) + r'</h3>)<p class="fnote">[^<]*</p>', lambda m: m.group(1) + bloc, h, count=1)
                if h == h0 or ('<h3>%s</h3>%s' % (titre, bloc)) not in h:
                    h = h.replace('<h3>%s</h3>' % titre, '<h3>%s</h3>%s' % (titre, bloc), 1) if ('<h3>%s</h3>' % titre) in h and bloc not in h else h
            src = ''.join('<div class="tracking"><p><a href="' + esc(s['url']) + '" target="_blank" rel="noopener">' + esc(' · '.join(str(s[k]) for k in ('author', 'title', 'date') if s.get(k))) + '</a></p><p class="fnote">'
                          + ('Reading status: ' if '/en/' in f else 'Lecture : ') + esc(s['reading']) + ' · ' + ('Consulted: ' if '/en/' in f else 'Consultation : ') + esc(s['consulted']) + '</p><p class="fnote">' + esc(s['note']) + '</p></div>'
                          for s in aj['secondary_sources'])
            if src:
                for h2 in ('<h2>Sources et attribution</h2>', '<h2>Sources and attribution</h2>'):
                    i = h.find(h2)
                    if i >= 0:
                        j = h.find('</section>', i)
                        k = h.rfind('<p class="notice">Detailed source observations', i, j)
                        cut = k if k >= 0 else j
                        h = h[:cut] + src + h[cut:]
                        break
            if h != h0:
                open(f, 'w', encoding='utf-8').write(h); pages += 1
    print(json.dumps({'scenarios_enrichis': len(enrichis), 'sources': n_src, 'signaux': n_sig, 'contradictions': n_con, 'pages_modifiees': pages}, ensure_ascii=False))
    json.dump(enrichis, open(V + '_scenarios_enrichis.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
