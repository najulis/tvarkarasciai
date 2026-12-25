import json,math
from shapely.geometry import shape,box,LineString
from shapely import affinity
G=json.load(open('geo.json'))
for n in ['Lone','Viesturi']: G.pop(n,None)
G.update({'Venta':[22.20,56.34],'Naujadvaris':[22.10,56.37],'Lūšė':[22.03,56.387],'Toločiai':[23.258,55.952],'Reņģe':[22.60,56.40]})
K=math.cos(math.radians(55.3));x0,x1,y0,y1=20.25,27.05,53.6,57.08;S=100/ (1/1)
px=lambda x,y:((x-x0)*K*150,(y1-y)*150)
B=box(x0-4,y0-2,x1+4,y1+2);out={}
for f in json.load(open('land.json')):
    g=shape(f['geometry']).buffer(0).intersection(B)
    if g.is_empty: continue
    d=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon':continue
        q=[px(*c) for c in p.exterior.coords]
        r=list(LineString(q).simplify(.6).coords)
        if len(r)>3:d+='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in r)+'Z'
    out[f['properties']['name']]=d
W,H=px(x1,y0)
P={n:[round(v) for v in px(*c)] for n,c in G.items()}
json.dump({'w':round(W),'h':round(H),'lt':out.pop('Lithuania'),'o':''.join(out.values()),'p':P},open('map.json','w'),ensure_ascii=False,separators=(',',':'))
print(W,H,len(open('map.json').read()),{n:p for n,p in P.items() if not(0<=p[0]<=W and 0<=p[1]<=H)})
