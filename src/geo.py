import pyarrow.parquet as pq,json,math
S=[r for r in pq.read_table('wa/st.parquet').to_pylist() if r['c'] and 'rail' in r['c'] and r['n']]
L=pq.read_table('wa/loc.parquet').to_pylist()
d=json.load(open('data.json'))['Y']
FIX={'Kuźnica':(23.648,53.512),'Pamarys':(23.995,54.912),'Smurgainys':(26.40,54.48),'Trakiškė':(23.126,54.243),'Voranavas':(25.316,54.147),'Berkhofas (prie Daugpilio)':(26.40,55.645),'Solai':(26.196,54.513),'Braziukai':(23.47,54.90),'Lekėčiai':(23.51,54.99),'Pavilkijys':(23.58,55.035),'Aukštoji Panemunė':(23.963,54.860),'Kauno senamiestis':(23.887,54.897),'Daugai':(24.33,54.37),'Šilutės kaimas':(21.470,55.343),'Paryžius':(2.359,48.880),'Užubalis':(25.21,55.949),'Miškas':(23.587,55.755),'Vyžaičiai':(25.694, 55.948),'Kulėšiai':(21.66, 55.354),'Miškonis':(25.283, 55.899),'Nausėda':(21.338, 56.088),'Ruveliai':(23.042, 56.011),'Tūriškis':(23.518, 54.376),'Eitkūnai':(22.726, 54.641),'Kalesninkai':(23.619, 54.382),'Skapiškis II':(25.202, 55.898),'Sirbiškiai':(25.214, 55.973),'Joniškis (plentas)':(23.617, 56.234),'Pavirčiuvis':(23.757, 56.258),'Raistas':(24.115, 54.956),'Aušros gatvė':(23.312, 55.94),'Tilžė':(21.89,55.08),'Karališkiai':(21.265,55.765),'Tarvydai':(21.232,55.86),'Paluknė':(21.465, 56.206),'Elkuzeme':(21.683, 56.439),'Montviliškis':(23.825, 55.475),'Skėmiai':(23.78, 55.557),'Toločiai':(23.224, 55.949),'Staponiškė':(22.831, 55.989),'Patyrėliai':(22.684, 55.997),'Germantas':(22.17, 55.982),'Griežpelkiai':(22.116, 55.202),'Lybiškė':(22.624, 55.335),'Ditava':(21.279, 55.598),'Sakutėliai':(21.419, 55.506),'Medeliai':(21.458, 55.435),'Fabrikas':(23.345, 54.541),'Miliai':(23.313, 54.417),'Zaviasai':(24.895, 54.732),'Pagojis':(25.032, 55.554),'Narušaičiai':(23.551, 55.966),'Stačiūnai':(23.626, 55.969),'Šukioniai':(23.716, 55.973),'Gailioniai':(24.062, 56.024),'Pamūšis':(23.979, 56.025),'Klemiškė':(21.191, 55.707),'Aglonėnai':(21.428, 55.614),'Plikiai':(21.28,55.79),'Dovilai':(21.38,55.68),'Smalininkai':(22.585,55.075),'Viešvilė':(22.39,55.07),'Vilkyškiai':(22.17,55.08),'Mikytai':(21.97,55.11),'Zemgalė':(26.51,55.7),'Pajiesys':(23.92, 54.843),'Venta':(22.296, 56.347),'Naujadvaris':(22.262, 56.374),'Dvarininkai':(23.381, 55.789),'Kertupis':(24.148, 54.907),'Kruveliai':(23.413, 54.737),'Kūtininkai':(22.982, 55.455),'Valiukiškis':(25.08, 55.843),'Mamaičiai':(23.487, 55.963),'Vilniaus gatvė':(23.312, 55.942),'Alksnėnai (Žemaitija)':(21.742, 55.942),'Noreikiai':(26.0, 55.945),'Ukmergė':(24.765,55.250),'Jadvygava':(24.340,55.097),'Ilgabradai':(24.430,55.130),'Pageležiai':(24.525,55.165),'Bernotiškis':(24.605,55.193),'Laibiškiai':(24.685,55.222),'Kriukai':(23.835,56.300),'Baltijskas':(19.900,54.655),'Železnodorožnas':(21.310,54.365),'Auksodė':(22.440,56.370),'Mekiai':(23.480,56.130),'Užhorodas':(22.300,48.610),'Jõgeva':(26.390,58.745),'Opsa':(26.830,55.530),'Vaškai':(24.210,56.170),'Meitenė':(23.730,56.400),'Rostovas':(39.700,47.220),'Druja':(27.450,55.790),'Šarkovščina':(27.47,55.37),'Olechnovičiai':(27.0996,54.1492),'Radoškovičiai':(27.24,54.15),'Jonavos miestas':(24.280,55.075),'Veikšiai':(23.898,56.283),'Indra':(27.534,55.879),'Slabodka':(27.180,55.690),'Braslavas':(27.050,55.640),'Rimšė':(26.430,55.720),'Varapajeva':(27.200,55.150),'Novodruckas':(27.480,55.150),'Berezvečius':(27.720,55.155),'Krulevščizna':(27.790,55.050),'Aleksotas':(23.900,54.883),'Pošnia':(23.836,54.377),'Ryga':(24.12,56.946),'Liepoja':(21.01,56.522),'Daugpilis':(26.53,55.874),'Gryva':(26.50,55.855),'Karaliaučius':(20.5,54.70),'Sovietskas':(21.89,55.07),'Černiachovskas':(21.81,54.63),'Gardinas':(23.84,53.687),'Lyda':(25.30,53.887),'Suvalkai':(22.94,54.10),'Vilniaus oro uostas':(25.281,54.642),'Grobin':(21.168,56.537),'Nesterovas':(22.571,54.630),'Skaistgiriai':(24.270,55.835),'Medikoniai':(24.250,55.883),'Daugpilis 3 km':(26.515,55.852)}
FAR=['Gdanskas','Romnai','Kremenčukas','Žytomyras','Čerkasai','Pryluky','Hrebinka','Myronivka','Znamjanka','Oleksandrija','Berdyčivas','Vapniarka','Rozdilna','Čopas','Hanoveris','Budapeštas','Debrecenas','Praha','Olomoucas','Košicė','Orša','Barysavas','Babruiskas','Kalinkavičiai','Ašmena','Zalesė','Prudai','Naujajelnia','Hancavičiai','Šumilina','Hlybokaje','Viazma','Luga','Ostrovas','Fastivas','Bila Cerkva','Dolynska','Dubnas','Luckas','Sambiras','Drohobyčius','Slovjanskas','Kramatorskas','Horlivka','Ovručius','Melitopolis','Gvardeiskas','Poleskas','Taganrogas','Tuapsė','Korostenis','Šepetivka','Koziatynas','Podilskas','Konotopas','Snovskas','Vorožba','Bachmačas','Sumai','Ilovaiskas','Černihivas','Nižynas','Džankojus','Smila','Asipovičiai','Znamenskas','Užhorodas','Opsa','Kvedariškis','Druskeniai','Švobiškis','Gružiai','Vaškai','Butniūnai','Lauksodis','Montviliškis','Skėmiai','Rostovas','Druja','Slabodka','Braslavas','Varapajeva','Novodruckas','Berezvečius','Krulevščizna','Rimšė','Meitenė','Narušaičiai','Stačiūnai','Šukioniai','Pamūšis','Gailioniai','Poilsis','Kalesninkai','Litiškis','Malomožaiskas','Nemanas','Kaplica','Boguševka','Rybnica','Adleris','Brianskas','Charkivas','Kyjivas','Gomelis','Lvivas','Sokulka','Varanavas','Rivnė','Zdolbunivas','Ivano-Frankivskas','Vinnycia','Žmerynka','Mykolajivas','Brestas','Odesa','Chersonas','Černivcai','Bukareštas','Sofija','Novorosijskas','Saratovas','Suchiničiai','Tambovas','Varšuva','Balstogė','Berlynas','Maskva','Miliai','Pušynas','Kamaika','Paluknė','Dainava','Pagojis','Smėlynė','Viesturi','Venta','Amaliai (Šiauliai)','Minskas','Sankt Peterburgas','Pskovas','Smolenskas','Vitebskas','Polockas','Talinas','Tartu','Elva','Jõgeva','Tamsalu','Tapa','Valga','Valmiera','Cėsis','Sigulda','Augustavas','Radomas','Kelcai','Krokuva','Poznanė','Stargardas','Ščecinas','Žalioji Gura','Viena']
AL={'Gudagojis':['Гудогай','Gudogai','Гудагай'],'Priekulė (Latvija)':['Priekule'],'Reņģe':['Reņģe','Reņģes'],'Porečjė':['Поречье','Парэчча','Поречье (Гродненский район)'],'Lūšė':['Lūšė','Leckava','Lūšė (Lūšės)'],'Kalvarija':['Kalvarija'],'Adutiškis':['Adutiškis'],'Elkuzeme':['Elkuzeme','Elkuzemes']}
nb={}
for y in d:
  for t in d[y]:
    for r in t['tr']:
      v=[s for s,c in zip(t['st'],r[2]) if c]
      for a,b in zip(v,v[1:]): nb.setdefault(a,set()).add(b);nb.setdefault(b,set()).add(a)
C={}
for n in nb:
  if n in FIX: C[n]=[FIX[n]];continue
  if n in FAR: continue
  k=[x.lower() for x in [n]+AL.get(n,[])]
  c=[(r['x'],r['y']) for r in S if r['n'].lower() in k or r['n'].lower().replace(' geležinkelio stotis','') in k]
  if not c: c=[(r['x'],r['y']) for r in L if r['n'] and r['n'].lower() in k]
  if c:C[n]=c
P={n:c[0] for n,c in C.items() if len({(round(x,1),round(y,1)) for x,y in c})==1}
D=lambda a,b:math.hypot((a[0]-b[0])*.57,a[1]-b[1])*111
for _ in range(6):
  for n in C:
    if n in P: continue
    q=[P[m] for m in nb[n] if m in P]
    if q:P[n]=min(C[n],key=lambda c:sum(D(c,z) for z in q)/len(q)); print('pick',n,[round(D(P[n],z)) for z in q],len(C[n]))
print('MISSING',{n:sorted(nb[n])[:3] for n in nb if n not in P and n not in FAR})
# detour sanity
for y in d:
  for t in d[y]:
    for r in t['tr']:
      v=[s for s,c in zip(t['st'],r[2]) if c and s in P]
      for a,b,c in zip(v,v[1:],v[2:]):
        if D(P[a],P[b])+D(P[b],P[c])>2.2*D(P[a],P[c])+25: print('DET',y,a,b,c)
json.dump({n:[round(x,3),round(y,3)] for n,(x,y) in P.items()},open('geo.json','w'),ensure_ascii=False)
print(len(P))
