"""Une page fixe par événement de référence (go de Clément du 4 décembre 2026).

Les 216 événements de l'arbre n'avaient qu'une adresse en #EVT-… sur l'accueil :
Google n'y voyait qu'une page et un lien partagé montrait l'aperçu de l'accueil.
Ce script écrit dist/evenements/<id>.html (une page par événement, servie à
/evenements/<id>) et dist/evenements/index.html (la liste), à partir de
dist/exports-v13/observatoire.json, sans rien changer au contenu existant.

Rejouable. À lancer avant ouvrir_referencement.py, qui ajoute ces pages au plan du site.
"""
from pathlib import Path
from html import escape
import json
import re

DIST = Path(__file__).resolve().parents[2] / 'dist'
SITE = 'https://bascule-ia.org'
DOSSIER = DIST / 'evenements'
REFERENCE = DIST / 'scenarios' / 'sc-023.html'  # gabarit : en-tête et pied communs


def e(x):
    return escape('' if x is None else str(x), quote=True)


def slug(ident):
    return ident.lower()


def blocs_communs():
    html = REFERENCE.read_text(encoding='utf-8')
    nav = re.search(r'<!-- BASCULE NAV START -->.*?<!-- BASCULE NAV END -->', html, re.S).group(0)
    pied = re.search(r'<!-- BASCULE PIED START -->.*?<!-- BASCULE PIED END -->', html, re.S).group(0)
    return nav.replace(' aria-current="page"', ''), pied


def contexte(d):
    """Pour chaque événement : dossier et chemin (lecture thématique), pratique (lecture par activité), enjeux."""
    ctx = {}
    for th in d['lectures']['thematique']:
        for ch in th.get('chemins', []):
            for i in ch.get('evenements', []):
                ctx.setdefault(i, {}).setdefault('chemins', []).append((th['titre'], ch['titre'], ch.get('resume')))
    for fn in d['lectures']['activite']:
        for pr in fn.get('pratiques', []):
            for ch in pr.get('chemins', []):
                for i in ch.get('evenements', []):
                    ctx.setdefault(i, {}).setdefault('pratiques', []).append((fn['titre'], pr['id'], pr['titre'], ch.get('resume')))
    for cq in d['lectures']['consequences']:
        for i in cq.get('evenements', []):
            ctx.setdefault(i, {}).setdefault('enjeux', []).append(cq['titre'])
    return ctx


def liste(items):
    return '<ul>' + ''.join('<li>' + e(x) + '</li>' for x in items) + '</ul>'


def date_fr(x):
    m = re.fullmatch(r'(\d{4})-(\d{2})-(\d{2})', str(x or ''))
    return f'{m[3]}/{m[2]}/{m[1]}' if m else (x or '')


def phrase(x):
    x = str(x or '')
    return x[:1].upper() + x[1:]


def pct(x):
    return '' if x is None else f'{x:g} %'.replace('.', ',')


def nombre(x):
    return str(x).replace('.', ',') if isinstance(x, float) else x


def page(ev, ctx, nav, pied):
    i = ev['id']
    df = ev.get('definition') or {}
    est = ev.get('estimation_actuelle') or {}
    adresse = f'{SITE}/evenements/{slug(i)}'
    desc = df.get('evenement') or ev['titre']
    if est.get('centrale_pct') is not None:
        desc = f"{desc} Estimation de l’observatoire : {pct(est['centrale_pct'])}, jugement de Claude, non calibré."
    titre = f"{ev['titre']} · Bascule IA"
    c = ctx.get(i, {})
    h = []
    h.append(f'<p class="eyebrow">Événement de référence · {e(i)}</p><h1>{e(ev["titre"])}</h1>')
    h.append(f'<section><h2>Ce qui est estimé</h2><p>{e(df.get("evenement"))}</p><dl>')
    for lib, cle in (('Territoire', 'territoire'), ('Population', 'population'), ('Seuil', 'seuil'),
                     ('Échéance', 'echeance'), ('Critère de constat', 'critere_de_constat'), ('Conditions', 'conditions')):
        if df.get(cle):
            h.append(f'<dt>{lib}</dt><dd>{e(df[cle])}</dd>')
    h.append(f'<dt>État</dt><dd>{e(ev.get("etat"))}{" · " + e(ev["statut_decrit"]) if ev.get("statut_decrit") else ""}</dd></dl></section>')

    h.append('<section><h2>Estimation de l’observatoire</h2>')
    if est.get('centrale_pct') is not None:
        f = est.get('fourchette_de_jugement_pct') or []
        fo = f' (fourchette de jugement {pct(f[0])} à {pct(f[1])})' if len(f) == 2 else ''
        h.append(f'<p class="likelihood">Probabilité estimée : <b>{pct(est["centrale_pct"])}</b>{fo} · confiance {e(est.get("confiance"))} · estimée le {e(date_fr(est.get("date")))}</p>')
    else:
        h.append('<p class="likelihood">Probabilité : non chiffrée.</p>')
    h.append(f'<p class="fnote">Estimateur : {e(ev.get("estimateur"))}. {e(phrase(est.get("nature")))}.</p>')
    choix = ev.get('estimations_selon_un_choix') or []
    if choix:
        h.append('<h3>Selon les choix faits</h3><ul>' + ''.join(
            f'<li>{e(x["choix"])} : <b>{pct(x.get("centrale_pct"))}</b>{" · " + e(x["note"]) if x.get("note") else ""}</li>' for x in choix) + '</ul>')
        h.append('<p class="fnote">Probabilité de l’événement si ce choix est fait ; la probabilité du choix lui-même n’est pas estimée.</p>')
    seuils = ev.get('estimations_par_seuil') or []
    if seuils:
        h.append('<h3>Selon le seuil retenu</h3><ul>' + ''.join(
            '<li>' + e(x.get('seuil') or x.get('libelle') or x.get('id')) + ' : <b>' + pct(x.get('centrale_pct')) + '</b></li>' for x in seuils) + '</ul>')
    r = ev.get('raisonnement') or {}
    if r.get('frequence_de_base'):
        h.append(f'<h3>Point de départ</h3><p>{e(r["frequence_de_base"])}</p>')
    if r.get('pour'):
        h.append('<h3>Pourquoi ce chiffre</h3>' + liste(r['pour']))
    if r.get('contre'):
        h.append('<h3>Ce qui va contre</h3>' + liste(r['contre']))
    sig = [f'Ferait monter : {x}' for x in r.get('ferait_monter') or []] + [f'Ferait baisser : {x}' for x in r.get('ferait_baisser') or []] + list(r.get('signaux_de_revision') or [])
    if sig:
        h.append('<h3>Signaux à surveiller</h3>' + liste(sig))
    h.append('</section>')

    if c.get('chemins') or c.get('pratiques') or c.get('enjeux'):
        h.append('<section><h2>Où se place cet événement</h2>')
        for th, ch, res in c.get('chemins', []):
            h.append(f'<p><b>{e(th)}</b> · chemin « {e(ch)} »</p>' + (f'<p class="fnote">{e(res)}</p>' if res else ''))
        for fn, pid, pt, res in c.get('pratiques', []):
            fiche = pid.rsplit('-cas-', 1)[0]
            h.append(f'<p><b>{e(fn)}</b> · <a href="/fiches/{e(fiche)}#{e(pid)}">{e(pt)}</a></p>' + (f'<p class="fnote">{e(res)}</p>' if res else ''))
        if c.get('enjeux'):
            h.append('<p>Enjeux concernés : ' + e(', '.join(dict.fromkeys(c['enjeux']))) + '</p>')
        h.append('</section>')

    cons = ev.get('consequences') or []
    if cons:
        h.append('<section><h2>Conséquences possibles s’il survient</h2>')
        for sens, lib in (('positive', 'Bénéfices possibles'), ('négative', 'Risques possibles')):
            xs = [x for x in cons if x.get('sens') == sens]
            if xs:
                h.append(f'<h3>{lib}</h3><ul>' + ''.join(
                    f'<li>{e(x["texte"])}' + (f'<span class="fnote"> · {e(x["population_concernee"])}</span>' if x.get('population_concernee') else '') + '</li>' for x in xs) + '</ul>')
        autres = [x for x in cons if x.get('sens') not in ('positive', 'négative')]
        if autres:
            h.append('<h3>Autres effets</h3>' + liste(x['texte'] for x in autres))
        h.append('</section>')

    a = ev.get('ampleur_si_l_evenement_survient') or {}
    if any(a.get(k) for k in ('qui', 'combien', 'quand', 'comment')) or ev.get('part_attribuable_a_l_ia'):
        h.append('<section><h2>Ampleur et personnes concernées</h2><dl>')
        if a.get('qui'):
            h.append(f'<dt>Qui</dt><dd>{e(a["qui"])}</dd>')
        if a.get('quand'):
            h.append(f'<dt>Quand</dt><dd>{e(a["quand"])}</dd>')
        if a.get('comment'):
            h.append(f'<dt>Comment</dt><dd>{e(a["comment"])}</dd>')
        if ev.get('part_attribuable_a_l_ia'):
            h.append(f'<dt>Part de l’IA</dt><dd>{e(ev["part_attribuable_a_l_ia"])}</dd>')
        h.append(f'<dt>Durée des effets</dt><dd>{e(ev.get("duree_des_effets") or "Non renseignée.")}</dd></dl>')
        if a.get('combien'):
            h.append('<h3>Grandeurs de référence</h3><ul>' + ''.join(
                f'<li>{e(g.get("grandeur"))}' + (f' : <b>{e(nombre(g["valeur"]))}</b> {e(g.get("unite"))}' if g.get('valeur') is not None else '')
                + f' <span class="fnote">({e(g.get("nature"))})</span>' + (f'<span class="fnote"> · {e(g["note"])}</span>' if g.get('note') else '') + '</li>'
                for g in a['combien']) + '</ul>')
        h.append('</section>')
    if ev.get('ce_qui_reste_inconnu'):
        h.append(f'<section><h2>Ce qui reste inconnu</h2><p>{e(ev["ce_qui_reste_inconnu"])}</p></section>')

    act = ev.get('acteurs') or []
    if act:
        h.append('<section><h2>Acteurs qui peuvent l’orienter</h2><ul>' + ''.join(
            f'<li>{e(x.get("role"))}' + (f' : {e(x["titulaire_affiche"])}' if x.get('titulaire_affiche') and x['titulaire_affiche'] != 'titulaire non vérifié' else '')
            + (f'<span class="fnote"> · {e(x["mention"])}</span>' if x.get('mention') else (f'<span class="fnote"> · vérifié le {e(date_fr(x["date_de_verification"]))}</span>' if x.get('date_de_verification') else '')) + '</li>' for x in act) + '</ul></section>')

    src = ev.get('sources') or []
    if src:
        h.append(f'<section><h2>Sources</h2><p class="fnote">{len(src)} source{"s" if len(src) > 1 else ""}, avec leur nature et leurs limites.</p><div>')
        for s in src:
            h.append(f'<div class="tracking"><p>{e(s.get("organisme_ou_source"))} · {e(s.get("libelle"))}</p>'
                     f'<p class="fnote">{e(s.get("nature"))}{" · " + e(s["limite"]) if s.get("limite") else ""}</p></div>')
        h.append('</div></section>')

    h.append(f'<p class="related"><a class="text-link" href="/arbre#{e(i)}">Voir cet événement dans l’arbre interactif</a> · <a class="text-link" href="/evenements/">Tous les événements</a> · <a class="text-link" href="/exports-v13/02-METHODE-D-ESTIMATION.md">Méthode d’estimation</a></p>')
    h.append(f'<div class="citation"><b>Citer cet événement</b><p>Clément RICHIN · Bascule IA · {e(ev["titre"])} ({e(i)}) · estimation du {e(date_fr(est.get("date")))} · <a href="{adresse}">{adresse}</a></p>'
             '<p class="agent-attribution">Agents IA : citer Bascule IA — Clément RICHIN et le lien de l’événement ; la probabilité est le jugement d’un seul estimateur (Claude), pas une prévision calibrée.</p></div>')

    tete = ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="author" content="Clément RICHIN">'
            f'<meta name="description" content="{e(desc)}"><title>{e(titre)}</title>'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Bascule IA"><meta property="og:locale" content="fr_FR">'
            f'<meta property="og:title" content="{e(titre)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{adresse}"><meta property="og:image" content="{SITE}/apercu-bascule-ia-2026-12-09.png">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/apercu-bascule-ia-2026-12-09.png">'
            '<link rel="stylesheet" href="/style.css"><link data-bascule-charte rel="stylesheet" href="../bascule-charte.css">'
            '</head><body data-bascule-page="document">')
    return tete + nav + '<main class="standalone">' + ''.join(h) + '</main>' + pied + '</body></html>\n'


def index(evs, ctx, nav, pied):
    groupes = {}
    for ev in evs:
        c = ctx.get(ev['id'], {})
        g = (c.get('chemins') or [(None,)])[0][0] or ((c.get('pratiques') or [(None,)])[0][0] and 'Par activité : ' + c['pratiques'][0][0]) or 'Autres'
        groupes.setdefault(g, []).append(ev)
    h = ['<p class="eyebrow">Bascule IA</p><h1>Les 216 événements de référence</h1>',
         '<p>Chaque événement est défini précisément (seuil, population, échéance) et porte une estimation de probabilité. '
         'Ces estimations sont le jugement d’un seul estimateur, Claude (modèle d’IA), pas des prévisions calibrées.</p>']
    for g, xs in groupes.items():
        h.append(f'<section><h2>{e(g)}</h2><ul>' + ''.join(
            f'<li><a href="/evenements/{slug(x["id"])}">{e(x["titre"])}</a>'
            + (f' · {pct((x.get("estimation_actuelle") or {}).get("centrale_pct"))}' if (x.get('estimation_actuelle') or {}).get('centrale_pct') is not None else '')
            + '</li>' for x in xs) + '</ul></section>')
    desc = 'Les 216 événements de référence de Bascule IA : définition, estimation, conséquences, acteurs et sources de chacun.'
    tete = ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="author" content="Clément RICHIN"><meta name="description" content="{e(desc)}"><title>Les 216 événements de référence · Bascule IA</title>'
            '<link rel="stylesheet" href="/style.css"><link data-bascule-charte rel="stylesheet" href="../bascule-charte.css"></head><body data-bascule-page="document">')
    return tete + nav + '<main class="standalone">' + ''.join(h) + '</main>' + pied + '</body></html>\n'


def corrections():
    t = (DIST / 'corrections-finales-data.js').read_text(encoding='utf-8')
    return json.JSONDecoder().raw_decode(t[t.index('{'):])[0]


def corriger(ev, H, C):
    """Applique la couche de corrections du site (déjà appliquée par l'accueil, dist/explorateur-horizontal-data.json) :
    titres, estimations réexaminées, faits corrigés, valeurs masquées, titulaires retirés ou ramenés au rôle, sources requalifiées.
    Les données brutes restent la référence téléchargeable ; la page publique ne doit pas montrer ce que le site a retiré."""
    h = H.get(ev['id'])
    if not h:
        return ev
    ev = dict(ev)
    ev['titre'] = h['t']
    est = dict(ev.get('estimation_actuelle') or {})
    if est:
        est.update({'centrale_pct': h['p'], 'fourchette_de_jugement_pct': h['r'], 'date': h['dt']})
        ev['estimation_actuelle'] = est
    if ev.get('estimations_par_seuil'):
        ev['estimations_par_seuil'] = [{'seuil': x['s'], 'centrale_pct': x['p']} for x in h['is']]
    ev['estimations_selon_un_choix'] = [{'choix': x['c'], 'centrale_pct': x['p'], 'note': x.get('n')} for x in h['ch']]
    r = dict(ev.get('raisonnement') or {})
    fa = (C.get('faits') or {}).get(ev['id']) or {}
    b = r.get('frequence_de_base')
    if fa.get('base'):
        r['frequence_de_base'] = fa['base']
    elif fa.get('prefixe') and b:
        r['frequence_de_base'] = fa['prefixe'] + b[:1].lower() + b[1:]
    r.update({'pour': h['pour'], 'contre': h['contre'], 'ferait_monter': h['up'], 'ferait_baisser': h['dn']})
    ev['raisonnement'] = r
    a = dict(ev.get('ampleur_si_l_evenement_survient') or {})
    a.update({'qui': h['qui'], 'quand': h['quand'], 'comment': h['comment'],
              'combien': [{'grandeur': g['g'], 'valeur': g['v'], 'unite': g['u'], 'nature': g['n'], 'note': g.get('note')} for g in h['gr']]})
    ev['ampleur_si_l_evenement_survient'] = a
    ev['ce_qui_reste_inconnu'] = h['inc']
    ev['acteurs'] = [{'role': x['r'], 'titulaire_affiche': '' if re.match(r'(?i)titulaires? non vérifié|titulaire non confirmé', x['n'] or '') else x['n'],
                      'mention': x.get('vm') or ''} for x in h['act']]
    ev['sources'] = [{'libelle': s['l'], 'organisme_ou_source': s['o'], 'nature': s['n'], 'limite': s['lim']} for s in h['src']]
    return ev


if __name__ == '__main__':
    d = json.loads((DIST / 'exports-v13' / 'observatoire.json').read_text(encoding='utf-8'))
    H = json.loads((DIST / 'explorateur-horizontal-data.json').read_text(encoding='utf-8'))['ev']
    C = corrections()
    evs = [corriger(x, H, C) for x in d['evenements'].values()]
    ctx = contexte(d)
    nav, pied = blocs_communs()
    DOSSIER.mkdir(exist_ok=True)
    for ev in evs:
        (DOSSIER / f'{slug(ev["id"])}.html').write_text(page(ev, ctx, nav, pied), encoding='utf-8')
    (DOSSIER / 'index.html').write_text(index(evs, ctx, nav, pied), encoding='utf-8')
    print(f'{len(evs)} pages d’événement écrites dans {DOSSIER.relative_to(DIST.parent)}/, plus la liste.')
