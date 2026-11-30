# -*- coding: utf-8 -*-
"""Extraction du texte paragraphe par paragraphe (mêmes fonctions que lire_archive.py)."""
import re, io, html, zipfile, subprocess, tempfile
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
