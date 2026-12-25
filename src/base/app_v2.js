{
const $=i=>document.getElementById(i),A=(u,t)=>`<a href="${u}">${t}</a>`,P=n=>`https://periodika.lv/viewerOpener?id=${n}&isArticle=true`;
const X=(a,b)=>`<x lang="lt">${a}</x><x lang="en">${b}</x>`;
let lang='lt';try{lang=localStorage.getItem('mz-lang')||'lt'}catch(e){}
const L=(a,b)=>lang=='lt'?a:b,esc=t=>t.replace(/</g,'&lt;');
const mm=t=>{const[a,b]=t.split(':');return a*60+ +b},hm=m=>{m=(m+1440)%1440;return String(m/60|0).padStart(2,'0')+':'+String(m%60).padStart(2,'0')};
const dur=m=>L(`${m/60|0} val. ${m%60} min.`,`${m/60|0} h ${m%60} min`);
const LTN={'Riga':'Ryga','Liepāja':'Liepoja','Berlin':'Berlynas','Paris':'Paryžius','London':'Londonas','Tallinn':'Talinas','Moscow':'Maskva','Leningrad':'Leningradas','St Petersburg':'Sankt Peterburgas','Königsberg':'Karaliaučius','Danzig':'Dancigas'},nm=n=>lang=='lt'?(LTN[n]||n):n;
const lab=t=>{let[a,b]=t.split('|');if(b&&a.includes(', ')){const c=a.indexOf(', ');b=a.slice(0,c)+', '+b}t=lang=='lt'?a:(b||a);
 if(lang=='lt'){for(const[q,r]of[['Leave train','Atostogininkų'],['Leave','Atostogininkų'],['Latvian train','Latvijos traukinys'],['Lithuanian train','Lietuvos traukinys'],['Passenger','Keleivinis'],['Pass.','Keleiv.'],['Mixed','Mišrusis'],['Fast','Greitasis'],['Local','Vietinis'],['Mail','Pašto'],['Diesel','Dyzelinis'],['Night','Naktinis'],['Day','Dieninis'],['Lith.','Lietuvos'],['No.','Nr.'],['LV ','Latvijos ']])t=t.replace(q,r)}
 else t=t.replace('Nr.','No.').replace('LV ','Latvian ');return t};
const src=t=>{if(lang=='en')return t.replace('rusų k.','in Russian').replace('Lietuvos geležinkelių tarnybinis tvarkaraštis','Lithuanian Railways staff timetable').replace(/Lietuvos geležinkeli[ųo]+ tvarkaraštis/g,'Lithuanian Railways timetable').replace('m. vasara<','<').replace('„Kelionių vadovas“','Kelionių vadovas travel guide').replace('m. trumpas tvarkaraštis','short timetable').replace('m. vasaros tarnybinis tvarkaraštis','summer staff timetable');
 for(const[a,b]of[['Official Russian railway guide, winter 1901–02','Oficialus Rusijos geležinkelių vadovas, 1901–1902 m. žiema'],['Official guide to railway, steamer and other passenger services, issue 15','Oficialus geležinkelių ir garlaivių vadovas, Nr. 15'],['Checked against the page image.','Patikrinta pagal puslapio vaizdą.'],['Checked against the page images.','Patikrinta pagal puslapių vaizdus.'],['Machine-read text, in local Libau and Riga time. The minutes for the evening departure from Riga are unreadable.','Kompiuterio atpažintas tekstas, vietos laikas. Vakarinio išvykimo iš Rygos minutės neįskaitomos.'],['Only one time is printed for each stop here.',''],['The Klaipėda departure of 13:23 may be a misreading.',''],['Trains to Šiauliai are not listed.',''],['Only departure times are printed for this station.','Šioje stotyje nurodytas tik išvykimo laikas.'],['Machine-read text.','Kompiuterio atpažintas tekstas.'],['(Old Style)','(senuoju stiliumi)'],['from 15 October 1901','nuo 1901 m. spalio 15 d.'],['Copied from a photograph of the original; the trains shown are those at Murawjewo West.','Perrašyta iš originalo nuotraukos.'],['Photograph of the original.','Originalo nuotrauka.'],['Poster “Fahrplan vom 10. Juli 1916”, Military Railway Directorate 8, Schaulen','Plakatas „Fahrplan vom 10. Juli 1916“, 8-oji karinė geležinkelių direkcija, Šiauliai'],['printed by J. Reylaender & Sohn, Tilsit','spausdino J. Reylaender & Sohn, Tilžė'],['Baltic Railway staff timetables','Pabaltijo geležinkelio tarnybiniai tvarkaraščiai'],['Baltic Railway staff timetable','Pabaltijo geležinkelio tarnybinis tvarkaraštis'],['Lithuanian Railways passenger timetable','Lietuvos geležinkelių keleivinis tvarkaraštis'],['Lithuanian Railways timetable','Lietuvos geležinkelių tvarkaraštis'],['Latvian Railways staff timetable','Latvijos geležinkelio tarnybinis tvarkaraštis'],['Latvian Railways notice, 30 March 1940','Latvijos geležinkelio skelbimas, 1940-03-30'],['Short passenger timetable of the USSR','Trumpas SSRS keleivinių traukinių tvarkaraštis'],['Latvian press, December 1934','Latvijos spauda, 1934 m. gruodis'],['Distances follow the 1991 edition.','Atstumai pagal 1991 m. leidimą.'],['Distances are from the 1975 and 1991 timetables.','Atstumai pagal 1975 ir 1991 m. tvarkaraščius.'],['Distances are from the 1916 poster and Soviet timetables.','Atstumai pagal 1916 m. plakatą ir sovietinius tvarkaraščius.'],['Distances are from the Soviet timetables.','Atstumai pagal sovietinius tvarkaraščius.'],['Distances are from the 1976 and 1990 timetables, and the one for Sodai is estimated.','Atstumai pagal 1976 ir 1990 m. tvarkaraščius, Sodų atstumas apytikris.'],['Scans from','Skenuota:'],['Other local trains may have run.',''],['The Riga–Klaipėda trains 681 and 682 are from the','Ryga–Klaipėda traukiniai 681 ir 682 pagal'],['1991 edition','1991 m. leidimą'],['LTG Link yearly timetable from 13 December 2026','LTG Link metinis tvarkaraštis nuo 2026-12-13'],['LTG Link timetable, valid from 13 December 2026','LTG Link tvarkaraštis nuo 2026-12-13'],['the track works timetable','kelio remonto tvarkaraštis'],['Check ','Prieš kelionę pasitikrinkite '],[' before you travel.','.'],['printed page','p.'],['pages ','p. '],['PDF page','PDF p.'],['page ','p. '],['tables ','lentelės '],['table ','lentelė '],['editions ','leidimai '],['trains ','traukiniai '],['printed in Lietuva','išspausdinta „Lietuvoje“'],['no. 14','Nr. 14'],[/, 28 May 1922/,', 1922-05-28'],['28 October 1875','1875-10-28'],['21 July 1877','1877-07-21'],['27 April 1887','1887-04-27'],['13 August 1941','1941-08-13'],['Riga and Bugeniai','Ryga ir Bugeniai'],['Radviliškis and Klaipėda','Radviliškis ir Klaipėda']])t=t.split(a).join(b);
 return t.replace(/ and /g,' ir ')};

/* ---------- today: trains from LTG Link. runs: ''=daily, '15'=weekdays, or list of days in the month ---------- */
const wk='2-4,8-10,15-17,22-24,29-31',fs='2,8,9,15,16,22,23,29,30',su='3,10,17,24,31';
const Q=t=>t.trim().split('\n').map(l=>{const[n,r,a,b]=l.trim().split('|');return{n,r,a,b}});
/* o = from Šiauliai: train|runs|departs Šiauliai|arrives;  i = to Šiauliai: train|runs|departs city|arrives Šiauliai */
const D={
dec:{out:Q(`610||05:19|06:27
612||12:45|13:53
614||15:47|16:55`),inn:Q(`611||10:09|11:17
613||14:15|15:22
615|23-30|19:56|21:02`),
 Vilnius:[Q(`16|24,26,28|06:56|09:39
22|23,25,29-31|06:55|09:39
780||08:44|11:25
784|24,27|10:02|12:33
786||10:42|13:12
18||14:26|17:05
788||15:39|18:16
782||17:44|20:36
891||18:41|21:32
24|27|19:54|22:42
20||20:42|23:25
790|23,24,27,31|21:24|23:48`),Q(`15||06:22|09:06
889||07:03|09:45
789||08:10|10:41
781||10:15|12:50
791|23,24,27,31|12:24|14:52
17||13:25|16:09
21|24,28-31|15:12|18:04
787|23,25,27|15:12|18:03
783||17:11|19:44`)],
 Kaunas:[Q(`52||07:53|10:16
54|23,24,26|11:25|13:45
56||14:00|16:35
58|25-27|18:08|20:28`),Q(`42||10:35|13:22
44|23,24,26|15:15|17:36
46||16:54|19:15`)],
 Klaipėda:[Q(`15||09:11|10:58
789||10:46|12:26
781||12:55|14:44
791|23,24,27,31|14:57|16:48
17||16:14|18:03
787|23,25,27|18:08|20:03
783||19:49|21:39
793|23,26|20:16|22:05
19||22:06|23:55`),Q(`16|24,26,28|05:02|06:51
780||06:50|08:39
784|24,27|08:15|09:57
786||08:55|10:37
632|26|09:57|12:20
18||12:32|14:21
788||13:40|15:34
782||15:47|17:39
634||17:03|19:33`)],
 Telšiai:[Q(`15||09:11|09:54
789||10:46|11:26
781||12:55|13:40
791|23,24,27,31|14:57|15:44
17||16:14|16:59
787|23,25,27|18:08|18:51
783||19:49|20:35
793|23,26|20:16|21:06
19||22:06|22:51`),Q(`16|24,26,28|06:07|06:51
780||07:56|08:39
784|24,27|09:14|09:57
632|26|11:22|12:20
18||13:38|14:21
788||14:50|15:34
782||16:56|17:39
634||18:27|19:33`)],
 Riga:[Q(`889||09:46|11:34`),Q(`891||16:55|18:40`)],
 Panevėžys:[Q(`616||11:05|12:32
618||16:00|17:23
622||17:50|19:16`),Q(`617|23,24,26-31|07:00|08:23
619||14:00|15:21
621||17:40|19:01`)]},
jan:{out:Q(`610|2-31|05:30|06:38
612||12:45|13:53
614||15:47|16:55`),inn:Q(`611||10:09|11:17
613||14:15|15:22
615||20:16|21:22`),
 Vilnius:[Q(`16|4,9,11,16,18,23,25,30|06:49|09:29
22|1,5-8,12-15,19-22,26-29|06:48|09:29
780||09:13|11:57
784|3,4,9,16,23,30|09:50|12:25
786||10:59|13:29
18||14:26|17:05
788|${wk}|15:51|18:21
782||17:37|20:25
891||18:41|21:19
24|${su}|19:58|22:40
20||20:27|23:04
790|${su}|21:34|23:55`),Q(`15||06:45|09:25
889||07:12|09:45
789|${wk}|08:10|10:36
781||10:12|12:38
791|${su}|12:27|14:43
17||13:23|16:06
21|4-7,11-14,18-21,25-28|15:19|18:02
787|3,8,10,15,17,22,24,29,31|15:19|18:01
783||17:41|20:05`)],
 Kaunas:[Q(`52||07:35|09:53
54|${fs}|11:25|13:45
56||14:00|16:21
58|1-3,8-10,15-17,22-24,29-31|18:08|20:25`),Q(`42||10:35|13:05
44|${fs}|15:11|17:29
46||16:54|19:15`)],
 Klaipėda:[Q(`15||09:30|11:21
789|${wk}|10:41|12:21
781||12:43|14:33
633|1-3,8-10,15-17,22-24,29-31|13:59|16:21
791|${su}|14:48|16:33
17||16:11|18:01
787|3,8,10,15,17,22,24,29,31|18:06|20:03
783|1-27|20:10|21:57
783|28-31|20:06|21:57
793|1,3,8,15,22,29|20:46|22:25
19||21:53|23:40`),Q(`16|4,9,11,16,18,23,25,30|04:55|06:44
780||07:19|09:08
784|3,4,9,16,23,30|07:55|09:45
786||09:10|10:55
632|${fs}|09:57|12:18
18||12:31|14:21
788|${wk}|14:03|15:46
782||15:41|17:32
634||16:56|19:22`)],
 Telšiai:[Q(`15||09:30|10:12
789|${wk}|10:41|11:21
781||12:43|13:25
633|1-3,8-10,15-17,22-24,29-31|13:59|15:00
791|${su}|14:48|15:33
17||16:11|16:53
787|3,8,10,15,17,22,24,29,31|18:06|18:54
783|1-27|20:10|20:53
783|28-31|20:06|20:53
793|1,3,8,15,22,29|20:46|21:26
19||21:53|22:36`),Q(`16|4,9,11,16,18,23,25,30|06:00|06:44
780||08:25|09:08
784|3,4,9,16,23,30|09:03|09:45
632|${fs}|11:20|12:18
18||13:37|14:21
788|${wk}|15:05|15:46
782||16:49|17:32
634||18:20|19:22`)],
 Riga:[Q(`889||09:46|11:34`),Q(`891||16:55|18:40`)],
 Panevėžys:[Q(`616||11:05|12:32
618||16:00|17:23
622||17:50|19:16`),Q(`617||07:00|08:23
619||14:00|15:21
621||17:40|19:01`)]},
year:{w:1,out:Q(`610||05:56|07:21
612||12:45|13:53
614||15:47|16:55`),inn:Q(`611||10:09|11:17
613||14:15|15:22
615||19:35|20:41`),
 Vilnius:[Q(`780||09:13|11:32
786||10:46|12:56
18||14:13|16:32
782||17:19|19:38
891||18:41|21:01
24|7|19:52|22:31
20||20:17|22:36`),Q(`15||06:45|09:09
889||07:30|09:46
781||10:15|12:30
17||13:25|15:49
21|1234|15:14|17:41
787|57|15:14|17:41
783||17:11|19:24`)],
 Kaunas:[Q(`52||07:43|09:49
54|56|11:25|13:27
56||14:24|16:36
58|567|17:40|19:40`),Q(`42||10:35|13:07
44|56|15:15|17:14
46||17:11|19:11`)],
 Klaipėda:[Q(`15||09:09|10:58
781||12:30|14:19
17||15:49|17:38
787|57|17:41|19:35
783||19:24|21:14
19||21:39|23:28`),Q(`16|16|05:23|07:17
780||07:19|09:13
786||09:00|10:46
632|56|09:57|12:17
18||12:19|14:13
782||15:25|17:19`)],
 Telšiai:[Q(`15||09:09|09:55
781||12:30|13:16
17||15:49|16:35
787|57|17:41|18:26
783||19:24|20:11
19||21:39|22:25`),Q(`16|16|06:28|07:17
780||08:25|09:13
632|56|11:18|12:17
18||13:25|14:13
782||16:31|17:19`)],
 Riga:[Q(`889||09:46|11:34`),Q(`891||16:55|18:41`)],
 Panevėžys:[Q(`616||11:05|12:32
618||16:00|17:23
622||17:50|19:16`),Q(`617||07:00|08:23
619||14:00|15:21
621||17:40|19:01`)]}};
const runs=(p,r,d)=>{if(!r.r)return true;const[y,m,k]=d.split('-').map(Number);if(p.w)return r.r.includes(String(new Date(Date.UTC(y,m-1,k)).getUTCDay()||7));return r.r.split(',').some(z=>{const[a,b]=z.split('-').map(Number);return k>=a&&k<=(b||a)})};
const per=d=>d<'2027-01-01'?D.dec:d<'2027-02-01'?D.jan:D.year;
function plan(city,back,d){const p=per(d),ok=l=>l.filter(r=>runs(p,r,d)),res=[];
 if(city=='Šiauliai')return ok(back?p.inn:p.out).map(r=>({a:r.a,b:r.b,n:[r.n]}));
 if(!back)for(const o of ok(p.out)){const c=ok(p[city][0]).filter(r=>mm(r.a)-mm(o.b)>=5).sort((x,y)=>mm(x.b)-mm(y.b))[0];if(c){const w=res.findIndex(x=>x.b==c.b);if(w>=0)res.splice(w,1);res.push({a:o.a,x:o.b,y:c.a,b:c.b,n:[o.n,c.n]})}}
 else for(const o of ok(p.inn)){const c=ok(p[city][1]).filter(r=>mm(o.a)-mm(r.b)>=5).sort((x,y)=>mm(y.a)-mm(x.a))[0];if(c&&!res.some(x=>x.a==c.a))res.push({a:c.a,x:c.b,y:o.a,b:o.b,n:[c.n,o.n]})}
 return res}
const now=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Vilnius',dateStyle:'short',timeStyle:'short'}).format(new Date()).split(' ');
const clip=d=>d<'2026-12-23'?'2026-12-23':d>'2027-12-11'?'2027-12-11':d;
let city='Vilnius',back=false,day=clip(now[0]);$('day').value=day;
const C=['Vilnius','Kaunas','Klaipėda','Riga','Panevėžys','Telšiai','Šiauliai'];
const nice=d=>new Date(d+'T12:00Z').toLocaleDateString(lang=='lt'?'lt-LT':'en-GB',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'});
function planner(){$('cities').innerHTML=C.map((c,i)=>`<button id="c${i}" data-c="${c}" aria-pressed="${c==city}">${nm(c)}</button>`).join('');
 $('swap').textContent=back?L('Rodyti iš Mažeikių','Show from Mažeikiai'):L('Rodyti į Mažeikius','Show to Mažeikiai');
 const f=back?nm(city):'Mažeikiai',t=back?'Mažeikiai':nm(city),r=plan(city,back,day);$('ptitle').textContent=`${f} – ${t}, ${nice(day)}`;
 $('trips').innerHTML=r.map(j=>{const T=mm(j.b)-mm(j.a),s=j.x?[mm(j.x)-mm(j.a),mm(j.y)-mm(j.x),mm(j.b)-mm(j.y)]:[T];
  return `<div class="trip"><div><div class="ends"><div><b>${j.a}</b><span>${f}</span></div><div><b>${j.b}</b><span>${t}</span></div></div><div class="leg" aria-hidden="true">${s.map((v,i)=>`<i${i==1?' class="g"':''} style="flex:${v}"></i>`).join('')}</div><small>${j.x?L(`Šiauliuose ${j.x}, toliau ${j.y}. Persėdimui ${s[1]>=60?dur(s[1]):s[1]+' min.'}`,`Šiauliai ${j.x}, onward ${j.y}. ${s[1]>=60?dur(s[1]):s[1]+' min'} to change.`)+' ':L('Be persėdimo. ','No change. ')}${L('Traukiniai','Trains')} ${j.n.join(L(' ir ',' and '))}</small></div><div class="d"><b>${dur(T)}</b></div></div>`}).join('')||`<p>${L('Šią dieną tinkamos kelionės nėra.','There is no suitable journey on this day.')}</p>`}
$('cities').addEventListener('click',e=>{const b=e.target.closest('button');if(b){city=b.dataset.c;planner();$(b.id).focus()}});
$('swap').addEventListener('click',()=>{back=!back;planner()});$('day').addEventListener('change',e=>{if(e.target.value){day=clip(e.target.value);e.target.value=day;planner()}});
function next(){let d=clip(now[0]),l=[],k=0;while(l.length<3&&k<4){const p=per(d);for(const r of p.out)if(runs(p,r,d)&&(d>now[0]||r.a>now[1]))l.push([d,r]);const q=new Date(d+'T12:00Z');q.setUTCDate(q.getUTCDate()+1);d=q.toISOString().slice(0,10);k++}
 $('next').innerHTML=l.slice(0,3).map(([q,r])=>`<li><b>${r.a}</b><span>${L(`į Šiaulius, atvyksta ${r.b}`,`to Šiauliai, arrives ${r.b}`)}${q==now[0]?'':`<br>${nice(q)}`}</span></li>`).join('')}

/* ---------- then and now ---------- */
function best(c){let m=1e9,r;for(const j of plan(c,false,'2027-02-02')){const v=mm(j.b)-mm(j.a);if(v<m){m=v;r=j}}return[m,r]}
const past=[['Vilnius',332,'1976'],['Kaunas',363,'1962'],['Klaipėda',159,'1990'],['Riga',161,'1991'],['Liepāja',146,'1959']];
function cmp(){$('cmp').innerHTML=past.map(([c,m,y])=>{const t=c=='Liepāja'?null:best(c),w=v=>`style="width:${v/3.63}%"`;
 return `<div><strong>${nm(c)}</strong><div class="bx"><u ${w(m)}></u><span><b>${dur(m)}</b> ${L('be persėdimo','direct')}, ${y}</span></div>${t?`<div class="bx n"><u ${w(t[0])}></u><span><b>${dur(t[0])}</b> ${L('šiandien','today')}</span></div>`:`<div class="bx z"><u></u><span>${L('šiandien traukiniu nepasiekiama','no train route today')}</span></div>`}</div>`}).join('')}

/* ---------- photos ---------- */
const F=n=>'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(n.replace(/ /g,'_')),PD=X('viešoji nuosavybė','public domain'),B3='CC BY-SA 3.0',U3='https://creativecommons.org/licenses/by-sa/3.0/',C0='CC0';
const G=[['p1901',X('„Bahnhof Morawjewo“. Vikitekoje atvirukas datuojamas 1901 m., bet vokiškas užrašas ir kariai rodo veikiau 1915–1918 m. okupaciją.','“Bahnhof Morawjewo”. Commons dates this card to 1901, but the German caption and the soldiers suggest the occupation of 1915 to 1918.'),'Georg Stilke, '+PD,'Mazeikiai_1901.jpg'],
['p1905',X('Keleiviai perone, apie 1905 m. Kairėje laukia garvežys su sąstatu.','Passengers on the platform, about 1905. A steam train waits on the left.'),PD,'Mazeikiu_GS5.jpg'],
['p1915',X('Vandens bokštas, susprogdintas besitraukiančios rusų kariuomenės, 1915 m.','The water tower blown up by the retreating Russian army, 1915.'),PD,'Murawjewo_1915_gesprengt.jpg'],
['pgerm',X('Stotis su lentele „Murawjewo“, vokiečių okupacijos metai. Dešinėje lentelė apie bilietus kariams.','The station with its “Murawjewo” sign, during the German occupation.'),PD,'Mazeikiu_GS1.jpg'],
['pcard2',X('Vokiškas atvirukas „Murawjewo – Bahnhof“.','German postcard, “Murawjewo – Bahnhof”.'),PD,'Mazeikiu_GS2.jpg'],
['p1919',X('Užsnigta stotis, 1919 m.','The station under snow, 1919.'),PD,'Mazeikiai_1919.jpg'],
['pyard',X('„Mažeikių stoties bendras vaizdas“, tarpukaris.','General view of the station, between the wars.'),PD,'Mazeikiu_GS3.jpg'],
['pinter',X('Peronas tarpukariu. Ant sienos jau užrašas „Mažeikiai“.','The platform between the wars. The wall now reads “Mažeikiai”.'),PD,'Mažeikių_stotis_ML.jpg'],
['psod',X('Vasario 16-osios gatvė ir tautinis sodelis prie stoties, tarpukaris.','Vasario 16-osios Street and the national garden by the station, between the wars.'),PD,'Tautinis_sodelis.jpg'],
['p1896',X('Turgaus vežimai Stoties gatvėje. Vikitekoje nurodyti 1896 m., bet matyti tas pats sodelis kaip tarpukario atviruke, todėl nuotrauka greičiausiai vėlesnė.','Market carts in Station Street. Commons says 1896, but the same garden appears on the interwar card, so the photo is probably later.'),PD,'Stoties_gatve_1896.jpg'],
['ppapile',X('Automotrisė Papilėje, linijoje Šiauliai–Mažeikiai, tarpukaris.','A railcar at Papilė, on the Šiauliai–Mažeikiai line, between the wars.'),PD,'Automotrisė_Papilėje.jpg'],
['pdabik',X('Dabikinės stotis (dabar Akmenė).','Dabikinė station, now Akmenė.'),PD,'Dabikines_GS1.jpg'],
['plaiz',X('Geležinkelininkas ant drezinos Laižuvoje, 1938 m.','A railwayman on a trolley at Laižuva, 1938.'),PD,'Laižuva_1938.jpg'],
['pluse',X('Uždaryta Lūšės stotis linijoje į Liepoją, 2004 m.','The closed Lūšė station, on the line to Liepāja, 2004.'),'Algirdas, '+A(U3,B3),'Lūšė_train_station.jpg'],
['p2005',X('Stoties fasadas iš bėgių pusės, 2005 m.','The track side of the station, 2005.'),'Algirdas, '+A(U3,B3),'Mazeikiai._Gelezinkelio_stotis,_2005-10-28.JPG'],
['p2008',X('Dyzelinis traukinys D1-733 su lentele „Radviliškis“, 2008 m. birželio 14 d.','Diesel train D1-733 with a “Radviliškis” board, 14 June 2008.'),'Al1, '+C0,'Д1-733,_Литва,_Тельшяйский_уезд,_станция_Мажейкяй_(Trainpix_91844).jpg'],
['p2011',X('Išardytas kelias prie Latvijos sienos, 2011 m. rugpjūtis.','The torn-up track at the Latvian border, August 2011.'),'Laima Gūtmane, '+A(U3,B3),'Dear_latvians,_welcome_to_Lithuania_^_,))_-_panoramio.jpg'],
['p2012',X('Stoties keliai, 2012 m. birželis.','The station tracks, June 2012.'),'markoz66, '+A(U3,B3),'Mažeikiai,_Lithuania_-_panoramio_(2).jpg'],
['p2014',X('Automotrisė 620M-010, 2014 m. kovo 4 d.','Railcar 620M-010, 4 March 2014.'),'Al1, '+C0,'620М-010,_Литва,_Тельшяйский_уезд,_станция_Мажейкяй_(Trainpix_93996).jpg'],
['p2021',X('Atstatytas kelias į Reņģę prie Auksūdžio, 2021 m. spalis.','The rebuilt line to Reņģe at Auksūdys, October 2021.'),'Vilensija, '+A(U3,B3),'Atstatytas_geležinkelis_Mažeikiai-Rengė.JPG'],
['p2024',X('Automotrisė 620Mc-020 prie pirmojo perono, 2024 m. kovo 6 d.','Railcar 620Mc-020 at platform 1, 6 March 2024.'),'Phil Richards, '+A('https://creativecommons.org/licenses/by-sa/2.0/','CC BY-SA 2.0'),'06.03.24_Mažeikiai_620Mc-020_(53583632843).jpg']];
const cap=g=>`${g[1]}<small>${g[2]}. ${A(F(g[3]),'Wikimedia Commons')}</small>`,plain=h=>{const d=document.createElement('div');d.innerHTML=h;const q=d.querySelectorAll('x');return q.length?q[lang=='lt'?0:1].textContent:d.textContent};
const SZ={p1901:[1144,709],p1905:[1144,875],p1915:[610,947],pgerm:[800,507],pcard2:[562,358],p1919:[562,353],pyard:[799,498],pinter:[1144,861],psod:[563,344],p1896:[1144,763],ppapile:[1001,610],pdabik:[562,368],plaiz:[562,375],pluse:[518,385],p2005:[1144,855],p2008:[1144,855],p2011:[562,368],p2012:[563,416],p2014:[1102,824],p2021:[563,416],p2024:[1144,758]};
$('gal').innerHTML=G.map((g,i)=>`<figure><button data-i="${i}"><img src="${g[0]}.jpg" width="${SZ[g[0]][0]}" height="${SZ[g[0]][1]}" loading="lazy" alt=""></button><figcaption>${cap(g)}</figcaption></figure>`).join('');
const pf=document.querySelectorAll('.pair figure');[[X('„Муравьево. Вокзалъ“, spalvintas XX a. pradžios atvirukas.','“Muravyovo. Station”, a tinted postcard from the early 20th century.'),PD,'Muravjovo_GS.jpg'],[X('Mažeikių stotis, 2006 m. rugsėjo 14 d.','Mažeikiai station, 14 September 2006.'),'Algirdas, '+A(U3,B3),'Mazeikiu_gelezinkelio_stotis,_2006-09-14.jpg']].forEach((g,i)=>pf[i].insertAdjacentHTML('beforeend',`<figcaption>${cap(['',...g])}</figcaption>`));
$('gal').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const g=G[b.dataset.i];$('dimg').src=g[0]+'.jpg';$('dimg').alt=plain(g[1]);$('dcap').innerHTML=g[1];$('dlg').showModal()});
$('dx').addEventListener('click',()=>$('dlg').close());$('dlg').addEventListener('click',e=>{if(e.target==$('dlg'))$('dlg').close()});

/* ---------- boards ---------- */
const {T,B}=JSON.parse($('data').textContent);let yr='1935',tab='libau-1901';
/* Onward journeys. o = from Mažeikiai, i = to Mažeikiai: city, departure, changes [station, arrives, leaves], arrival, minutes the city's clock is ahead of Mažeikiai */
const J={
1877:{o:[['Berlin','02:16',[['Kaišiadorys','08:52','10:05'],['Virbalis','13:01','14:22']],'06:10',0]],i:[],s:A(P(44467290),'Rigasche Börsen- und Handels-Zeitung, 1877-07-21')},
1901:{o:[['Berlin','19:55',[['Kaišiadorys','02:20','02:59'],['Virbalis','05:12','06:20']],'19:33',-61],['Berlin','03:20',[['Kaišiadorys','11:20','12:17'],['Virbalis','15:30','']],'05:54',-61],['St Petersburg','12:38',[['Riga','17:02','']],'10:35',0]],
 i:[['Berlin','09:18',[['Virbalis','22:17',''],['Kaišiadorys','03:20','03:40']],'14:25',-61],['St Petersburg','19:00',[['Riga','10:25','11:15']],'15:50',0]],s:A(P(72648994),'Libausche Zeitung, 1902-01-12')},
1929:{o:[['Berlin','05:44',[['Šiauliai','09:40','10:55'],['Virbalis','16:40','17:40']],'06:47',0],['Berlin','10:10',[['Klaipėda','15:02','']],'07:49',0],['Königsberg','01:25',[['Virbalis','10:30','13:18']],'17:02',0],['Danzig','01:25',[['Virbalis','10:30','13:18']],'00:58',0]],
 i:[['Berlin','19:50',[['Virbalis','08:15','09:05'],['Šiauliai','14:43','17:40']],'21:28',0],['Königsberg','11:46',[['Virbalis','15:50','17:48']],'03:10',0],['Danzig','03:25',[['Virbalis','15:50','17:48']],'03:10',0]],p:'14, 15'},
1935:{o:[['Berlin','06:00',[['Šiauliai','07:38','14:15']],'07:22',0],['Paris','06:00',[['Šiauliai','07:38','14:15'],['Berlin','07:22','08:15']],'21:28',0],['London','06:00',[['Šiauliai','07:38','14:15'],['Berlin','07:22','08:15']],'07:35',0],['Tallinn','03:00',[['Riga','07:31','08:42']],'18:56',60],['Moscow','03:00',[['Riga','07:31','14:27']],'16:55',120],['Leningrad','03:00',[['Riga','07:31','20:45']],'17:25',120]],
 i:[['Berlin','09:25',[['Kaunas','21:22','21:35']],'04:34',0],['Paris','19:15',[['Berlin','08:55','09:25'],['Kaunas','21:22','21:35']],'04:34',0],['London','14:00',[['Berlin','08:55','09:25'],['Kaunas','21:22','21:35']],'04:34',0],['Tallinn','23:30',[['Riga','12:30','23:10']],'02:16',60],['Moscow','20:05',[['Riga','18:01','23:10']],'02:16',120],['Leningrad','22:40',[['Riga','13:45','23:10']],'02:16',120]],p:'65–68, 77, 78'},
1959:{o:[['Vilnius','04:35',[['Kaunas','11:35','13:15']],'14:52',0],['Moscow','04:35',[['Kaunas','11:35','13:15'],['Vilnius','14:52','17:42']],'14:45',0]],i:[['Vilnius','11:30',[['Kaunas','13:03','17:05']],'23:36',0],['Moscow','14:30',[['Kaunas','09:53','17:05']],'23:36',0]],p:'13, 14, 24'},
1962:{o:[['Vilnius','04:45',[['Kaunas','10:48','16:15']],'18:50',0],['Moscow','04:45',[['Kaunas','10:48','16:15'],['Vilnius','18:50','20:07']],'12:20',0]],i:[['Vilnius','08:30',[['Kaunas','11:00','16:50']],'23:04',0],['Moscow','15:35',[['Vilnius','06:48','08:30'],['Kaunas','11:00','16:50']],'23:04',0]],p:'70–73, 212, 213'}};
/* trains that ran on past the city shown on the board */
const E={1923:{d:[['01:20','','Virbalis','11:50','Nr. 3'],['10:30','','Virbalis','21:55','Nr. 7']],a:[['01:10','','Virbalis','14:00','Nr. 4'],['17:10','','Virbalis','05:50','Nr. 8']]},1929:{d:[['01:25','','Virbalis','10:30','Nr. 24']],a:[['03:10','','Virbalis','17:48','Nr. 23']]}};
const OFF={1935:{'Riga':60,'Liepāja':60},1939:{'Riga':60,'Liepāja':60}};
const TN={1877:['Laikrodžiai miestuose skyrėsi, todėl trukmė apytikslė.','Clocks differed from town to town, so durations are approximate.'],1935:['Latvijoje laikrodis rodė valanda daugiau, Sovietų Sąjungoje dviem. Trukmė perskaičiuota.','Clocks were an hour ahead in Latvia and two in the Soviet Union. Durations allow for this.'],1939:['Latvijoje laikrodis rodė valanda daugiau. Trukmė perskaičiuota.','Clocks were an hour ahead in Latvia. Durations allow for this.'],1901:['Berlyno laikas buvo valanda mažesnis. Trukmė perskaičiuota.','Berlin time was an hour behind. Durations allow for this.'],1962:['Per Kauną į Vilnių ir Maskvą taip buvo galima važiuoti ne šeštadieniais.','The journeys through Kaunas to Vilnius and Moscow did not work on Saturdays.']};
TN[1875]=TN[1887]=TN[1877];
const ORD=['Vilnius','Kaunas','Virbalis','Kaišiadorys','Šiauliai','Radviliškis','Riga','Jelgava','Liepāja','Klaipėda','Kretinga'],rank=c=>{const i=ORD.indexOf(c);return i<0?99:i};
let bto=false;
const wait=m=>m>=60?dur(m):m+' min.';
/* total minutes along a chain of clock times, each later than the one before */
const chain=l=>{let t=mm(l[0]),s=t;for(const x of l.slice(1)){let v=mm(x);v+=1440*Math.ceil((t-v)/1440);t=v}return[t-s,Math.floor(t/1440)]};
const line=(a,b,d,plus,note)=>`<li><b>${a} – ${b}${plus?`<sup>+${plus} ${L('d.',plus>1?'days':'day')}</sup>`:''}</b><strong>${d}</strong>${note?`<small>${note}</small>`:''}</li>`;
const groups=l=>{const g=new Map();l.forEach(([c,h])=>g.set(c,(g.get(c)||'')+h));return[...g].map(([c,h])=>`<div class="grp"><h4>${nm(c)}</h4><ul>${h}</ul></div>`).join('')};
function board(){const b=B[yr],x=J[yr]||{},dir=bto?'a':'d',k=bto?'i':'o';
 $('years').innerHTML=Object.keys(B).map(y=>`<button id="y${y}" data-y="${y}" aria-pressed="${y==yr}">${y}</button>`).join('');
 $('bfrom').setAttribute('aria-pressed',!bto);$('bto').setAttribute('aria-pressed',bto);
 $('bnote').textContent=L(...b.n);
 const rows=b[dir].concat((E[yr]||{})[dir]||[]).sort((p,q)=>rank(p[2])-rank(q[2])||mm(p[0])-mm(q[0]));
 $('direct').innerHTML=groups(rows.map(r=>{const ap=r[3].startsWith('about'),o=r[3].replace('about ',''),l=bto?[o,r[0]]:[r[0],o],[m,p]=chain(l),of=(OFF[yr]||{})[r[2]]||0,t=m+(bto?of:-of),bad=yr=='1934'&&r[2]=='Klaipėda'&&bto;
  return[r[2],line((ap?'~':'')+l[0],l[1],bad?L('trukmė neaiški','duration unclear'):(ap?'~':'')+dur(t),p,lab(r[4]||''))]}));
 let far;if(yr=='2026')far=C.filter(c=>c!='Šiauliai').flatMap(c=>plan(c,bto,'2027-02-02').map(j=>[c,line(j.a,j.b,dur(mm(j.b)-mm(j.a)),0,`Šiauliai ${j.x} – ${j.y}, ${L('laukti','wait')} ${wait(mm(j.y)-mm(j.x))}`)]));
 else far=(x[k]||[]).map(([c,a,v,z,of])=>{const[m,p]=chain([a,...v.flatMap(q=>q[2]?[q[1],q[2]]:[q[1]]),z]),t=m+(bto?of:-of);
  return[c,line(a,z,dur(t),p,v.map(q=>`${nm(q[0])} ${q[1]}${q[2]?` – ${q[2]}, ${L('laukti','wait')} ${wait(chain([q[1],q[2]])[0])}`:''}`).join('<br>'))]});
 $('far').innerHTML=groups(far)||`<p>${L('Šių metų šaltiniuose tolesnių traukinių laikų nerasta.','No onward train times were found in the sources for this year.')}</p>`;
 $('farn').textContent=far.length&&yr!='2026'?L('Tai rasti galimi variantai, nebūtinai visi ir ne visada greičiausi.','These are the connections found, not necessarily all of them or the fastest.'):'';
 $('clock').textContent=TN[yr]?L(...TN[yr]):'';
 const pages=x.p?L(`; persėdimai: p. ${x.p}`,`; onward trains: p. ${x.p}`):x.s?L('; persėdimai: ','; onward trains: ')+x.s:'';
 $('bsrc').innerHTML=L('Šaltinis: ','Source: ')+src(b.s).replace(/\.\s*$/,'')+pages+'.'}
$('bfrom').addEventListener('click',()=>{bto=false;board()});$('bto').addEventListener('click',()=>{bto=true;board()});
$('years').addEventListener('click',e=>{const t=e.target.closest('button');if(t){yr=t.dataset.y;board();$(t.id).focus()}});

/* ---------- train graph and tables ---------- */
function graph(el,st,trains,H){const W=el.clientWidth||340,sm=W<560,l=sm?88:120,r=8,t=26,b=8,max=st[st.length-1][2],X=m=>l+(W-l-r)*m/1440,Y=d=>t+(H-t-b)*d/max;
 let o=`<clipPath id="cp"><rect x="${l}" y="0" width="${W-l-r}" height="${H}"/></clipPath>`;
 for(let h=0;h<=24;h+=sm?6:3)o+=`<line x1="${X(h*60)}" x2="${X(h*60)}" y1="${t}" y2="${H-b}" stroke="currentColor" opacity=".16"/><text x="${X(h*60)}" y="15" font-size="13" text-anchor="${h==24?'end':'middle'}">${h}:00</text>`;
 const big=['Šiauliai','Jelgava','Klaipėda','Kaunas','Kaišiadorys','Radviliškis','Kretinga','Skuodas','Priekule','Reņģe','Auce','Bēne','Kėdainiai','Papilė','Kuršėnai','Lūšė','Vaiņode'],used=[];
 st.forEach(x=>{const y=Y(x[2]);o+=`<line x1="${l}" x2="${W-r}" y1="${y}" y2="${y}" stroke="${x[3]?'var(--yel)':'currentColor'}" stroke-width="${x[3]?6:1}" opacity="${x[3]?1:.16}"/>`});
 st.filter(x=>x[3]).concat([st[0],st[st.length-1]],big.map(n=>st.find(x=>x[0]==n)).filter(Boolean)).forEach(x=>{const y=Y(x[2]);if(used.some(u=>Math.abs(u-y)<17))return;used.push(y);o+=`<text x="${l-8}" y="${y+4.5}" font-size="${sm?13:14.5}" font-weight="${x[3]?800:550}" text-anchor="end">${nm(x[0])}</text>`});
 trains.forEach(k=>{let p=-1,off=0,pts=[];k.t.forEach((c,i)=>c&&c.split('/').forEach(q=>{let v=mm(q)+off;while(v<p-70){v+=1440;off+=1440}p=Math.max(p,v);pts.push([v,k.d[i]])}));
  for(const sh of [0,-1440])if(pts.some(q=>q[0]+sh>=0&&q[0]+sh<=1440))o+=`<polyline clip-path="url(#cp)" points="${pts.map(q=>X(q[0]+sh).toFixed(1)+','+Y(q[1]).toFixed(1)).join(' ')}" fill="none" stroke="${k.up?'currentColor':'var(--red)'}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"><title>${esc(lab(k.n))}</title></polyline>`});
 el.setAttribute('height',H);el.setAttribute('viewBox',`0 0 ${W} ${H}`);el.innerHTML=o}
const cell=v=>v?v.replace('/','<br>'):'';
$('tsel').addEventListener('change',e=>{tab=e.target.value;table()});
function table(){const x=T[tab],n=x.st.length,a=x.st[0][0],z=x.st[n-1][0],km=x.st.map(q=>q[2]);
 $('tsel').innerHTML=Object.entries(T).map(([k,v])=>`<option value="${k}"${k==tab?' selected':''}>${v.y}: ${L(...v.b)}</option>`).join('');
 $('ttitle').textContent=L(...x.t);$('tnote').textContent=L(...x.n);$('tsrc').innerHTML=L('Šaltinis: ','Source: ')+src(x.s);
 $('tgraph').setAttribute('aria-label',L('Traukinių grafikas: ','Train graph: ')+L(...x.t));$('tdet').hidden=!x.i.length;$('tscan').innerHTML=x.i.map(i=>`<img src="${i[0]}" alt="${L('Originalaus tvarkaraščio vaizdas','Scan of the original timetable')}" loading="lazy">`).join('');
 const hd=(m,g,s)=>`<th colspan="${m}" style="text-align:center;border-bottom-width:1px">→ ${nm(g)}${s}</th>`;
 $('ttable').innerHTML=`<table><thead><tr><th rowspan="2">${L('Stotis','Station')}</th><th rowspan="2">${x.u=='versts'?L('varstai','versts'):'km'}</th>${hd(x.dn.length,z,L(', skaityti žemyn',', read down'))}${hd(x.up.length,a,L(', skaityti aukštyn',', read up'))}</tr><tr>${x.dn.concat(x.up).map(k=>`<th>${lab(k[0])}</th>`).join('')}</tr></thead><tbody>${x.st.map((q,i)=>`<tr${q[3]?' class="m"':''}><td>${nm(q[0])}${q[1]?`<small>${q[1]}</small>`:''}</td><td>${q[2]}</td>${x.dn.map(k=>`<td>${cell(k[1][i])}</td>`).join('')}${x.up.map(k=>`<td>${cell(k[1][n-1-i]).split('<br>').reverse().join('<br>')}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
 graph($('tgraph'),x.st,x.dn.map(k=>({n:k[0],t:k[1],d:km})).concat(x.up.map(k=>({n:k[0],t:k[1],d:[...km].reverse(),up:1}))),innerWidth<560?300:380)}

/* ---------- map ---------- */
function map(){const el=$('map'),W=el.clientWidth||340,sm=W<560,H=sm?400:600,lo=[20.75,25.6],la=[57.08,54.5],X=v=>(sm?8:50)+(W-(sm?16:100))*(v-lo[0])/(lo[1]-lo[0]),Y=v=>24+(H-60)*(la[0]-v)/(la[0]-la[1]);
 const N={lib:[21.01,56.51,'Liepāja',0,-1],pre:[21.59,56.44,sm?'':'Priekule',0,-1],mur:[22.33,56.31,'Mažeikiai',0,-1],sku:[21.53,56.27,sm?'':'Skuodas',-1,0],kre:[21.25,55.89,sm?'':'Kretinga',1,.9],mem:[21.13,55.71,'Klaipėda',0,1],ren:[22.61,56.41,sm?'':'Reņģe',1,.7],mit:[23.71,56.65,'Jelgava',-1,-.7],rig:[24.11,56.95,'Riga',0,-1],jon:[23.61,56.24,sm?'':'Joniškis',1,0],sch:[23.32,55.93,'Šiauliai',sm?-1:-1,sm?1:1],tel:[22.25,55.98,'Telšiai',0,1],rad:[23.54,55.81,sm?'':'Radviliškis',-1,1],pan:[24.36,55.74,'Panevėžys',0,-1],kos:[24.45,54.86,'',0,1],kow:[23.93,54.89,'Kaunas',0,1],vil:[25.28,54.67,'Vilnius',0,1],jov:[24.28,55.07,'',0,0]};
 const E=[[['lib','pre','mur'],2],[['pre','sku','kre'],2],[['mur','ren','mit'],1],[['mit','rig'],0],[['mit','jon','sch'],0],[['mur','sch','rad','jov','kos','vil'],0],[['jov','kow','kos'],0],[['rad','pan'],0],[['sch','tel','kre','mem'],0]],p=k=>X(N[k][0]).toFixed(1)+','+Y(N[k][1]).toFixed(1);
 let o=E.map(([e,k])=>`<polyline points="${e.map(p).join(' ')}" fill="none" stroke="${k?'currentColor':'var(--red)'}" stroke-width="${k==2?4:6}" ${k==2?'stroke-dasharray="1 10" ':''}stroke-linejoin="round" stroke-linecap="round"/>`).join('');
 for(const k in N){const[a,b,n,h,v]=N[k],x=X(a),y=Y(b),m=k=='mur';if(!n)continue;const c=['lib','mem','rig','sch','kow','vil','pan','tel','mit'].includes(k),an=h>0?'start':h<0?'end':x<40?'start':x>W-40?'end':'middle',tx=h>0?x+13:h<0?x-13:x<40?Math.max(0,x-8):x>W-40?W:x,ty=y+(v<0?(v==-1?-16:-6):v>0?(v==1?26:16):5);
 o+=`<circle cx="${x}" cy="${y}" r="${m?12:c?7:5}" fill="${m?'var(--yel)':'var(--bg)'}" stroke="currentColor" stroke-width="${m?4:3}"/><text x="${m?x+(sm?16:20):tx}" y="${m?y-22:ty}" text-anchor="${m?'end':an}" font-size="${m?(sm?19:25):c?(sm?14:17):14}" font-weight="${m?850:c?700:500}">${nm(n)}</text>`}
 el.setAttribute('height',H);el.setAttribute('viewBox',`0 0 ${W} ${H}`);el.innerHTML=o}
/*HIST*/
function setLang(l){lang=l;document.documentElement.lang=l;$('lt').setAttribute('aria-pressed',l=='lt');$('en').setAttribute('aria-pressed',l=='en');try{localStorage.setItem('mz-lang',l)}catch(e){}
 next();planner();cmp();board();table();map();document.querySelectorAll('#gal img').forEach((m,i)=>m.alt=plain(G[i][1]))}
$('lt').addEventListener('click',()=>setLang('lt'));$('en').addEventListener('click',()=>setLang('en'));setLang(lang);
let w=innerWidth;new ResizeObserver(()=>{if(innerWidth!=w){w=innerWidth;table();map()}}).observe(document.body);
}
