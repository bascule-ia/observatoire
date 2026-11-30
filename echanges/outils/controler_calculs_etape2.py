"""Recalcul indépendant des expressions livrées, AST restreint, sans eval ni exécution de code reçu."""
import ast, csv, json, math, operator, pathlib, sys

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}

def number(value):
    return float(str(value).replace('\u202f', '').replace('\xa0', '').replace(' ', '').replace(',', '.'))

def calculate(node, refs):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float): return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        a, b = calculate(node.left, refs), calculate(node.right, refs)
        if isinstance(node.op, ast.Pow) and abs(b)>20: raise ValueError('exposant hors limite')
        return OPS[type(node.op)](a,b)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        return (-1 if isinstance(node.op, ast.USub) else 1)*calculate(node.operand, refs)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id=='ref' and len(node.args)==1 and not node.keywords:
        key=node.args[0]
        if not isinstance(key, ast.Constant) or not isinstance(key.value,str): raise ValueError('référence non littérale')
        vals={number(r['valeur']) for r in refs if r.get('code')==key.value}
        if len(vals)!=1: raise ValueError('référence absente ou ambiguë : '+key.value)
        return vals.pop()
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id=='abs' and len(node.args)==1 and not node.keywords:
        return abs(calculate(node.args[0], refs))
    raise ValueError('expression hors grammaire arithmétique')

if __name__=='__main__':
    lot, refpath, output=map(pathlib.Path,sys.argv[1:4])
    refs=json.loads(refpath.read_text(encoding='utf-8'))
    rows=list(csv.DictReader((lot/'consequences-157/CALCULS-REFAITS.csv').open(encoding='utf-8-sig'),delimiter=';'))
    results=[]
    for row in rows:
        result={'evenement':row['événement'],'formule':row['formule'],'resultat_annonce_par_fable':row['résultat recalculé']}
        try:
            value=calculate(ast.parse(row['formule'],mode='eval').body,refs)
            assert math.isfinite(value)
            declared=number(row['valeur affichée'])
            relative=abs(value-declared)/max(abs(value),1e-12)
            result.update(recalcule=value,affiche=declared,ecart_relatif=relative,statut='concordant_006' if relative<=0.006 else 'ecart')
        except (ValueError, KeyError, SyntaxError, ZeroDivisionError, AssertionError, OverflowError) as exc:
            result.update(statut='non_recalcule',raison=str(exc))
        results.append(result)
    report={'nature':'Recalcul arithmétique, sans vérification des données sources ni pertinence de la formule. Tolérance de comparaison : 0,6 %, reproduit la convention du lot sans valider les arrondis.', 'formules':len(results),'concordantes':sum(r['statut']=='concordant_006' for r in results),'ecarts':sum(r['statut']=='ecart' for r in results),'non_recalculees':sum(r['statut']=='non_recalcule' for r in results),'resultats':results}
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='resultats'},ensure_ascii=True))
