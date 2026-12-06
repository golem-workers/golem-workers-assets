"""Reference visibility policy on fictional records. No model or live system is queried."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Card:
    rule:str
    revision:str
    approved:bool
    active:bool
MARK='QAR-17'
RULE='request unloading gate number'
def recall(user, space, card):
    if user not in {'A','B'}: return {}
    if space=='personal': return {'mnemonic':MARK,'idea':RULE} if user=='A' else {}
    if space=='team' and card and card.approved and card.active:
        return {'rule':card.rule,'source':card.revision}
    return {}
if __name__=='__main__':
    states=[None,Card(RULE,'D-1',True,True),Card(RULE,'D-1',True,False)]
    for card in states:
        for user in ['A','B']:
            team=recall(user,'team',card)
            assert team==({'rule':RULE,'source':'D-1'} if card and card.active else {})
            assert MARK not in str(team)
            assert (MARK in str(recall(user,'personal',card)))==(user=='A')
    assert not recall('B','team',Card(RULE,'D-1',False,True))
    assert not recall('outsider','team',states[1])
    print('PASS: 12 user/space/state combinations and two negative controls. Not an LLM test.')
