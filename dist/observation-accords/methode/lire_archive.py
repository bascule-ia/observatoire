# -*- coding: utf-8 -*-
"""Lit une archive ACCO (tar non compressé sur l'entrée standard) sans l'extraire sur disque.
Écrit : meta.jsonl (une ligne par notice XML), docs.csv (une ligne par document bureautique : format, texte lu, comptes par motif),
textes/ (texte paragraphe par paragraphe des documents où un motif retenu apparaît).
Usage : ... | python3 lire_archive.py DOSSIER_SORTIE ETIQUETTE"""
import sys, os, re, io, json, csv, tarfile, zipfile, html, subprocess, tempfile, xml.etree.ElementTree as ET
S = sys.argv[1]; ETQ = sys.argv[2]; os.makedirs(os.path.join(S, 'textes'), exist_ok=True)
MOTIFS = dict(  # motifs fixés avant la lecture
 ia_long=re.compile(r"intelligences?\s+artificielles?", re.I), ia_generative=re.compile(r"\bIA\s+g[ée]n[ée]rative", re.I), l_ia=re.compile(r"\bl[’']IA\b", re.I), ia_parentheses=re.compile(r"\(IA\)"),
 # motifs élargis, pour mesurer ce que les motifs fixés laissent passer
 ia_sigle=re.compile(r"\bIA\b"), iag=re.compile(r"\bIAG\b"), outils=re.compile(r"ChatGPT|Copilot|chatbot|agents?\s+conversationnels?", re.I), algorithme=re.compile(r"algorithm\w+", re.I))
FIXES = ('ia_long', 'ia_generative', 'l_ia', 'ia_parentheses'); GARDE = FIXES + ('ia_sigle', 'iag', 'outils')
def paragraphes_docx(b):
    z = zipfile.ZipFile(io.BytesIO(b)); x = z.read('word/document.xml').decode('utf-8', 'ignore'); L = []
    for p in x.split('</w:p>'):
        t = html.unescape(''.join(re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>|(<w:tab/>|<w:br/>)', p) and [a or ' ' for a, _ in re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>|(<w:tab/>|<w:br/>)', p)])).strip()
        if not t: continue
        st = re.search(r'<w:pStyle w:val="([^"]+)"', p); gras = '<w:b/>' in p or '<w:b w:val="1"/>' in p or '<w:b w:val="true"/>' in p
        num = '<w:numPr>' in p
        L.append(f"[{st.group(1) if st else ''}|{'g' if gras else ''}{'n' if num else ''}] {t}")
    return L
def paragraphes_odt(b):
    z = zipfile.ZipFile(io.BytesIO(b)); x = z.read('content.xml').decode('utf-8', 'ignore'); L = []
    for m in re.finditer(r'<text:(h|p)\b([^>]*)>(.*?)</text:\1>', x, re.S):
        t = html.unescape(re.sub(r'<[^>]+>', '', m.group(3))).strip()
        if t: L.append(f"[{'Titre-odt' if m.group(1) == 'h' else ''}|] {t}")
    return L
def paragraphes_pdf(b):
    with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
        f.write(b); f.flush(); r = subprocess.run(['pdftotext', '-layout', f.name, '-'], capture_output=True, timeout=120)
    return [f'[|] {l.strip()}' for l in r.stdout.decode('utf-8', 'ignore').splitlines() if l.strip()]
def paragraphes_doc(b):
    t = b.decode('utf-16-le', 'ignore') + '\n' + b.decode('cp1252', 'ignore')
    return [f'[|] {l.strip()}' for l in re.split(r'[\r\n\x07\x0b\x0c]+', t) if 20 < len(l.strip()) < 4000 and re.search(r'[a-zé]{3}', l)]
fm = open(os.path.join(S, 'meta.jsonl'), 'a', encoding='utf-8'); fd = open(os.path.join(S, 'docs.csv'), 'a', encoding='utf-8', newline=''); wd = csv.writer(fd, delimiter=';')
n = 0; nx = 0; nd = 0
tf = tarfile.open(fileobj=sys.stdin.buffer, mode='r|')
for m in tf:
    if not m.isfile(): continue
    n += 1; nom = m.name; ext = nom.rsplit('.', 1)[-1].lower() if '.' in nom else ''
    try: b = tf.extractfile(m).read()
    except Exception as e: wd.writerow([ETQ, nom, ext, m.size, 'illisible dans l’archive', 0, '', '']); continue
    if ext == 'xml':
        try:
            r = ET.fromstring(b); d = {}
            for e in r.iter():
                if len(e) == 0 and (e.text or '').strip(): d.setdefault(e.tag, []).append(e.text.strip())
            d = {k: (v[0] if len(v) == 1 else v) for k, v in d.items()}; d['_fichier'] = nom; d['_archive'] = ETQ
            fm.write(json.dumps(d, ensure_ascii=False) + '\n'); nx += 1
        except Exception as e: fm.write(json.dumps(dict(_fichier=nom, _archive=ETQ, _erreur=str(e))) + '\n')
        continue
    nd += 1; etat = 'lu'; P = []
    try:
        if ext == 'docx': P = paragraphes_docx(b)
        elif ext == 'odt': P = paragraphes_odt(b)
        elif ext == 'pdf': P = paragraphes_pdf(b)
        elif ext == 'doc': P = paragraphes_doc(b); etat = 'lu (extraction brute)'
        else: etat = 'format non lu'
    except Exception as e: etat = f'erreur de lecture : {type(e).__name__}'
    if etat.startswith('lu') and not P: etat = 'aucun texte extrait'
    txt = '\n'.join(P); c = {k: len(r.findall(txt)) for k, r in MOTIFS.items()}
    wd.writerow([ETQ, nom, ext, m.size, etat, len(txt), json.dumps(c), ''])
    if any(c[k] for k in GARDE):
        open(os.path.join(S, 'textes', re.sub(r'[^A-Za-z0-9_.-]', '_', os.path.basename(nom)) + '.txt'), 'w', encoding='utf-8').write(txt)
    if n % 2000 == 0:
        fm.flush(); fd.flush(); open(os.path.join(S, f'progression_{ETQ}.json'), 'w').write(json.dumps(dict(fichiers=n, notices=nx, documents=nd, dernier=nom)))
fm.close(); fd.close(); open(os.path.join(S, f'progression_{ETQ}.json'), 'w').write(json.dumps(dict(fichiers=n, notices=nx, documents=nd, termine=True)))
print(ETQ, 'fichiers', n, 'notices', nx, 'documents', nd)
