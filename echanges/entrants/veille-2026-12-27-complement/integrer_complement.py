"""Complément du lot du 27/12/2026 (passes 26j à 26m), à lancer APRÈS integrer_veille.py du lot 27.
Pièces relues (exports et connaissances), leurs liens (liens.json : scénarios et événements, référentiel et fiches), 4 valeurs de Singapour, corrections de texte FR et EN. Aucune probabilité, rang, verdict ni seuil ;
evenements.csv et les tables d'estimations ne sont pas touchés. Anciennes valeurs gardées dans complement.json. Idempotent.
Usage : copier le lot 27 dans echanges/entrants/veille-2026-12-27/ et ce dossier dans echanges/entrants/veille-2026-12-27-complement/, puis lancer les deux scripts dans cet ordre.
"""
import csv, glob, hashlib, html, importlib.util, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
D = json.load(open(ICI + '/complement.json', encoding='utf-8'))
DATE, FAM = '2026-12-26', 'MONDE-2026-12-27-B'
OBJET = 'Lot du 27/12/2026, complément : pièces des passes 26j à 26n et liens relus à des scénarios et événements.'
LIENS = json.load(open(ICI + '/liens.json', encoding='utf-8'))
EXP = 'dist/exports-v13/'
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)


def table(t):
    src = lire(EXP + t + '.csv')
    r = csv.DictReader(src.lstrip('\ufeff').splitlines(keepends=True), delimiter=';')
    return src, r.fieldnames, list(r)


def base():
    T = {t: table(t) for t in ('documents', 'donnees_quantitatives', 'documents_scenarios', 'documents_evenements')}
    urls = {r['url'] for r in T['documents'][2]}
    n = max(int(r['document'].split('-')[-1]) for r in T['documents'][2])
    ajout = {t: [] for t in T}
    for d in D['pieces']:
        if d['url'] in urls:
            continue
        n += 1
        ajout['documents'].append(dict(document='DOC-VEI-%04d' % n, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'],
            date_publication=d['date_publication'], url=d['url'], type=d['type'], langue=d['langue'],
            perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'], conclusions_principales=d['conclusions'],
            limites_methodologiques=d['limites'], statut_acces=d['statut'], date_derniere_verification=DATE, familles_de_veille=FAM, scenarios_associes=' | '.join(sorted({s for x in LIENS if x['url'] == d['url'] for s, _, _ in x['scenarios']}))))
    did = {r['url']: r['document'] for r in T['documents'][2] + ajout['documents']}
    ds = {(r['document'], r['scenario']) for r in T['documents_scenarios'][2]}
    de = {(r['document'], r['evenement']) for r in T['documents_evenements'][2]}
    for x in LIENS:
        i = did[x['url']]
        ajout['documents_scenarios'] += [dict(document=i, scenario=s, lien=l, explication=e) for s, l, e in x['scenarios'] if (i, s) not in ds]
        ajout['documents_evenements'] += [dict(document=i, evenement=v, lien=l, grandeur='', valeur='', passage=x['passages'][v],
            explication=e, date=DATE) for v, l, e in x['evenements'] if (i, v) not in de]
    deja = {(r['document'], r['grandeur'], r['periode']) for r in T['donnees_quantitatives'][2]}
    ajout['donnees_quantitatives'] = [v for v in D['valeurs'] if (v['document'], v['grandeur'], v['periode']) not in deja]
    print({k: len(v) for k, v in ajout.items()})
    if not any(ajout.values()):
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    K = 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items():
        if not rows:
            continue
        src, champs, anciens = T[t]
        champs = [c.lstrip('\ufeff') for c in champs]
        rows = [{c: r.get(c, '') for c in champs} for r in rows]
        eol = '\r\n' if '\r\n' in src else '\n'
        out = io.StringIO(newline='')
        csv.DictWriter(out, fieldnames=champs, delimiter=';', lineterminator=eol).writerows(rows)
        ecrire(EXP + t + '.csv', src + ('' if src.endswith('\n') else eol) + out.getvalue())
        total = len(anciens) + len(rows)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = total
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(total)
        if t in k:
            k[t] += rows
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    if FAM not in k['meta']['familles']:
        k['meta']['familles'].append(FAM)
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': OBJET,
        'controle_des_passages': {'passage relu (passes 26j à 26n)': sum(len(d['passages']) for d in D['pieces'])}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def rattacher():
    """Sources au référentiel et sur les fiches scénario, par les fonctions du lot 27 (ni probabilité, ni rang, ni verdict)."""
    spec = importlib.util.spec_from_file_location('lot27', ICI + '/../veille-2026-12-27/integrer_veille.py')
    V = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(V)
    V.DOCS, V.FAM = [], FAM
    V.PAR = 'Claude (Anthropic), complément du lot du 27/12, liens relus'
    lignes = {r['url']: r for r in table('documents')[2]}
    pieces = {d['url']: d for d in D['pieces']}
    A, verbes = {}, {}
    for x in LIENS:
        r, d = lignes[x['url']], pieces.get(x['url'])
        for sc, lien, fr in x['scenarios']:
            A.setdefault(sc, []).append({'url': x['url'], 'author': d['auteur_fr'], 'author_en': d['auteur_en'], 'title': d['titre'], 'title_en': d['titre_en'],
                'date': d['date_publication'], 'reading': d['lecture'], 'consulted': DATE, 'fr': fr, 'en': x['en'][sc],
                'note': d['statut'] + ('. Limites : ' + d['limites'] if d['limites'] else '')})
            if lien in ('renforce', 'nuance', 'fragilise'):
                verbes[sc, r['document']] = V.VERBES[lien]
    print('référentiel, scénarios', len(V.referentiel(A)))
    print('pages, sans page', V.pages(A))
    for (sc, did), (fr, en) in verbes.items():
        for rel, a, b in (('dist/scenarios/', '(%s) : documente le scénario.' % did, '(%s) : %s le scénario.' % (did, fr)),
                          ('dist/en/scenarios/', '(%s): documents the scenario.' % did, '(%s): %s the scenario.' % (did, en))):
            f = rel + sc.lower() + '.html'
            if os.path.exists(f) and a in lire(f):
                ecrire(f, lire(f).replace(a, b))


def noms_en():
    """Noms d'auteurs restés en français dans les liens de sources des pages anglaises (complement.json, « noms_en »)."""
    N = {html.unescape(a): b for a, b in D['noms_en'].items()}
    n = 0
    for f in glob.glob('dist/en/**/*.html', recursive=True):
        t = lire(f)
        def en(m):
            nom = N.get(html.unescape(m.group(2)).replace("'", '’'))
            return m.group(1) + html.escape(nom, quote=True) + ' · ' if nom else m.group(0)
        u = re.sub(r'(rel="noopener">)([^<]*?) · ', en, t)
        if u != t:
            ecrire(f, u); n += 1
    print('noms anglais, pages', n)


def empreinte():
    h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    P = 'dist/data/evaluations.json'
    ecrire(P, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(P)))


ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False), lambda s: json.dumps(s, ensure_ascii=False)[1:-1])


def formes(s):
    return list(dict.fromkeys(e(s) for e in ENC))


def changer(t, x, y):
    """Remplace x (sous toutes ses formes échappées) par y, sans retoucher un y déjà en place (y peut contenir x)."""
    if not any(f in t for f in formes(x)):
        return t
    ys = formes(y)
    for i, f in sorted(enumerate(ys), key=lambda p: -len(p[1])):
        t = t.replace(f, '\0%d\0' % i)
    for e in ENC:
        if e(x) in t:
            i = ys.index(e(y))
            t = t.replace(e(x), '\0%d\0' % i)
    for i, f in enumerate(ys):
        t = t.replace('\0%d\0' % i, f)
    return t


def dans_evenement(t, x, y, ev):
    """Remplace x seulement quand le dernier identifiant d'événement qui le précède est ev (chaînes trop communes)."""
    t = t.replace(y, '\0'); i = t.find(x)
    while i >= 0:
        ids = re.findall(r'EV[TP]-[A-Z0-9]+-[A-Z0-9]+', t[max(0, i - 20000):i])
        if ids and ids[-1] == ev:
            t = t[:i] + y + t[i + len(x):]
        i = t.find(x, i + 1)
    return t.replace('\0', y)


def corriger():
    exclus = re.compile(r'exports-v11|corrections-finales|audit-consequences|atlas-v11|observation-accords|exports-v13/(evenements\.csv|estimations)')
    fichiers = [f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js', '.csv', '.md')) and not exclus.search(f)]
    fichiers += glob.glob('variantes/claude-2026-11-29/donnees.js*')
    colonnes = lambda t: [len(r) for r in csv.reader(io.StringIO(t, newline=''), delimiter=';')]
    touches = 0
    def appliquer(f, n, evs=None):
        """evs : texte de la ligne CSV entière, pour savoir de quel événement relève la cellule."""
        for c in D['corrections']:
            ev = c['evenement']
            page = f.endswith('/%s.html' % ev.lower())
            for a, b in ((c['ancien'], c['fr']), (c['ancien_en'], c['en'])):
                if a:
                    n = changer(n, a, b)
            if c.get('statut_decrit') and not page:
                a, b = c['ancien'].split(' · ', 1)[1], c['fr'].split(' · ', 1)[1]
                if evs is not None:
                    if ev in evs:
                        n = changer(n, a, b)
                elif f.endswith(('.json', '.js')):
                    n = dans_evenement(n, a, b, ev)
        for g in D['grandeurs']:
            ev, lab, a, b = g['evenement'], g['libelle'], g['ancien'], g['neuf']
            if f.endswith('/%s.html' % ev.lower()):
                n = n.replace('<b>%s</b>' % a, '<b>%s</b>' % b)
            n = re.sub(r'("(?:g|grandeur)":\s*"%s",\s*"(?:v|valeur)":\s*)%s(?=(?:\.0)?[,\s}])' % (re.escape(lab), a), r'\g<1>' + b, n)
        for s in D['supprimer']:
            n = n.replace(s, '')
        return n

    def csv_(f, t):
        """Ne réécrit que les enregistrements modifiés ; les autres restent à l'octet près."""
        eol = '\r\n' if '\r\n' in t else '\n'
        sortie, tampon = [], ''
        for ligne in t.splitlines(keepends=True):
            tampon += ligne
            if tampon.count('"') % 2:
                continue
            corps = tampon.rstrip('\r\n'); fin = tampon[len(corps):]; tampon = ''
            bom = '\ufeff' if corps.startswith('\ufeff') else ''
            cells = next(csv.reader(io.StringIO(corps.lstrip('\ufeff'), newline=''), delimiter=';'), [])
            neuf = [appliquer(f, c, corps) for c in cells]
            for g in D['grandeurs']:
                if neuf[:2] == [g['evenement'], g['libelle']] and neuf[2] == g['ancien'] + '.0':
                    neuf[2] = g['neuf'] + '.0'
            if neuf != cells:
                out = io.StringIO(newline='')
                csv.writer(out, delimiter=';', lineterminator=eol).writerow(neuf)
                corps = bom + out.getvalue()[:-len(eol)]
            sortie.append(corps + fin)
        return ''.join(sortie) + tampon

    for f in sorted(fichiers):
        t = lire(f)
        n = csv_(f, t) if f.endswith('.csv') else appliquer(f, t)
        if n != t:
            if f.endswith('.csv'):
                assert colonnes(n) == colonnes(t), f
            elif f.endswith('.json'):
                json.loads(n.lstrip('\ufeff'))
            ecrire(f, n); touches += 1
    M = 'traduction/memoire-en.json'
    mem = json.load(open(M, encoding='utf-8'))
    avant = len(mem['fr_en'])
    for c in D['corrections']:
        mem['fr_en'].setdefault(c['fr'], c['en'])
        if c.get('statut_decrit'):
            mem['fr_en'].setdefault(c['fr'].split(' · ', 1)[1], c['en'].split(' · ', 1)[1])
    for d in D['pieces']:
        mem['fr_en'].setdefault(d['conclusions'], d['conclusions_en'])
    if len(mem['fr_en']) != avant:
        json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('fichiers corrigés', touches)


if __name__ == '__main__':
    base()
    rattacher()
    corriger()
    noms_en()
    empreinte()
