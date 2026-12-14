"""Reproduce the synthetic Q-17 timeline. Minutes from 09:00 Almaty."""
def timeline(draft_minutes, reply_minute):
    draft=set(range(20,20+draft_minutes))
    wait=set(range(10,reply_minute))
    finish=max(20+draft_minutes,reply_minute)+20
    active=set(range(10))|draft|set(range(finish-20,finish))
    return finish,len(active),len(wait),len(active&wait),finish-len(active)
for args,expected in [((15,100),(120,45,90,15,75)),((5,100),(120,35,90,5,85)),((15,70),(90,45,60,15,45))]:
    result=timeline(*args)
    assert result==expected
    print(args, result)
