import json,math,sys
D=json.load(open('data.json'));P=json.load(open('geo.json'))
d=lambda a,b:math.hypot((a[0]-b[0])*.57,a[1]-b[1])*111
for y in sys.argv[1:]:
    of=D['O'].get(y,{});miss=set();n=0
    for t in D['Y'][y]:
        for no,dy,v,*_ in t['tr']:
            n+=1;pr=None;of={**D['O'].get(y,{}),**t.get('of',{})}
            for s,x in zip(t['st'],v):
                if not x: continue
                q=[int(z[:2])*60+int(z[3:])+of.get(s,0) for z in x.split('/')]
                if s not in P: miss.add(s)
                if len(q)>1:
                    w=(q[1]-q[0])%1440
                    if w>50: print(y,no,s,'WAIT',x)
                if pr:
                    dt=(q[0]-pr[1])%1440
                    if s in P and pr[0] in P:
                        k=d(P[s],P[pr[0]])
                        if dt>600 or dt<k/115*60-1.5 or dt>k*1.35/28*60+7: print(y,t['t'],no,pr[0],pr[2],s,x,f'{k:.0f}km {dt}min')
                    elif dt>600: print(y,no,pr[0],s,x,dt)
                pr=(s,q[-1],x)
    print(y,n,'no coords:',sorted(miss))
