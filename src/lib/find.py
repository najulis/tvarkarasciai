import re
def pages(p):
    r=set()
    for q in p.replace('p.','').split(','):
        a=[int(x) for x in re.findall(r'\d+',q)]
        if len(a)==2 and 0<a[1]-a[0]<15: r|=set(range(a[0],a[1]+1))
        elif a: r|=set(a[:2])
    return r
