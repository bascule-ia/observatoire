"""Page « Qui je suis » : texte validé par Clément le 30 novembre 2026 (remplace la présentation du 29).

Rejouable : réécrit l'introduction, le texte et le contact, que la page soit dans son état d'origine ou déjà ajustée.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
p = ROOT / 'dist/qui-je-suis.html'
html = p.read_text(encoding='utf-8')

# Photo ajoutée à la demande de Clément le 2 décembre 2026.
INTRO = '<section class="author-intro"><div><p class="eyebrow">Qui je suis</p><h1>Clément RICHIN</h1></div><img src="clement-richin.jpg" alt="Clément RICHIN" width="480" height="480" style="width:min(240px,45vw);height:auto;border-radius:50%;justify-self:center"></section>'
TEXTE = '''<div class="author-reading">
<section>
<p>Ces derniers mois, j’ai vu beaucoup d’entreprises, qu’elles achètent du logiciel ou qu’elles en vendent, investir dans l’IA en calculant leur retour sur investissement avec les repères d’hier : le prix d’une licence, le coût d’une journée de travail, la durée d’un projet. Ce sont précisément ces repères que l’IA est en train de faire bouger.</p>
<p>Pendant plus de vingt ans, j’ai travaillé là où le travail se fait : dans des usines, sur des chantiers, derrière des écrans de gestion. Quelques centaines de projets m’ont appris une chose simple : un changement tient quand ceux qui le vivent comprennent ce qui bouge et gardent prise dessus.</p>
<p>Avec l’IA, tout bouge en même temps, et personne n’a encore la carte. Beaucoup subissent, certains rejettent en bloc. Je ne crois ni à l’un ni à l’autre.</p>
<p>J’ai ouvert Bascule IA pour poser sur la table ce que l’on sait, ce que l’on ignore et les choix qui restent ouverts, pour que chacun garde de l’autonomie, des liens et une place.</p>
</section>
</div>'''
CONTACT = '<div><p class="eyebrow">Contact</p><h2>Échangeons</h2><p>Une correction, une source, une objection ou une expérience de terrain : chaque fiche du site permet de la proposer. Pour discuter, écrivez-moi à <a href="mailto:contact@bascule-ia.org">contact@bascule-ia.org</a> ou sur LinkedIn.</p></div>'

html = re.sub(r'<section class="author-intro">.*?</section>', INTRO, html, count=1, flags=re.S)
debut = html.index('<div class="author-reading">')
fin = html.index('<section class="author-contact"', debut)
html = html[:debut] + TEXTE + html[fin:]
html = re.sub(r'(<section class="author-contact"[^>]*>)<div>.*?</div>', lambda m: m[1] + CONTACT, html, count=1, flags=re.S)
html = re.sub(r'<p class="author-closing">.*?</p>', '', html, flags=re.S)
html = re.sub(r'<style data-author-bref>.*?</style>', '', html, flags=re.S)
p.write_bytes(html.encode('utf-8'))
print('Page « Qui je suis » mise à jour (texte du 30 novembre) ; contact conservé.')
