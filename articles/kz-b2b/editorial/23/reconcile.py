"""Teaching fixture: signed postings from one reporting interval, in KZT."""
import csv
from datetime import datetime
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('ledger.csv').open()))
def result(cut):
    if len({r['id'] for r in rows})!=len(rows): raise ValueError('duplicate posting')
    picked=[r for r in rows if datetime.fromisoformat(r['posted_at'])<=datetime.fromisoformat(cut)]
    return [r['id'] for r in picked],sum(int(r['amount_kzt']) for r in picked)
for time,ids,total in [('17:59','S1 S2',1200000),('18:00','S1 S2 R1',1130000),('18:01','S1 S2 R1 R2',1090000)]:
    got=result('2026-12-04T'+time+':00+05:00')
    assert got==(ids.split(),total)
    print(time, *got)
