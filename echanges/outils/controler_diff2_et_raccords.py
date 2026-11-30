"""Contrôles de pièces et raccords de vocabulaire. Aucun verdict de sens automatique.
Usage : python ce_script.py <lot_diff2> <sortie_json>
Les corpus supplémentaires sont des pièces déjà reçues localement ; seuls les
résultats de présence sont conservés, jamais un état de source vérifiée par magie.
"""
import csv
import hashlib
import json
import pathlib
import re
import sys

ROOT=pathlib.Path(__file__).resolve().parents[2]

def table(p):
    return list(csv.DictReader(p.open(encoding='utf-8-sig'),delimiter=';'))

if __name__=='__main__':
    lot,output=map(pathlib.Path,sys.argv[1:3])
    corpus=ROOT.parents[2]
    sources=[ROOT/'echanges/entrants/cloture-etape3-20261129/references-82/pieces',
             ROOT/'echanges/entrants/V13-REVUE-EVENEMENTS-ET-FICHES-2026-11-28/pieces',
             ROOT/'echanges/entrants/cloture-etape1-20261129/sources',
             pathlib.Path('<archive locale>')]
    rows=table(lot/'B-relecture/REFERENCES-HORS-REPERE-RELUES.csv')
    scenarios=table(lot/'D-scenarios/SCENARIOS-133-ETAT-DOCUMENTAIRE.csv')
    wanted={r['empreinte SHA-256 de la pièce'] for r in rows}|{r['empreinte SHA-256 de la pièce'] for r in scenarios if r['empreinte SHA-256 de la pièce']}
    bysha={}
    for source in sources:
        if not source.exists():continue
        for p in source.rglob('*'):
            if not p.is_file():continue
            try:
                h=hashlib.sha256(p.read_bytes()).hexdigest()
                if h in wanted:bysha.setdefault(h,p)
            except OSError:pass
    results=[]
    for r in rows:
        p=bysha.get(r['empreinte SHA-256 de la pièce'])
        item={'reference':r['référence'],'fidele_declare':r['chiffre fidèle à la source'],'reserve':r['réserve de lecture'],'pertinence':'non vérifiée par cet outil','attribution_ia':'non vérifiée par cet outil'}
        if p:
            # Les repères du corpus comptent les sauts LF, pas les sauts de page
            # Unicode que splitlines() traiterait aussi comme des lignes.
            lines=p.read_text(encoding='utf-8',errors='replace').split('\n')
            index=int(r['ligne retenue après lecture'])-1
            citation=re.sub(r'\s+',' ',r['citation exacte (ligne)']).strip()
            found=0<=index<len(lines) and citation in re.sub(r'\s+',' ',lines[index])
            item.update(piece_sha256=r['empreinte SHA-256 de la pièce'],ligne=index+1,citation_a_la_ligne=found,etat='présence confirmée' if found else 'à reprendre')
        else:item['etat']='pièce non retrouvée dans les corpus contrôlés'
        results.append(item)
    raw=json.loads((ROOT/'dist/exports-v13/observatoire.json').read_text(encoding='utf-8'))
    old={r['evenement']:[x.strip() for x in r['chemins_du_socle'].split(';') if x.strip()] for r in table(ROOT/'dist/exports-v11/03-TABLEAU-COMPARATIF.csv')}
    links=table(lot/'D-scenarios/LIENS-SCENARIOS-CHEMINS-PRATIQUES.csv')
    fable_socle={r['objet'] for r in links if r['type']=='chemin thématique'}
    bridges=[]
    for theme in raw['lectures']['thematique']:
        for branch in theme['chemins']:
            for eid in branch['evenements']:
                for oldid in old.get(eid,[]):
                    bridges.append({'chemin_affiche':theme['id']+'/'+branch['id'],'evenement':eid,'chemin_socle':oldid,'present_dans_liens_fable':oldid in fable_socle,'nature':'rattachement historique via événement, pas lien causal ni rattachement direct du scénario'})
    current={t['id']+'/'+b['id'] for t in raw['lectures']['thematique'] for b in t['chemins']}
    covered={b['chemin_affiche'] for b in bridges}
    mapped={b['chemin_socle'] for b in bridges}
    scenario_ids={r['scénario'] for r in scenarios}
    practice_ids={p['id'] for f in raw['lectures']['activite'] for p in f['pratiques']}
    unknown_practice=sorted({r['objet'] for r in links if r['type']=='pratique'}-practice_ids)
    unknown_scenario=sorted({r['scénario'] for r in links}-scenario_ids)
    report={'b_presence':{'references':len(results),'pieces_identiques_retrouvees':sum('piece_sha256' in r for r in results),'citations_a_la_ligne_confirmees':sum(r.get('citation_a_la_ligne') is True for r in results),'limite':'Présence seulement, pas sens, pertinence ni attribution à l’IA.','resultats':results},
            'd_raccords':{'chemins_interface':len(current),'chemins_socle_table_fable':len(fable_socle),'chemins_interface_avec_raccord_historique':len(covered),'sans_raccord_historique':sorted(current-covered),'socle_fable_sans_raccord_v11':sorted(fable_socle-mapped),'pratiques_inconnues':unknown_practice,'scenarios_inconnus':unknown_scenario,'raccords':bridges},
            'pieces_scenarios_disponibles':sum(r['empreinte SHA-256 de la pièce'] in bysha for r in scenarios)}
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'references_B':len(rows),'pieces_B_retrouvees':report['b_presence']['pieces_identiques_retrouvees'],'citations_B_a_la_ligne':report['b_presence']['citations_a_la_ligne_confirmees'],'raccords_historiques':len(bridges),'chemins_interface_couverts_par_raccord':len(covered),'socle_Fable_sans_raccord':sorted(fable_socle-mapped),'pieces_scenarios_disponibles':report['pieces_scenarios_disponibles']},ensure_ascii=True))
