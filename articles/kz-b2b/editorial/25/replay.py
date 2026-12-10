"""Synthetic approval exercise. No external systems or customer records."""
def decision(revision, votes):
    current = {(role, answer) for rev, role, answer in votes if rev == revision}
    if any((role, 'no') in current for role in ('sales', 'finance')):
        return 'revise'
    if all((role, 'yes') in current for role in ('sales', 'finance')):
        return 'ready for human release'
    return 'hold'

a = (1, 'sales', 'yes')
for name, rev, votes, expected in [
    ('A', 1, [a, a], 'hold'),
    ('B', 1, [a, (1, 'finance', 'no')], 'revise'),
    ('C', 2, [a, (1, 'finance', 'no'), (2, 'finance', 'yes')], 'hold'),
    ('D', 2, [(2, 'sales', 'yes'), (2, 'finance', 'yes')], 'ready for human release'),
]:
    actual = decision(rev, votes)
    assert actual == expected
    print(name, rev, actual, sep=' | ')
assert 1_000_000 * (100-8)//100 == 920_000
assert 1_000_000 * (100-5)//100 == 950_000
