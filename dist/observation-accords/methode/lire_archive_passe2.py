# -*- coding: utf-8 -*-
"""Seconde lecture, ciblée, d'une archive ACCO (tar non compressé sur l'entrée standard).
Conserve le texte des documents listés dans besoins['texte'], l'empreinte SHA-256 du fichier d'origine pour besoins['empreinte'],
et compte des motifs supplémentaires sur tous les documents (texte conservé quand l'un d'eux apparaît).
Usage : ... | python3 lire_archive_passe2.py DOSSIER_SORTIE ETIQUETTE besoins.json"""
import sys, os, re, io, json, csv, tarfile, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
S, ETQ = sys.argv[1], sys.argv[2]; B = json.load(open(sys.argv[3])); TXT = set(B['texte']); EMP = set(B['empreinte'])
os.makedirs(os.path.join(S, 'textes'), exist_ok=True)
import importlib.util
spec = importlib.util.spec_from_file_location('la', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lire_archive_fonctions.py')); la = importlib.util.module_from_spec(spec); spec.loader.exec_module(la)
SUP = dict(ia_points=re.compile(r"\bI\.A\.(?!\w)"), apprentissage=re.compile(r"machine learning|deep learning|apprentissage (?:automatique|profond|machine)", re.I),
           modeles=re.compile(r"\bLLM\b|mod[èe]les? de langage|\bGPT\b|\bGemini\b|Mistral AI|GenAI|Gen ?IA\b", re.I), anglais=re.compile(r"artificial intelligence", re.I), generative=re.compile(r"intelligences? g[ée]n[ée]ratives?|\bIA\s?Gen\b", re.I))
fd = open(os.path.join(S, 'docs2.csv'), 'a', encoding='utf-8', newline=''); wd = csv.writer(fd, delimiter=';'); n = 0
tf = tarfile.open(fileobj=sys.stdin.buffer, mode='r|')
for m in tf:
    if not m.isfile() or m.name.endswith('.xml'): continue
    n += 1; nom = os.path.basename(m.name); ext = nom.rsplit('.', 1)[-1].lower()
    try: b = tf.extractfile(m).read()
    except Exception: continue
    try: P = la.paragraphes_docx(b) if ext == 'docx' else la.paragraphes_odt(b) if ext == 'odt' else []
    except Exception: P = []
    txt = '\n'.join(P); c = {k: len(r.findall(txt)) for k, r in SUP.items()}; garde = nom in TXT or any(c.values())
    if garde or nom in EMP:
        wd.writerow([ETQ, nom, m.size, hashlib.sha256(b).hexdigest(), hashlib.sha256(txt.encode('utf-8')).hexdigest(), len(txt), json.dumps(c), 'texte' if garde else ''])
    if garde: open(os.path.join(S, 'textes', re.sub(r'[^A-Za-z0-9_.-]', '_', nom) + '.txt'), 'w', encoding='utf-8').write(txt)
    if n % 5000 == 0: fd.flush(); open(os.path.join(S, f'progression2_{ETQ}.json'), 'w').write(json.dumps(dict(documents=n, dernier=m.name)))
fd.close(); open(os.path.join(S, f'progression2_{ETQ}.json'), 'w').write(json.dumps(dict(documents=n, termine=True))); print(ETQ, 'documents', n)
