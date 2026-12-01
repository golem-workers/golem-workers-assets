from pathlib import Path
import json
r=Path(__file__).parent;x=json.loads((r/'estimate-example.json').read_text());checks=[]
def check(name,v):
 assert v,name
 checks.append(name)
a=sum(t['a'] for t in x['rows']);b=sum(t['b'] for t in x['rows']);ca=a*x['rateKZT'];cb=b*x['rateKZT']+x['oneTimeRightsBKZT'];delta=ca-cb
check('A52hours',a==52);check('B36hours',b==36);check('avoided16hours',a-b==16);check('A780000KZT',ca==780000);check('Blabor540000KZT',b*x['rateKZT']==540000);check('Bsetup570000KZT',cb==570000);check('setupdifference210000KZT',delta==210000)
check('sixmonthsdelta120000',6*x['monthlyFeeDeltaBKZT']==120000);check('sixmonthsadvantage90000',delta-6*x['monthlyFeeDeltaBKZT']==90000);check('twelvemonthsBmore30000',delta-12*x['monthlyFeeDeltaBKZT']==-30000)
check('regressionsame',x['rows'][3]['a']==x['rows'][3]['b']==10);check('trainingsame',x['rows'][4]['a']==x['rows'][4]['b']==6)
def decision(c):
 return 'ready-for-human-evidence-review' if all(c.get(k) for k in ['version','licence','compatibility','evidence']) and not c['evidence'].startswith('synthetic') else 'clarify'
for i,c in enumerate(x['components']):check(f'component{i+1}clarify',decision(c)==c['expectedDecision'])
check('syntheticexplicit',x['synthetic'] is True)
out={'result':'PASS','scope':'local arithmetic and declared-field routing only;not evidenceauthenticity,liveintegration,securityorLLMbenchmark','checks':checks};(r/'artifact-qa.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
