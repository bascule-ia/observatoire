import re,sys
def transform(fus, live_ref, page_rel, en=False):
    """fus: fusion html of new page; live_ref: a live page of same kind (for head/nav/footer)."""
    # head+nav from live ref
    i=fus.index('<main'); j=live_ref.index('<main')
    head=live_ref[:j]
    # canonical/title from fusion
    t=re.search(r'<title>(.*?)</title>',fus).group(1)
    head=re.sub(r'<title>.*?</title>','<title>'+t+'</title>',head,1)
    head=re.sub(r'(<link rel="canonical" href="https://bascule-ia.org/)[^"]*(")',lambda m:m.group(1)+page_rel+m.group(2),head,1)
    body=fus[i:]
    body=re.sub(r'<nav class="author-nav">.*?</nav>','',body,1,flags=re.S)
    k=live_ref.index('<!-- BASCULE PIED START -->'); foot=live_ref[k:]
    body=body[:body.index('</body>')] if '</body>' in body else body
    # keep fusion's tail before </body>, then live footer
    tail_live=live_ref[live_ref.index('</main>'):k]
    body=body[:body.rindex('</main>')]+tail_live
    reps=[('Pour comprendre ce sujet, reliez les observations, leurs effets, les futurs et les choix.</p>','Pour comprendre ce sujet, reliez les observations, leurs effets, les futurs et les choix. Ces liens donnent un contexte, pas une preuve de causalité.</p>'),
          ('To understand this subject, connect observations, effects, futures and choices.</p>','To understand this subject, connect observations, effects, futures and choices. These links give context, not proof of causation.</p>'),
          ('href="/#subjects">Changer de sujet','href="/index.html">Changer de sujet'),
          ('Probabilité : non chiffrée</p>','Probabilité : non chiffrée dans la base.</p>'),
          ('Clément Richin','Clément RICHIN'),(' / AI Effects',''),('https://bascule-ia-demo.kzi33.chatgpt.site','https://bascule-ia.org')]
    for a,b in reps: body=body.replace(a,b)
    return head+body+foot

def transform_en(fus, live_ref, page_rel):
    i=fus.index('<body'); j=live_ref.index('<body')
    head=live_ref[:j]
    t=re.search(r'<title>(.*?)</title>',fus).group(1)
    head=re.sub(r'<title>.*?</title>','<title>'+t+'</title>',head,1)
    head=re.sub(r'(<link rel="canonical" href="https://bascule-ia.org/)[^"]*(")',lambda m:m.group(1)+page_rel+m.group(2),head,1)
    body=fus[i:]
    reps=[('Connect observations, effects, futures and choices on this subject.</p>','Connect observations, effects, futures and choices on this subject. These links provide context, not causal evidence.</p>'),
          ('Probability: not quantified</p>','Probability: not quantified in the dataset.</p>'),
          (' / AI Effects',''),('https://bascule-ia-demo.kzi33.chatgpt.site','https://bascule-ia.org')]
    for a,b in reps: body=body.replace(a,b)
    return head+body
