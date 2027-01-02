#!/usr/bin/env python3
"""Phrases dépassées par une donnée déjà affichée sur la même page événement (FR et EN).
Aucune probabilité, aucun chiffre neuf. Pages événement et couche affichée seulement. Idempotent."""
import glob, html, json, os
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'
# (événement, texte d'origine, ajout ou remplacement)
def apres(a, b): return (a, a + ' ' + b)
P = {
 'emp-c4': [
  apres('Le projet d’accord de la fonction publique va dans ce sens.', '(Situation à la date de l’estimation ; la négociation a pris fin le 1er décembre 2026, faute de majorité.)')],
 'lie-d1': [
  ('futur · 1 645 bénéficiaires par mois', 'futur · 1 645 bénéficiaires par mois en 2024 ; 2 524 en mars 2026'),
  apres('prolongée, elle donne 2 200 en 2027.', '(Calcul à la date de l’estimation ; la Caf compte 2 524 bénéficiaires en mars 2026.)')],
 'pou-b2': [
  apres('Contre-preuve partielle à une bascule rapide en France.', '(La mention « sans hausse en France » est inexacte : 5 % des internautes, +1 point sur un an.)')],
 'pou-c1': [
  apres('texte non adopté définitivement à la connaissance du lot.', '(Depuis : loi n° 2026-1086 promulguée le 26 novembre 2026.)')],
 'pop-b1': [
  apres('en forte baisse selon un avis rapporté par la presse.', '(Situation à la date de l’estimation ; le budget 2027 a été adopté le 18 décembre 2026, montant final non relevé.)')],
 'san-d1': [
  apres('Projet non adopté ; le rapporteur juge le redressement fragile.', '(Situation à la date de la pièce ; loi adoptée le 18 décembre 2026, non promulguée au 25 décembre.)'),
  apres('dépend du vote du PLFSS.', '(Loi adoptée le 18 décembre 2026, non promulguée au 25 décembre.)')],
 'ind-a4': [
  apres('l’usage en production suit de loin.', '(Doublement de 2024 à 2025 ; en 2026 : 29,8 % contre 16,9 % en 2025, champs à comparer avec prudence.)')],
 'emp-t1': [
  ('rythme actuel : +8 points en un an.', 'rythme actuel : +13 points en un an (18,2 % en 2025, 31,3 % en 2026, Eurostat).')],
}
EN = {
 'emp-c4': [apres('The draft civil service agreement points in this direction.', '(Position at the date of the estimate; negotiations ended on 1 December 2026 for lack of a majority.)')],
 'lie-d1': [
  ('future · 1,645 beneficiaries a month', 'future · 1,645 beneficiaries a month in 2024; 2,524 in March 2026'),
  apres('extended, it gives 2,200 in 2027.', '(Calculation at the date of the estimate; the Caf counts 2,524 recipients in March 2026.)')],
 'pou-b2': [apres('Partial counter-evidence to a rapid shift in France.', '(The mention “no increase in France” is inaccurate: 5% of internet users, +1 point in one year.)')],
 'pou-c1': [apres('text not definitively adopted to the batch’s knowledge.', '(Since then: Act no. 2026-1086 was promulgated on 26 November 2026.)')],
 'pop-b1': [apres('falling sharply according to an opinion reported by the press.', '(Position at the date of the estimate; the 2027 budget was adopted on 18 December 2026, final amount not yet recorded.)')],
 'san-d1': [
  apres('Bill not adopted; the rapporteur considers the recovery fragile.', '(Position at the date of the document; the act was adopted on 18 December 2026, not promulgated as of 25 December.)'),
  apres('depends on the PLFSS vote.', '(Act adopted on 18 December 2026, not promulgated as of 25 December.)')],
 'ind-a4': [apres('use in production lags far behind.', '(Doubling from 2024 to 2025; in 2026: 29.8% against 16.9% in 2025, scopes to be compared with caution.)')],
 'emp-t1': [('current pace: +8 points in one year.', 'current pace: +13 points in one year (18.2% in 2025, 31.3% in 2026, Eurostat).')],
}
ENC = (lambda s: s, lambda s: html.escape(s, False), html.escape, lambda s: s.replace('’', '&#x27;'))
def applique(p, paires):
    t = open(R + p, encoding='utf-8', newline='').read(); n = t; ok = set()
    for i, (a, b) in enumerate(paires):
        if any(enc(b) in n for enc in ENC): ok.add(i); continue
        for enc in ENC:
            if enc(a) in n: n = n.replace(enc(a), enc(b)); ok.add(i); break
    if n != t: open(R + p, 'w', encoding='utf-8', newline='').write(n)
    return ok
for i in P:
    for p, paires in (('dist/evenements/evt-%s.html' % i, P[i]), ('dist/en/evenements/evt-%s.html' % i, EN[i])):
        manque = set(range(len(paires))) - applique(p, paires)
        print(p, 'sans effet : %s' % [paires[k][0][:40] for k in manque] if manque else 'ok')

# Couche affichée (l'accueil lit ces fichiers). atlas-v13-data.js reste égal à observatoire.json : non touché.
for i in ('emp-c4', 'emp-t1'):
    for p in ('dist/explorateur-horizontal-data.json', 'dist/explorateur-horizontal-data.js'):
        applique(p, P[i][:1])
