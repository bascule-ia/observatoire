import pathlib,re,subprocess
reps=[("<strong>1 / 15 %</strong>","<strong>8 / 15 %</strong>"),("<strong>1 / 15%</strong>","<strong>8 / 15%</strong>"),
("Part des utilisateurs qui cliquent sur un lien : 1 % sous un résumé d’IA, 15 % sous des résultats classiques.","Part des visites sur Google avec un clic sur un résultat classique : 8 % quand un résumé d’IA s’affiche, 15 % sans (1 % pour les liens du résumé)."),
("Share of users who click on a link: 1% under an AI summary, 15% under standard results.","Share of Google visits with a click on a traditional result: 8% when an AI summary appears, 15% without (1% for links inside the summary).")]
n=0
for f in subprocess.check_output(["git","grep","-lE","1 / 15|cliquent sur un lien|click on a link","--","dist","traduction","variantes"],text=True).split():
    p=pathlib.Path(f);t=p.read_bytes().decode();s=t
    for a,b in reps: s=s.replace(a,b).replace(a.replace("’","'"),b)
    s=s.replace('"1 / 15 %"','"8 / 15 %"').replace('"1 / 15%"','"8 / 15%"')
    if s!=t: p.write_bytes(s.encode());n+=1
print(n)
