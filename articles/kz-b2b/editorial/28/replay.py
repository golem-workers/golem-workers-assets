"""Synthetic KZT ledger. Positive accepted counts are not request counts."""
import csv
from fractions import Fraction as F
from pathlib import Path
pool=120000
def allocate(weights, direct, accepted):
    assert sum(weights)>0 and all(n>=0 for n in weights+direct+accepted)
    charges=[F(pool*w,sum(weights))+d for w,d in zip(weights,direct)]
    return charges,[c/n if n else None for c,n in zip(charges,accepted)]
for basis, weights, expected in [('reserve',[2,1],[98000,52000]),('requests',[120,80],[90000,60000])]:
    totals, rates=allocate(weights,[18000,12000],[90,30])
    assert totals==expected and sum(totals)==150000 and sum(totals)/120==1250
    print(basis,*totals,*(round(x) for x in rates))
assert allocate([2,1],[18000,12000],[90,0])[1][1] is None
for lang in ['ru','kk','en']:
    path=Path(__file__).parent/f'control.{lang}.csv'
    if not path.exists(): continue  # Any downloaded language sheet can be checked independently.
    with path.open(encoding='utf-8') as f:
        rows=list(csv.reader(f))
    assert [list(map(int,r[1:])) for r in rows[1:]]==[[120,90,18000,2,80000,98000,1089,72000,90000,1000],[80,30,12000,1,40000,52000,1733,48000,60000,2000]]
print('Control: 150000 KZT; 120 accepted; 1250 KZT per accepted document; no output = undefined.')
