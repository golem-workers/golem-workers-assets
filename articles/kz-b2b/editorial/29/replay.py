"""Synthetic dispatch exercise. No network or CRM writes."""
def decision(qtys, current, confirmed_absent=False):
    if len(qtys)>1 or any(q!=8 for q in qtys): return 'hold-discrepancy'
    if not current: return 'ask-register-owner'
    if qtys==[8]: return 'link-W-308'
    return 'authorize-one-attempt' if confirmed_absent else 'ask-register-owner'
cases=[([8],True,False,'link-W-308'),([],False,False,'ask-register-owner'),([10],True,False,'hold-discrepancy'),([8,8],True,False,'hold-discrepancy'),([],True,False,'ask-register-owner'),([],True,True,'authorize-one-attempt')]
for *args, expected in cases: assert decision(*args)==expected
print('6/6 decisions correct; 0 submissions; no service called.')
