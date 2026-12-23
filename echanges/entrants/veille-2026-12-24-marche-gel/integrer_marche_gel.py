"""24/12/2026 : marche « March to Freeze AI » du 13 mars 2027 et manifestations PauseAI de 2026, versées en signaux de SC-138.
Point de départ : capture envoyée par Clément le 23/12/2026. Réutilise veille-2026-12-24/integrer_veille.py. Aucune probabilité modifiée. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-24-marche-gel/integrer_marche_gel.py --dossier <textes> [--ecrire]
"""
import argparse, hashlib, importlib.util, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('w', ICI + '/../veille-2026-12-24/integrer_veille.py')
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)

w.DOCS = json.load(open(ICI + '/donnees.json', encoding='utf-8'))
w.PAR = "Claude (Anthropic), capture envoyée par Clément le 23/12/2026, pages des organisateurs lues, lot de veille du jour"
w.v.ICI = ICI
w.v.DOCS = [dict(d, fichier=d['texte'], acteurs='') for d in w.DOCS]
w.g.FAM = 'MOBILISATIONS-2026-12-24'
w.g.OBJET = "Marche annoncée pour geler l'IA (13 mars 2027) et manifestations de 2026 pour une pause."

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    w.v.verser(a.dossier, w.R, a.ecrire)
    if a.ecrire:
        A = w.ajouts()
        print('scénarios', w.referentiel(A))
        print('pages', w.pages(A))
        # Libellés d'historique propres à ce versement, puis empreinte du référentiel publié.
        P, S = w.R + 'referentiel/scenarios-top100.json', w.R + 'dist/data/scenarios.json'
        d = json.load(open(P, encoding='utf-8'))
        for e in d['entries']:
            for c in e.get('changes') or []:
                if c.get('by') == w.PAR:
                    c['what'] = 'signals, counterevidence, secondary_sources (marche pour geler l\'IA)'
        for c in d['changelog']:
            if c.get('by') == w.PAR:
                c['summary'] = '2 sources ajoutées au lot (March to Freeze AI, PauseAI) reliées à SC-138. Aucune probabilité changée.'
        txt = json.dumps(d, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(S, 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
        F = w.R + 'dist/data/evaluations.json'
        t = open(F, encoding='utf-8', newline='').read()
        t = re.sub(r'("canonical_sha256": ")[0-9a-f]{64}', lambda m: m[1] + hashlib.sha256(txt.encode('utf-8')).hexdigest(), t, count=1)
        open(F, 'w', encoding='utf-8', newline='').write(t)
