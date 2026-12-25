// Iš anksto suskaičiuoja, kas naršyklėje užtruktų: žemėlapio atkarpų kelius ir kurias stotis galima pasiekti iš kiekvienos stoties
// (bent vienais metais, iki 2 persėdimų, laukimas iki 3 val.). Rezultatas: pre.json, metų dalys kaupiamos .pre/
const fs=require('fs'),path=require('path'),cr=require('crypto'),{chromium}=require('playwright');
const H=path.join(__dirname,'../index.html'),CD=path.join(__dirname,'.pre');fs.mkdirSync(CD,{recursive:true});
(async()=>{let h=fs.readFileSync(H,'utf8');
 h=h.replace('const rng=c=>',()=>'window.Q={Y,YRS,TR,TC,six,mul,fst,dup,shd,dyo,MX:2,HIDE,find,cache,RCH};const rng=c=>').replace('/* last stations beyond',()=>'window.Q.AT=AT0;/* last stations beyond');
 const src=fs.readFileSync(path.join(__dirname,'app.js'),'utf8'),core=src.slice(src.indexOf('/* trains with absolute'),src.indexOf('const rng=c=>'))+ (src.match(/^const HIDE=.*$/m)||[''])[0]+reach;
 const T=path.join(CD,'t.html');fs.writeFileSync(T,h);
 const br=await chromium.launch(),mk=async()=>{const p=await br.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+T);await p.waitForFunction(()=>window.Q&&Q.AT);await p.evaluate(`window.reach=${reach}`);return p};
 const ps=await Promise.all(Array.from({length:Math.min(4,require('os').cpus().length)},mk));
 const key=await ps[0].evaluate(()=>Q.YRS.map(y=>[y,JSON.stringify(Q.TR[y].map(t=>[t.no,t.sp,t.d,t.dp,t.st]))])),out={},todo=[];
 for(const[y,s]of key){const f=path.join(CD,y+'-'+cr.createHash('md5').update(core+s).digest('hex').slice(0,10)+'.json');if(fs.existsSync(f))out[y]=JSON.parse(fs.readFileSync(f));else todo.push([y,f])}
 const t0=Date.now(),lim=+process.env.LIM||1e9;
 await Promise.all(ps.map(async p=>{while(todo.length&&Date.now()-t0<lim){const[y,f]=todo.pop();out[y]=await p.evaluate(y=>reach(y),y);for(const g of fs.readdirSync(CD))if(g.startsWith(y+'-'))fs.unlinkSync(path.join(CD,g));fs.writeFileSync(f,JSON.stringify(out[y]))}}));
 if(todo.length){console.log('LEFT',todo.length,Date.now()-t0);await br.close();process.exit(3)}
 /* tikra puslapio paieška patvirtina kiekvieną porą: lieka tik tos, kurioms ji bent vienais metais randa kelionę */
 const hd=new Set(await ps[0].evaluate(()=>[...Q.HIDE])),W={};for(const y in out)for(const a in out[y])if(!hd.has(a))for(const b of out[y][a])if(!hd.has(b)&&b!=a)((W[b]=W[b]||{})[a]=W[b][a]||[]).push(y);
 const vf=path.join(CD,'v-'+cr.createHash('md5').update(core+JSON.stringify(W)).digest('hex').slice(0,10)+'.json'),V=fs.existsSync(vf)?JSON.parse(fs.readFileSync(vf)):{},vt=Object.keys(W).filter(b=>!V[b]);
 await Promise.all(ps.map(async p=>{while(vt.length&&Date.now()-t0<lim){const b=vt.pop();V[b]=await p.evaluate(([b,w])=>{const no=[];for(const a in w){let ok=0;for(const y of w[a].reverse()){const r=Q.find(a,b,y);if(r.D.length||r.C.length){ok=1;break}}if(!ok)no.push(a)}for(const o of[Q.cache,Q.RCH])for(const k in o)delete o[k];return no},[b,W[b]])}}));
 for(const g of fs.readdirSync(CD))if(g.startsWith('v-'))fs.unlinkSync(path.join(CD,g));fs.writeFileSync(vf,JSON.stringify(V));
 console.log('CHECK',Object.keys(V).length,'/',Object.keys(W).length,Object.values(V).flat().length,Date.now()-t0);if(vt.length){await br.close();process.exit(3)}
 const AT=await ps[0].evaluate(()=>Q.AT()),R={},hid=new Set(await ps[0].evaluate(()=>[...Q.HIDE]));await br.close();fs.unlinkSync(T);
 for(const y in out)for(const a in out[y]){if(hid.has(a))continue;const s=R[a]=R[a]||new Set();out[y][a].forEach(b=>hid.has(b)||s.add(b))}
 for(const b in V)for(const a of V[b])R[a]&&R[a].delete(b);
 const S=[...new Set(Object.entries(R).flatMap(([a,s])=>[a,...s]))].sort(),ix=new Map(S.map((s,i)=>[s,i]));
 const bits=S.map(a=>{const b=Buffer.alloc(Math.ceil(S.length/8));for(const s of R[a]||[])b[ix.get(s)>>3]|=1<<(ix.get(s)&7);return b.toString('base64').replace(/=+$/,'')});
 const at={};for(const e in AT)if(!(AT[e].length==1&&AT[e][0]==e))at[e]=AT[e];
 const E=[...new Set(Object.entries(at).flatMap(([e,v])=>[...v]))],ei=new Map(E.map((e,i)=>[e,i]));
 fs.writeFileSync(path.join(__dirname,'pre.json'),JSON.stringify({S,R:bits,E,A:Object.fromEntries(Object.entries(at).map(([e,v])=>[e,v.map(q=>ei.get(q))]))}));
 console.log('PRE',S.length,Date.now()-t0)})();
function reach(y){const{TR,TC,six,mul,fst,dup,shd,dyo}=Q,all=TR[y],ix=six(y),MU=mul(y),R={},reg=all.filter(t=>!t.sp),days=reg.every(t=>t.d.length==7)?[1]:[1,2,3,4,5,6,7],DE=new Set(['Berlynas','Karaliaučius','Černiachovskas','Eitkūnai','Tilžė','Sovietskas']);
 const deps=new Map();for(const[s,v]of ix)deps.set(s,v);
 for(const[a,PA]of fst(y)){const got=new Set();for(const[t,i]of PA)for(let j=i+1;j<t.st.length;j++)if(!dup(t,i,j))got.add(t.st[j][0]);
  for(const w of days)for(const[t,i]of PA){if(t.sp||i==t.st.length-1)continue;const D0=t.st[i][2],k0=dyo(t.st[i][5],D0);if(!shd(t.d,k0).includes(w))continue;const base=(w-k0)*1440;
   let fr=[];const best=new Map([[a,[{T:-1,W:0,n:0}]]]);
   const add=(s,e,to)=>{if(e.T-D0>=2880)return;const v=best.get(s);if(v){for(const o of v)if(o.T<=e.T&&o.W<=e.W&&o.n<=e.n)return;v.push(e)}else best.set(s,[e]);got.add(s);to.push([s,e])};
   for(let j=i+1;j<t.st.length;j++)dup(t,i,j)||add(t.st[j][0],{T:t.st[j][1],W:0,n:0,u:t,p:null,i,j},fr);
   for(let r=0;r<3&&fr.length;r++){const nf=[];for(const[s,h]of fr){for(const[u,i2]of ix.get(s)||[]){const mu=MU.has(u);if(h.n>=2&&!mu||u==h.u)continue;const us=u.st[i2];let wait=(us[2]%1440-h.T%1440)%1440;if(wait<0)wait+=1440;if(wait>360||wait>180&&!mu)continue;
     const g=h.u,same=mu&&(g.no!='–'&&g.n0==u.n0&&s==g.st[g.st.length-1][0]||!!TC[y]&&TC[y].has(g.no+'|'+u.no));if(h.n>=2&&!same)continue;if(wait>(same?360:180)||(!same&&wait<5&&!(wait==0&&(g.no=='–')!=(u.no=='–'))))continue;
     const W=h.W+(same?0:wait),n=h.n+(same?0:1);if(W>180)continue;const dep=h.T+wait,wd=((dyo(us[5],base+dep)-dyo(us[5],us[2])-1)%7+7)%7+1;if(!u.d.includes(wd))continue;
     const sh=dep-us[2],bk=[];for(let q=h;q;q=q.p)bk.push(q.u.st[q.i][0]);
     for(let j=i2+1;j<u.st.length&&!bk.includes(u.st[j][0]);j++)dup(u,i2,j)||add(u.st[j][0],{T:u.st[j][1]+sh,W,n,u,p:h,i:i2,j},nf)}}
    fr=nf}}
  got.delete(a);R[a]=[...got]}
 return R}
