# -*- coding: utf-8 -*-
"""Télécharge une URL par plages parallèles et écrit les octets, dans l'ordre, sur la sortie standard.
Rien n'est conservé sur disque. Usage : python3 flux_parallele.py URL [connexions] [Mo par plage] [fichier de progression]"""
import sys, threading, urllib.request, time, json, queue
url = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 16; CH = (int(sys.argv[3]) if len(sys.argv) > 3 else 32) * 1024 * 1024
prog = sys.argv[4] if len(sys.argv) > 4 else None
req = urllib.request.Request(url, method='HEAD'); taille = int(urllib.request.urlopen(req, timeout=60).headers['Content-Length'])
nb = (taille + CH - 1) // CH; pret = {}; verrou = threading.Condition(); suivant = [0]; aecrire = [0]; FEN = N + 6
def plage(i):
    a = i * CH; b = min(taille, a + CH) - 1
    for essai in range(12):
        try:
            r = urllib.request.Request(url, headers={'Range': f'bytes={a}-{b}'})
            d = urllib.request.urlopen(r, timeout=120).read()
            if len(d) == b - a + 1: return d
        except Exception as e:
            sys.stderr.write(f'plage {i} essai {essai}: {e}\n')
        time.sleep(3 + 5 * essai)
    raise SystemExit(f'plage {i} : échec définitif')
def ouvrier():
    while True:
        with verrou:
            while suivant[0] < nb and suivant[0] - aecrire[0] >= FEN: verrou.wait()
            if suivant[0] >= nb: return
            i = suivant[0]; suivant[0] += 1
        d = plage(i)
        with verrou: pret[i] = d; verrou.notify_all()
ts = [threading.Thread(target=ouvrier, daemon=True) for _ in range(N)]
[t.start() for t in ts]; t0 = time.time(); out = sys.stdout.buffer
while aecrire[0] < nb:
    with verrou:
        while aecrire[0] not in pret: verrou.wait(5)
        d = pret.pop(aecrire[0])
    out.write(d)
    with verrou: aecrire[0] += 1; verrou.notify_all()
    if prog: open(prog, 'w').write(json.dumps(dict(url=url, taille=taille, octets_emis=min(taille, aecrire[0] * CH), secondes=round(time.time() - t0), termine=aecrire[0] >= nb)))
out.flush()
