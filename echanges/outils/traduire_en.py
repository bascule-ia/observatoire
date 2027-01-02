"""Traduit en anglais le texte resté en français dans les pages anglaises de Bascule IA.

Usage : python3 -B bascule-ia/echanges/outils/traduire_en.py <dossier dist> [--rapport <fichier.json>]

Principe (proposition du 7/12/2026, fil « Traduire intégralement Bascule IA en anglais ») :
- le français reste la version de référence ; les pages anglaises (en.html, en/**) sont
  produites comme avant, puis ce script remplace chaque texte français par sa traduction
  tirée de la mémoire bascule-ia/traduction/memoire-en.json (clé = texte français exact,
  espaces normalisés) ;
- un texte français absent de la mémoire reste tel quel et part dans le rapport
  « à traduire » : rien n'est inventé à la volée, et un texte français modifié redevient
  « à traduire » automatiquement ;
- les titres de documents, citations et noms propres sont gardés dans leur langue
  d'origine par la mémoire elle-même (traduction identique ou partielle) ;
- la mémoire contient aussi quelques remplacements de phrases anglaises devenues fausses
  (section « remplacer_en ») et des motifs pour les phrases répétitives (section « motifs » :
  expression régulière + modèle, où ⟦n⟧ = groupe n traduit à son tour par la mémoire) ;
- le texte des liens vers une source externe (titre du document) n'est jamais traduit.
Le script ne touche ni aux balises, ni aux classes, ni aux scripts : la présentation est inchangée.
"""
import argparse
import functools
import html
import json
import pathlib
import re

ICI = pathlib.Path(__file__).resolve()
MEMOIRE = ICI.parents[2] / 'traduction' / 'memoire-en.json'
JETON = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)|([^<]+)', re.S | re.I)
ATTR = re.compile(r'''(\s(?:title|aria-label|alt|placeholder|content)=)(["'])(.*?)\2''', re.S)
FRANCAIS = re.compile(r"[éèàùâêîôûçœÉÈÀ]|\b(?:le|la|les|des|du|une|et|est|pas|sur|pour|dans|aux|avec|qui|que|sans|selon|cette|plusieurs|toujours|mais|ces|sont|vie)\b|\b[lLdDnNjJcCmM]['’](?=[a-zà-ÿ])|\bqu['’]", re.I)


def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def charger():
    m = json.loads(MEMOIRE.read_text(encoding='utf-8'))
    motifs = [(re.compile(x['motif']), x['modele']) for x in m.get('motifs', [])]
    return m.get('fr_en', {}), m.get('remplacer_en', {}), motifs


# Mode strict (pages anglaises créées depuis le français, langues_en.py) : tout texte qui contient
# des mots est réputé à traduire, sauf codes, adresses et nombres ; un nom propre identique en
# anglais est inscrit tel quel dans la mémoire.
STRICT = False
NEUTRE = re.compile(r"(?:https?://\S+|[\w.+-]+@[\w.-]+|[A-Z0-9][A-Z0-9_./§:-]*|[^A-Za-zÀ-ÿ]+|[^A-Za-zÀ-ÿ]*\b[A-Z]{2,}[0-9-][A-Z0-9_-]*\b[^A-Za-zÀ-ÿ]*)")


def est_francais(n):
    if STRICT:
        return not NEUTRE.fullmatch(n)
    n = re.sub(r'Clément R(?:ichin|ICHIN)|\bet al\.|Banque de France|Direction générale du Trésor|Trésor-Éco|Journal du Net', '', n)
    return bool(FRANCAIS.search(n) and re.search('[A-Za-zÀ-ÿ]{3}', n))


def traduire_texte(n, fr_en, rempl, motifs, prof=0):
    """Traduction d'un texte normalisé, ou None s'il reste du français non couvert."""
    if n in rempl:
        return rempl[n]
    if n in fr_en:
        return fr_en[n]
    if prof < 6:
        for rx, modele in motifs:
            m = rx.fullmatch(n)
            if not m:
                continue
            sortie, ok = modele, True
            for i, g in enumerate(m.groups(), 1):
                g = g or ''
                if '⟦%d⟧' % i in sortie:
                    t = traduire_texte(g.strip(), fr_en, rempl, motifs, prof + 1) if g.strip() else ''
                    if t is None:
                        ok = False
                        break
                    sortie = sortie.replace('⟦%d⟧' % i, t)
                sortie = sortie.replace('⟨%d⟩' % i, g)
            if ok:
                return sortie
    return None if est_francais(n) else n


# Liens dont le texte reste tel quel : documents externes, et le logo (le nom est « Bascule IA » aussi en anglais).
LIEN_EXTERNE = re.compile(r'<a\b[^>]*(?:href=["\']https?://(?!(?:www\.)?bascule-ia\.org)|class="(?:bascule-)?logo\b)', re.I)


@functools.lru_cache(maxsize=None)
def annotations():
    a = json.loads(MEMOIRE.read_text(encoding='utf-8')).get('annotations', {})
    return sorted(a.items(), key=lambda x: -len(x[0]))


def annoter(brut):
    """Traduit nos annotations de référence (mémoire, section « annotations »), y compris dans le texte
    d'un lien externe ; le titre du document reste dans sa langue."""
    s = t = html.unescape(brut)
    for fr, en in annotations():
        t = t.replace(fr, en)
    return brut if t == s else html.escape(t, quote=False)


def traduire_page(texte, fr_en, rempl, motifs, manquants, page):
    def cherche(brut):
        n = norm(brut)
        if not n:
            return None
        t = traduire_texte(n, fr_en, rempl, motifs)
        if t is None:
            manquants.setdefault(n, set()).add(page)
            return None
        return None if t == n else t

    def attr(m):
        t = cherche(m.group(3))
        if t is None:
            return m.group(0)
        return f'{m.group(1)}{m.group(2)}{html.escape(t, quote=True)}{m.group(2)}'

    sortie, externe = [], 0
    for m in JETON.finditer(texte):
        balise, brut = m.group(1), m.group(2)
        if balise is not None:
            if LIEN_EXTERNE.match(balise):
                externe += 1
            elif externe and re.match(r'</a\s*>', balise, re.I):
                externe -= 1
            if not balise.startswith(('<script', '<style', '<!--', '<SCRIPT', '<STYLE')):
                balise = ATTR.sub(attr, balise)
            sortie.append(balise)
            continue
        brut = annoter(brut)
        t = None if externe else cherche(brut)
        if t is None:
            sortie.append(brut)
        else:
            gauche = brut[:len(brut) - len(brut.lstrip())]
            droite = brut[len(brut.rstrip()):]
            sortie.append(gauche + html.escape(t, quote=False) + droite)
    return ''.join(sortie)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dist')
    ap.add_argument('--rapport')
    a = ap.parse_args()
    dist = pathlib.Path(a.dist)
    fr_en, rempl, motifs = charger()
    manquants, n = {}, 0
    pages = [dist / 'en.html'] + sorted((dist / 'en').rglob('*.html'))
    for p in pages:
        if not p.exists():
            continue
        s = p.read_text(encoding='utf-8')
        t = traduire_page(s, fr_en, rempl, motifs, manquants, str(p.relative_to(dist)))
        if t != s:
            p.write_text(t, encoding='utf-8')
            n += 1
    car = sum(len(k) for k in manquants)
    print(f'Traduction anglaise : {n} pages modifiées ; {len(manquants)} textes encore en français ({car} caractères).')
    if a.rapport:
        pathlib.Path(a.rapport).write_text(json.dumps(
            {k: sorted(v) for k, v in sorted(manquants.items())}, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
