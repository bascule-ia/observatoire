"""Analyse l'export de préparation ; ne le qualifie jamais de nouveau rendu navigateur."""
from pathlib import Path
from html.parser import HTMLParser
import json, csv, re, sys, hashlib

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

class Parser(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.root = {'tag': 'root', 'attrs': {}, 'children': []}
        self.stack = [self.root]
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        node = {'tag': tag, 'attrs': dict(attrs), 'children': []}
        self.stack[-1]['children'].append(node)
        if tag not in ('br', 'hr', 'input', 'img', 'meta', 'link', 'wbr'):
            self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i]['tag'] == tag:
                del self.stack[i:]
                break

    def handle_data(self, text):
        self.stack[-1]['children'].append(text)

def content(node):
    if isinstance(node, str):
        return node
    attrs = node['attrs']
    if node['tag'] in ('style', 'script') or 'hidden' in attrs or 'hidden' in attrs.get('class', '').split():
        return ''
    children = node['children']
    if node['tag'] == 'details' and 'open' not in attrs:
        children = [c for c in children if isinstance(c, dict) and c['tag'] == 'summary']
    text = ''.join(content(c) for c in children)
    if node['tag'] in ('p', 'div', 'section', 'h3', 'h4', 'li', 'tr', 'ul', 'summary', 'details', 'br'):
        text += '\n'
    if node['tag'] in ('td', 'th'):
        text += ' | '
    return text

def find(node, key, value):
    if isinstance(node, str):
        return None
    if node['attrs'].get(key) == value:
        return node
    return next((found for c in node['children'] if (found := find(c, key, value))), None)

def clean(node):
    return '\n'.join(re.sub(r'[ \t\r\f\v]+', ' ', line).strip() for line in content(node).splitlines() if line.strip()) if node else ''

def main(source):
    calculated = json.loads(Path(source).read_text(encoding='utf-8'))
    canonical_path = ROOT / 'dist/exports-v13/observatoire.json'
    canonical = json.loads(canonical_path.read_text(encoding='utf-8'))
    expected = {}
    for f in canonical['lectures']['activite']:
        total = set()
        for p in f['pratiques']:
            ids = {e for c in p['chemins'] for e in c['evenements']} | {x['evenement'] for x in p['evenements_repris']}
            ids &= canonical['evenements'].keys()
            expected['pratique', p['id']] = ids
            total |= ids
        expected['fonction', f['id']] = total
    for t in canonical['lectures']['thematique']:
        direct = {e for c in t['chemins'] for e in c['evenements']} | set(t['evenements_transversaux'])
        indirect = {x['evenement'] for x in canonical['liens_indirects_thematique'] if x['thematique'] == t['id']}
        expected['thematique', t['id']] = direct | indirect
    views = calculated['views']
    for v in views:
        key = v['type'], v['id']
        if key in expected:
            v['coherent_reference_independante'] = set(v['evenements_dans_html']) == expected[key]
            assert v['coherent_reference_independante'], key
    exported, probabilities = [], []
    for item in calculated['events']:
        tree = Parser(item.pop('html_detail')).root
        item['probabilite_calculee'] = clean(find(tree, 'id', 'detail-probability'))
        item['impacts_calcules'] = clean(find(tree, 'id', 'detail-impacts'))
        item['acteurs_calcules'] = clean(find(tree, 'id', 'detail-actors'))
        item['texte_calcule_avant_bibliographie'] = clean(tree).split('Sources et niveaux de preuve')[0].strip()
        item['nature'] = 'Texte calcule depuis le moteur de presentation ; pas export DOM navigateur'
        exported.append(item)
        if item['extension']:
            assert not item['active']
            continue
        event = canonical['evenements'][item['id']]
        p = event.get('estimation_actuelle') or {}
        central, bounds = p.get('centrale_pct'), p.get('fourchette_de_jugement_pct') or []
        valid = not event['prevision_active'] or (central is not None and len(bounds) == 2 and 0 <= bounds[0] <= central <= bounds[1] <= 100)
        issues = event.get('estimations_par_seuil') or []
        matches = [x for x in issues if x['centrale_pct'] == central and [x['basse_pct'], x['haute_pct']] == bounds]
        named = not issues or len(matches) == 1
        assert valid and named, item['id']
        probabilities.append({'id': item['id'], 'active': event['prevision_active'], 'centrale': central, 'fourchette': bounds,
                              'controle_bornes': valid, 'issues': len(issues), 'issue_tete_identifiable': named,
                              'portee': 'Concordance et bornes seulement ; pertinence des arguments et calibration non verifiees'})
    assert len(exported) == 220 and len(probabilities) == 216
    def write(name, obj):
        (OUT / name).write_bytes((json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    meta = {'reference_sha256': hashlib.sha256(canonical_path.read_bytes()).hexdigest(), 'nature': calculated['nature'], 'sources': calculated['sources']}
    write('TEXTES-CALCULES-220.json', {'meta': meta, 'fiches': exported})
    write('CONTROLES-VUES.json', views)
    write('CONTROLES-PROBABILITES.json', probabilities)
    print('220 textes calcules ; 69 vues comparees a la reference canonique, liens indirects inclus ; 216 controles de bornes et concordance, conformes.')

if __name__ == '__main__':
    main(sys.argv[1])
