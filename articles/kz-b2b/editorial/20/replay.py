"""Fictional tariff v1. Standard library only; not a carrier quote or an AI test."""
rates={'A':(2000,350),'B':(3200,500)}
def estimate(zones,grams):
    if len(set(zones))!=1 or not zones or zones[0] not in rates: return None
    if type(grams) is not int or grams<=0: return None
    base,step=rates[zones[0]]
    return base+step*((max(0,grams-5000)+999)//1000)
cases=[(['A'],5000,2000),(['A'],5001,2350),(['A'],6000,2350),(['A'],6001,2700),(['B'],5001,3700),(['A','B'],5001,None),([],5001,None),(['X'],5000,None),(['A'],0,None),(['A'],None,None)]
if __name__=='__main__':
    for z,g,expected in cases: assert estimate(z,g)==expected,(z,g)
    print(f'{len(cases)} reference cases passed; None means no price.')
