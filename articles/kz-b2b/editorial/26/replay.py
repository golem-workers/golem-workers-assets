"""Fictional K-12 price schedule. Python 3; no network or third-party packages."""
from datetime import date

def day(value):
    return date.fromisoformat(value)

rows = [('A', day('2026-12-01'), day('2026-12-15'), 18000),
        ('B', day('2026-12-15'), day('2026-12-31'), 19200)]
cases = [('2026-12-14', ('A',), 216000), ('2026-12-15', ('A','B'), None),
         ('2026-12-16', ('B',), 230400), ('2027-01-01', (), None)]

def quote(schedule, dispatch):
    eligible = sorted((key, rate) for key, start, end, rate in schedule
                      if start <= day(dispatch) <= end)
    return tuple(key for key, _ in eligible), eligible[0][1] * 12 if len(eligible) == 1 else None

for dispatch, ids, amount in cases:
    assert quote(rows, dispatch) == quote(rows[::-1], dispatch) == (ids, amount)
    print(dispatch, ids, amount if amount is not None else 'HOLD')
corrected = [('A', rows[0][1], day('2026-12-14'), 18000), rows[1]]
assert quote(corrected, '2026-12-15') == (('B',), 230400)
assert (19200 - 18000) * 12 == 14400
print('corrected schedule: B / 230400; disputed difference: 14400 KZT')
