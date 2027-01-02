import json,re,os,glob,shutil
from PIL import Image,ImageChops
OUT='../img/'
for f in glob.glob(OUT+'p*.jpg')+glob.glob(OUT+'o*.jpg'): os.remove(f)
W='https://commons.wikimedia.org/w/index.php?title=File:LT_train_timetables_%s.pdf&page=%d'
# (year, first page, last page) -> shot, pdf page
V={'1930':('1930-05-15',[]),'1931':('1931-05-15',[]),'1932':('1932-05-22',[]),'1933':('1933-05-15',[]),'1934':('1934-05-15',[]),'1936':('1936-10-15',[]),'1937':('1937-05-22',[]),'1938':('1938-07-01',[]),'1961':('',[]),'1941':('1941-01-28',[]),'1940':('1940-06-16',[]),'1947':('',[]),'1950':('',[]),
'1929':('1929-05-15',[(14,15,119,7),(16,17,130,8),(18,18,61,9),(19,19,81,9),(20,20,82,10),(21,21,83,10),(22,23,84,11),(24,24,85,12),(25,25,86,13),(26,27,87,14),(28,29,120,15)]),
'1935':('1935-10-06',[]),
'1939x':('1939-10-01',[(2,3,91,3),(4,5,90,4),(6,7,92,5),(8,9,93,6),(10,11,103,7),(12,12,9,8),(13,13,6,8),(14,14,7,9),(16,17,94,10),(18,19,95,11),(20,21,96,12),(22,23,97,13),(24,25,98,14),(26,27,99,15),(28,29,100,16),(30,31,101,17),(32,32,102,18)]),

'1959':('1959',[(8,9,116,6),(10,11,117,7),(13,13,122,8),(14,15,64,9),(16,17,118,10),(20,21,104,12),(22,23,105,13),(24,25,106,14),(31,31,115,17),(32,33,107,18),(34,35,108,19),(36,37,109,20),(38,39,110,21),(40,40,25,22),(42,43,112,23),(44,45,113,24),(46,47,114,25)]),
'1962':('1962_summer',[(70,71,76,37),(72,73,78,38),(146,147,32,75),(148,149,33,76),(172,173,43,88),(212,213,74,108),(214,215,79,109),(244,245,28,124)])}
OWN={('1959','Ryg'):'15, 40',('1959','Lie'):'15, 40',('1959','Kau'):'22',('1959','Maž'):'22',('1962','Ryg'):'146–148, 244–245',('1962','Lie'):'146–148, 244–245',('1962','Kau'):'172–173',('1962','Maž'):'172–173'}
D=json.load(open('data.json'));sz={}
def trim(shot,name):
    m=Image.open(glob.glob(f'shots/{shot:03d}.*')[0]).convert('L')
    # the canvas sits top-left; page background beyond it is pure white
    b=ImageChops.invert(m).point(lambda v:255 if v>2 else 0).getbbox();m=m.crop((0,0,b[2],b[3]))
    m.save(OUT+name+'.jpg',quality=72,optimize=True);sz[name]=m.size
for y,ts in D['Y'].items():
    for t in ts:
        og=[]
        if y in V and 'C150000461461' not in t['s'] and 'Kursbuch' not in t['s'] and 'Polish State' not in t['s'] and not t['s'].startswith('<a href="https://www.railwaymuseum'):
            b,rows=V[y];p=t['p'] if t['p'] else OWN.get((y,t['t'][:3])) if '1962' in t['s'] and '1959' in t['s'] else re.search(r'p\. ([\d, –]+)',re.sub('<.*?>','',t['s'])).group(1)
            pg=[]
            for q in p.replace('p.','').strip(' ,').split(','):
                a=[int(x) for x in q.strip().split('–')];pg+=range(a[0],a[-1]+1)
            seen=[]
            for n in pg:
                r=next((r for r in rows if r[0]<=n<=r[1]),None)
                if y in('1935','1930','1931','1932','1933','1934','1936','1937','1938','1940','1941','1947','1950','1961','1962'):
                    e=n-n%2;r=(e,e+1,0,e//2+(1 if y=='1950' else 3 if y=='1935' else 2))
                assert r,(y,t['t'],n)
                if r in seen: continue
                seen.append(r);nm=f'o{y}-{r[0]}'
                if nm not in sz:
                    if y in('1935','1930','1931','1932','1933','1934','1936','1937','1938','1940','1941','1947','1950','1961','1962'):
                        shutil.copy(f's{y[2:]}/{r[3]}.jpg',OUT+nm+'.jpg');sz[nm]=Image.open(OUT+nm+'.jpg').size
                    else: trim(r[2],nm)
                og.append([nm,f'p. {r[0]}' if r[0]==r[1] else f'p. {r[0]}–{r[1]}',W%(b,r[3]) if y not in('1947','1950','1961') else 'https://rail-club.ru/forum/viewtopic.php?f=7&t=16269'])
        elif y=='1901' and 'table' in t['s'] and 'periodika' not in t['s']:
            f,g=('s55','p. 12') if 'table 55' in t['s'] else ('s94','p. 40');og=[[f,g,'https://archive.org/details/ukazatelzheleznodorozhnyhparohodnyhiin75']]
        elif y=='1916' and 'Reylaender' in t['s']: og=[[f,'Wikimedia Commons' if f=='s16a' else '','https://commons.wikimedia.org/wiki/File:Schaulen_Fahrplan_1916.jpg'] for f in('s16a','s16b','s16c')]
        t['og']=og
for f in glob.glob(OUT+'s*.jpg'): sz[os.path.basename(f)[:-4]]=Image.open(f).size
# 1963-1990: several book pages to one file
SPR={'1999':[('99u','Ukrainian')],'2000':[('00u','Ukrainian')],'2021':[('21v','2021-03-01')],'1951':[('51cia','CIA')],'1952':[('51cia','CIA')],'1959':[('59m','Komunistinis'),('59p','')],'1998':[('98u','Ukrainian'),('98r','Riga station')],'1962':[('62p','')],'1969':[('69b','USSR'),('69v','USSR'),('69p','')],'1970':[('69p','')],'1870':[('1870','')],'1881':[('1881','')],'1884':[('1884','')],'1885':[('1885','')],'1886':[('1886','')],'1903':[('1903','')],'1909':[('1909',''),('09r','18 April 1909')],'1910':[('1910',''),('10w','17 September 1910')],'1908':[('07','')],'1878':[('1878','')],'1890':[('1890','')],'1895':[('1895','19 May'),('1895b','18 May')],'1874':[('1874','')],'1876':[('1876','')],'1883':[('1883','Kurländische'),('1883b','Libausche'),('83r','Handels-Zeitung')],'1889':[('1889','')],'1891':[('1891','')],'1892':[('1892','')],'1893':[('1893','')],'1894':[('1894','')],'1896':[('1896','Kursbuch'),('96r','Düna Zeitung')],'1899':[('1899','Libausche Zeitung'),('99r','Düna Zeitung')],'1900':[('1900','')],'1901':[('01v','Libausche')],'1902':[('1902','')],'1904':[('1904','13 October'),('1904b','12 October'),('1904c','13 April'),('04v','Vilniaus žinios')],'1906':[('1906b','20 May'),('06v','Vilensky')],'1861':[('1861','')],'1880':[('1880','')],'1887':[('1887','')],'1888':[('1888','')],'1911':[('1911','Sleeping')],'1920':[('20w','No. 55'),('20f','No. 79'),('20','')],'1905':[('05','Sleeping'),('1905b','Libausche'),('05r','17 October 1905')],'1897':[('97','')],'1921':[('21','Railways timetable'),('21j','Litwa, 1921')],'1957':[('57p','')],'1958':[('58p','')],'1960':[('60p','')],'1971':[('71p',''),('69p',''),('71u','Southern')],'1972':[('72p',''),('71u','Southern')],'1973':[('73p','')],'1966':[('65c','Belarusian'),('65p','')],'1968':[('68s','Vienyb'),('67',''),('67p','')],'1977':[('76v','Latvi'),('77e','Eston'),('77p','')],'1948':[('48d','Nr. 68'),('48','')],'1976':[('76v','Latvi'),('76p','')],'1979':[('79v','Latvi'),('79d','Prydniprovska Railway staff'),('79p','')],'1912':[('12',''),('12s','February 1912')],'1945':[('45','')],'1949':[('49','')],'1946':[('46','')],'1862':[('62','')],'1863':[('63','')],'1864':[('64','')],'1865':[('65','')],'1866':[('66','')],'1868':[('68','')],'1869':[('69','')],'1871':[('71','')],'1872':[('72','')],'1873':[('73','')],'1877':[('77','')],'1875':[('75','')],'1879':[('79','')],'1882':[('82','')],'1898':[('98','')],'1907':[('07','')],'1916':[('1916a','No. 100'),('1916b','No. 99'),('1916c','No. 102'),('1916d','No. 103')],'1914':[('14','')],'1919':[('19k','No. 62'),('19p','Polish State'),('19l','Libausche')],'1929':[('29p','Polish State')],'1930':[('30p','Polish State')],'1931':[('31p','Polish State')],'1932':[('32p','Polish State')],'1933':[('33p','Polish State')],'1934':[('34p','Polish State')],'1935':[('35p','Polish State')],'1936':[('36p','Polish State')],'1937':[('37p','Polish State')],'1938':[('38p','Polish State')],'1913':[('13','')],'1917':[('17','')],'1922':[('22p','Polish State'),('22e','Ekonomists'),('22v','Valdības'),('22','')],'1923':[('23p','Polish State'),('23r','31 May 1923: Latvian'),('23','')],'1924':[('24p','Polish State'),('24','')],'1925':[('25p','Polish State'),('25','')],'1926':[('26p','Polish State'),('26','')],'1927':[('27p','Polish State'),('27','')],'1928':[('28p','Polish State'),('28','')],'1939':[('39','Tarnybinis'),('39k','Kursbuch'),('39p','Polish State')],'1941':[('41k','Kursbuch')],'1942':[('42k','')],'1943':[('43k','')],'1944':[('44k','')],'1963':[('63b','Baltic Railway staff'),('63c','Baltic Railway staff'),('63p','')],'1964':[('64b','USSR'),('64v','USSR'),('64p','')],'1965':[('65b','Belarusian'),('65c','Belarusian'),('65p','')],'1967':[('67',''),('67v','USSR'),('67p','')],'1974':[('74','USSR'),('74w','USSR'),('74v','Latvi')],'1975':[('74','USSR'),('74v','Latvi'),('75p','')],'1978':[('78',''),('77e','Eston'),('78p','')],'1980':[('80','1980'),('80w','1980–81'),('79d','Prydniprovska Railway staff'),('79p','')],'1981':[('81w','USSR'),('81','Baltic')],'1982':[('82w','USSR passenger'),('82b','USSR passenger'),('82','USSR passenger'),('82d','Prydniprovska Railway staff')],'1983':[('83','Baltic'),('83x','Baltic'),('83b','Belarusian')],'1984':[('84',''),('84w','')],'1985':[('85','Baltic'),('85v','Vilnius')],'1986':[('86','Baltic'),('86x','Baltic'),('86l','Lviv Railway staff'),('85v','Vilnius')],'1987':[('87',''),('87w',''),('86l','Lviv Railway staff')],'1988':[('88','USSR'),('88w','USSR'),('88v','Vilnius')],'1989':[('89','Baltic'),('89x','Baltic'),('89y','Baltic'),('89b','Baltic'),('88v','Vilnius')],'2008':[('08x','')],'2007':[('07x','')],'2005':[('05x','staff timetable')],'2004':[('04x','')],'2002':[('02x','')],'1996':[('96l','Lietuvos geležinkelių keleivinių')],'1990':[('90','Baltic'),('90x','Baltic'),('90y','Baltic'),('90o','October Railway staff'),('90u','Odesa Railway staff')],'1991':[('90','27 May 1990')]}
import sys;sys.path.insert(0,'lib')
from find import pages
for f in glob.glob(OUT+'n*.webp'): os.remove(f)
for f in glob.glob(OUT+'q*.webp'): os.remove(f)
for y,L in SPR.items():
    for k,flt in L:
        p=f'spr/{k}.json'
        if not os.path.exists(p): continue
        J=json.load(open(p));used=set()
        for t in D['Y'][y]:
            if not t['p'] or (k[-1]=='p')!=('Polish State' in t['s']) or (t.get('cy') and k not in('71u','79d','86l','85v','88v','90','65','65c','67','76v','74','74v','77e','65p','67p','69p','79p')) or flt not in re.sub('<a href="[^"]*">','',t['s']): continue
            href=re.findall(r'<a href="([^"]+)"',t['s']);h=[u for u in href if 'rail-club' in u] or href or ['https://rail-club.ru/forum/viewtopic.php?f=7&t=16269']
            seen={o[0] for o in t['og']}
            for n in sorted(pages(t['p'])):
                m=J['P'].get(str(n))
                if m and m not in seen: seen.add(m);used.add(m);t['og'].append([m,f'p. {n}',h[0]])
        for m in sorted(used): sz[m]=J['Z'][m]
        for b in sorted({m.split('#')[0] for m in used}): shutil.copy(f'spr/{b}.webp',OUT)
# older books: several pages to one file as well (an artifact holds at most 512 files)
import hashlib,collections,concurrent.futures as F
SPO='spo/';os.makedirs(SPO,exist_ok=True)
for f in glob.glob(OUT+'r*.webp'): os.remove(f)
G=collections.defaultdict(list)
for nm in sz:
    if nm[0]=='o': G[nm[1:5]].append(nm)
ren={};J=[]
for y,L in G.items():
    L.sort(key=lambda n:int(n.split('-')[1]))
    for i in range(0,len(L),6):
        g=L[i:i+6];w=max(sz[n][0] for n in g);H=sum(sz[n][1] for n in g);b=f'r{y}-{i//6}';top=0;J.append((b,g,w,H))
        for j,n in enumerate(g): ren[n]=f'{b}#{j}';sz[f'{b}#{j}']=[w,sz[n][1],top,H];top+=sz[n][1]
def mk(a):
    b,g,w,H=a;h=hashlib.md5(b''.join(open(OUT+n+'.jpg','rb').read() for n in g)).hexdigest()[:12];c=f'{SPO}{b}-{h}.webp'
    if not os.path.exists(c):
        S=Image.new('L',(w,H),255);yy=0
        for n in g: m=Image.open(OUT+n+'.jpg').convert('L');S.paste(m,(0,yy));yy+=m.height
        S.save(c,quality=62,method=4)
    shutil.copy(c,OUT+b+'.webp')
list(F.ThreadPoolExecutor(4).map(mk,J))
for n in ren: os.remove(OUT+n+'.jpg');del sz[n]
for ts in D['Y'].values():
    for t in ts:
        for o in t['og']: o[0]=ren.get(o[0],o[0])
# pages of the books after 1990 and single timetables, matched by lnk/*.json (made from the scans of the linked books)
import html
_L=json.load(open('lnk/lnk.json'));_A=open('app.js').read();_P=re.search(r"P26=\{(.*?)\}",_A)[1];_P=dict(re.findall(r"'([a-z\-]+)':'([^']+)'",_P));_B=re.search(r"B26='([^']+)'",_A)[1]
_T=[]
for f in sorted(glob.glob('lnk/*.json')):
    if f!='lnk/lnk.json':_T.append(json.load(open(f)))
_X='https://rail-club.ru/forum/viewtopic.php?f=7&t=16269'
for y in D['Y']:
    for t in D['Y'][y]:
        if t['og'] or t.get('cy') or not t['tr']: continue
        us=[html.unescape(u) for u in re.findall(r'href="([^"]+)"',t['s'])]
        for u in us:
            for n,w,h in _L.get(u,[]): sz[n]=[w,h,0,h];t['og'].append([n,'',u])
        if not t['og'] and y=='2027' and t['p'] in _P:
            for n,w,h in _L.get('P26:'+t['p'],[]): sz[n]=[w,h,0,h];t['og'].append([n,'',_B+_P[t['p']]+'.pdf'])
        if not t['og']:
            k=f"{y}|{t['t']}|{t['p']}|{t['tr'][0][0]}|{t['tr'][0][2][0]}"
            for J in _T:
                if k in J['T']:
                    for n,l in J['T'][k]: sz[n]=J['Z'][n];t['og'].append([n,l,us[0] if us else _X])
                    break
# timetables carried over into the next year: the same book pages as in the year they come from
_K=lambda t:(t['s'],t['p'],t['t']);_G={}
for y in D['Y']:
    for t in D['Y'][y]:
        if t['og'] and not t.get('cy'): _G.setdefault(_K(t),t['og'])
for y in D['Y']:
    for t in D['Y'][y]:
        if t.get('cy') and not t['og'] and _K(t) in _G: t['og']=[list(o) for o in _G[_K(t)]]
# newspaper cuttings: full tables and notices that give one time only
N={};y=None
for l in open('skelbimai.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[:2]=='Y ': y=l[2:];continue
    if l[:2]=='S ':
        u,lt,en,im=l[2:].split('|');im='' if im=='-' else im
        if im:
            z=Image.open(f'skelb/{im}.webp').size;sz[im]=[z[0],z[1],0,z[0]];shutil.copy(f'skelb/{im}.webp',OUT)
        g={'u':u,'s':[lt,en],'i':im,'r':[]};N.setdefault(y,[]).append(g);continue
    h,v=l.split(': ',1);m=re.match(r'(.*?)([*S]?)$',h)
    g['r'].append([m[1],m[2],[[p.rsplit(' ',1)[0]]+[q if q!='-' else '' for q in p.rsplit(' ',1)[1].split('/')] for p in v.split('; ')]])
for y,G in N.items():
    D['Y'].setdefault(y,[])
    for t in D['Y'][y]:
        for g in G:
            if g['i'] and g['u'] in t['s']: t['og'].append([g['i'],t['p'],g['u']])
D['N']=N;D['Y']=dict(sorted(D['Y'].items(),key=lambda k:k[0]))
D['Z']=sz
json.dump(D,open('data2.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(sz),0 and sum(os.path.getsize(f) for f in glob.glob(OUT+'*.jpg'))//1024,'KB',sz)
