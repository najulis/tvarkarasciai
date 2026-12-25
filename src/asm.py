import re
h=open('base/head_v2.html').read();A=open('base/app_v2.js').read().split('\n');H=open('base/hist_v2.js').read()
head='\n'.join(A[1:7]);i=[k for k,l in enumerate(A) if l.startswith('const src=')][0];j=[k for k,l in enumerate(A) if ' ---------- today' in l][0]
src='\n'.join(A[i:j]).strip();g0=[k for k,l in enumerate(A) if l.startswith('const F=n=>')][0];g1=[k for k,l in enumerate(A) if l.startswith("$('dx')")][0]
gal='\n'.join(A[g0:g1+1])
app=open('app.js').read().replace('/*HEAD*/',head).replace('/*SRC*/',src).replace('/*GAL*/',gal).replace('/*HIST*/',H)
root=re.search(r':root\{.*?\n(?=\*\{)',h,re.S).group(0)
page=open('page.html').read()
page=page.replace('{{ROOT}}',root)
import json,os
D=json.load(open('data2.json'));D['M']=json.load(open('map.json'))
if os.path.exists('pre.json'): D['PRE']=json.load(open('pre.json'))
_sn=[l for l in open('app.js') if l.startswith('const SN=')][0];kept=set()
for yy,y in D['Y'].items():
    for t in y:
        if t['og'] and not('{{' in t['s'] or re.match(r'<a [^>]*>[^<|]*\|[^<|]*<',t['s']) and not re.search(r'[{,]'+yy[:4]+r':\[',_sn)): t['s']=''
        elif t['og']: kept.add(yy)
print('KEPT',sorted(kept))
page=page.replace('{{MW}}',str(D['M']['w'])).replace('{{MH}}',str(D['M']['h']))
# svetainė tik lietuviška: iš šaltinių aprašų išmetamas angliškas tekstas
def lt(s): return re.sub(r'(?:LTG Link, PDF|LTG Link) timetable, valid from 13 December 2026','LTG Link tvarkaraštis nuo 2026-12-13',re.sub(r'\{\{([^|{}]*)\|[^{}]*\}\}',r'{{\1|}}',re.sub(r'(<a [^>]*>[^<|]*)\|[^<|]*<',r'\1|<',s)))
for y in D['Y'].values():
    for t in y:
        t['s']=lt(t['s'])
        for r in t['tr']:
            for i,v in enumerate(r):
                if i!=2 and isinstance(v,list) and len(v)==2 and all(isinstance(q,str) for q in v): r[i]=v[:1]
for y in D['N'].values():
    for g in y: g['s']=g['s'][:1]
_L=sorted({t['s'] for y in D['Y'].values() for t in y if t['s']});_I={x:i for i,x in enumerate(_L)};D['SS']=_L
for y in D['Y'].values():
    for t in y: t['s']=_I[t['s']] if t['s'] else ''
data=json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open('../index.html','w').write(page.replace('{{DATA}}',data).replace('{{APP}}',app))
