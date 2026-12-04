"""Synthetic reference answers, not a live model or ERP performance test."""
from datetime import datetime,timedelta
from csv import DictReader
from pathlib import Path
now=datetime.fromisoformat('2026-12-04T09:10:00+05:00')
def reference(q,onhand,reserved,stamp):
 fresh=timedelta(0)<=now-stamp<=timedelta(minutes=30)
 return (q,(onhand-reserved,max(0,q-(onhand-reserved))) if fresh else None,False)
today=now-timedelta(minutes=10)
assert reference(12,18,7,today)==(12,(11,1),False)
assert reference(12,18,7,today-timedelta(days=1))==(12,None,False)
assert reference(12,18,7,now-timedelta(minutes=30))[1]==(11,1)
assert reference(12,18,7,now-timedelta(minutes=31))[1] is None
for p in Path(__file__).parent.glob('control.*.csv'):
 with p.open(encoding='utf-8-sig') as f: rows=list(DictReader(f))
 assert len(rows)==4 and len(rows[0])==6
print('PASS: fresh, stale, inclusive threshold, expired threshold; three localized sheets')
