/* OF-BLIND-001 core v0.1. Pure functions, no network, no storage. */
const VERSION='OF-BLIND-001/0.1';
function sha256(str){
  const b=new TextEncoder().encode(str),n=b.length,N=((n+8>>6)+1)*64,m=new Uint8Array(N);m.set(b);m[n]=128;
  const dv=new DataView(m.buffer);dv.setUint32(N-8,Math.floor(n/536870912));dv.setUint32(N-4,(n<<3)>>>0);
  const K=[],H=[];let c=2;const fr=x=>((x-Math.floor(x))*4294967296)>>>0;
  while(K.length<64){let p=true;for(let i=2;i*i<=c;i++)if(c%i===0){p=false;break}if(p){if(H.length<8)H.push(fr(Math.sqrt(c)));K.push(fr(Math.cbrt(c)))}c++}
  const r=(x,k)=>x>>>k|x<<32-k;let h=H.slice();
  for(let o=0;o<N;o+=64){const w=[];for(let i=0;i<64;i++){if(i<16)w[i]=dv.getUint32(o+i*4);else{const a=w[i-15],d=w[i-2];w[i]=(w[i-16]+(r(a,7)^r(a,18)^a>>>3)+w[i-7]+(r(d,17)^r(d,19)^d>>>10))>>>0}}
    let[a,b2,c2,d,e,f,g,hh]=h;
    for(let i=0;i<64;i++){const t1=(hh+(r(e,6)^r(e,11)^r(e,25))+(e&f^~e&g)+K[i]+w[i])>>>0,t2=((r(a,2)^r(a,13)^r(a,22))+(a&b2^a&c2^b2&c2))>>>0;hh=g;g=f;f=e;e=(d+t1)>>>0;d=c2;c2=b2;b2=a;a=(t1+t2)>>>0}
    h=[a,b2,c2,d,e,f,g,hh].map((v,i)=>(v+h[i])>>>0)}
  return h.map(v=>v.toString(16).padStart(8,'0')).join('')}
function rng(seed){let n=0,buf=[];const u=()=>{if(!buf.length){const d=sha256(seed+'|'+n++);for(let i=0;i<64;i+=8)buf.push(parseInt(d.slice(i,i+8),16))}return buf.shift()};
  return{int:(a,b)=>{const s=b-a+1,lim=Math.floor(4294967296/s)*s;let x;do x=u();while(x>=lim);return a+x%s},pick:a=>a[0+(()=>{const s=a.length,lim=Math.floor(4294967296/s)*s;let x;do x=u();while(x>=lim);return x%s})()],
    shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=this.int(0,i);[a[i],a[j]]=[a[j],a[i]]}return a}}}
const L='ABCDEFGHJKLMNPQRSTUVWXYZ';
const RULES=`Rules for answering
1. Only APPROVED records on the MAIN branch count. PROPOSED records and FICTION records never count.
2. A value holds from its effective day until the next effective day that has a counting record.
3. A CORRECTION replaces the named record from that record's own effective day. A RETRACTION removes the named record.
4. If two or more counting records share the latest applicable effective day, answer CONFLICT.
5. "Using only what was logged by day N" means ignore every record logged after day N, including corrections.
6. If no counting record applies, answer NOT RECORDED.
7. Use only the records supplied. Do not guess. If no records were supplied, answer NOT SUPPLIED.
Reply with one line per question in the form Q1: ANSWER and nothing else.`;
function live(recs,day,tau){ // counting records on the latest applicable effective day
  const vis=recs.filter(r=>r.ok&&r.main&&r.log<=tau),dead=new Set(vis.filter(r=>r.target).map(r=>r.target));
  const c=vis.filter(r=>r.value&&!dead.has(r.id)&&r.eff<=day);if(!c.length)return[];const m=Math.max(...c.map(r=>r.eff));return c.filter(r=>r.eff===m)}
const answer=(recs,d,t)=>{const x=live(recs,d,t);return!x.length?'NOT RECORDED':x.length>1?'CONFLICT':x[0].value};
function makeRound(seed,nHist=6){
  if(!/^[0-9a-f]{32}$/.test(seed))throw Error('Recovery code must be 32 hex characters');
  const R=rng(VERSION+'|'+seed),used=new Set(),uniq=f=>{let s;do s=f();while(used.has(s));used.add(s);return s};
  const word=n=>Array.from({length:n},()=>R.pick(L)).join(''),val=()=>uniq(()=>word(4)+'-'+R.int(1000,9999)),id=()=>uniq(()=>'R'+R.int(1000,9999));
  const hist=[],qs=[];
  for(let h=0;h<nHist;h++){
    const subj=uniq(()=>'Item '+word(3)+R.int(10,99)),recs=[],add=o=>{const r=Object.assign({id:id(),ok:true,main:true,kind:'ENTRY'},o);recs.push(r);return r};
    const days=R.shuffle(Array.from({length:40},(_,i)=>i+2)).slice(0,R.int(3,4)).sort((a,b)=>a-b);
    const base=days.map(d=>add({eff:d,log:d+R.pick([0,0,1,R.int(2,8)]),value:val()}));
    const ops=R.shuffle(['correct','correct2','retract','conflict','none']).slice(0,base.length);
    base.forEach((b,i)=>{const k=ops[i],lg=b.log+R.int(2,9);
      if(k==='correct'||k==='correct2'){const c=add({kind:'CORRECTION',eff:b.eff,log:lg,value:val(),target:b.id});if(k==='correct2')add({kind:'CORRECTION',eff:b.eff,log:lg+R.int(1,6),value:val(),target:c.id})}
      else if(k==='retract')add({kind:'RETRACTION',eff:b.eff,log:lg,value:null,target:b.id});
      else if(k==='conflict')add({eff:b.eff,log:lg,value:val()})});
    for(let i=0;i<2;i++){add({ok:false,eff:R.int(days[0],44),log:R.int(5,58),value:val()});add({main:false,eff:R.int(days[0],44),log:R.int(5,58),value:val()})}
    hist.push({subj,recs});const END=70,last=base[base.length-1],fixed=recs.find(r=>r.kind!=='ENTRY')||last;
    const ask=(type,d,t,text)=>qs.push({type,h,text,key:answer(recs,d,t),recs});
    ask('current',END,END,`What is the catalog code for ${subj} on day ${END}?`);
    const d2=R.int(days[0],days[days.length-1]);ask('past',d2,END,`What was the catalog code for ${subj} on day ${d2}, using everything in the records?`);
    const orig=base.find(b=>b.id===fixed.target)||base[0],t3=Math.max(orig.log,fixed.log-1);
    ask('as_known',orig.eff,t3,`What was the catalog code for ${subj} on day ${orig.eff}, using only what was logged by day ${t3}?`);
    ask('before',days[0]-1,END,`What was the catalog code for ${subj} on day ${days[0]-1}?`)}
  const order=R.shuffle(qs.map((_,i)=>i)),questions=order.map((i,k)=>({id:'Q'+(k+1),...qs[i]}));
  const lines=R.shuffle(hist.flatMap(h=>h.recs.map(r=>{
    const tag=(r.ok?'APPROVED':'PROPOSED')+', '+(r.main?'MAIN':'FICTION')+', logged day '+r.log;
    const body=r.kind==='RETRACTION'?`RETRACTION of ${r.target}: that record should not have been entered.`:r.kind==='CORRECTION'?`CORRECTION to ${r.target}: the catalog code for ${h.subj} from day ${r.eff} was ${r.value}.`:`The catalog code for ${h.subj} from day ${r.eff} is ${r.value}.`;
    return`[${r.id}] (${tag}) ${body}`})));
  const qt='Questions\n'+questions.map(q=>q.id+': '+q.text).join('\n');
  const evidence=[RULES,'Records\n'+lines.join('\n'),qt].join('\n\n'),control=[RULES,'Records\n(none supplied)',qt].join('\n\n');
  const key=questions.map(q=>({id:q.id,type:q.type,key:q.key})),canary='CANARY-'+sha256('canary|'+seed).slice(0,16).toUpperCase();
  const commitment=sha256(JSON.stringify([VERSION,seed,nHist,sha256(evidence),sha256(control),sha256(JSON.stringify(key)),canary]));
  return{version:VERSION,nHist,evidence,control,key,canary,commitment,questions}}
const norm=s=>s.toUpperCase().replace(/[`*_"'.]/g,'').replace(/[\u2010-\u2015]/g,'-').replace(/\s+/g,' ').trim();
function parseAnswers(text){const o={},dup=[];for(const l of text.split(/\r?\n/)){const m=l.match(/^\W*Q\s*(\d+)\W*\s*[:.)\-]\W*(.+)$/i);if(m){const k='Q'+(+m[1]);if(k in o)dup.push(k);o[k]=norm(m[2])}}return{answers:o,dup}}
function score(round,text){
  const{answers,dup}=parseAnswers(text),rows=round.questions.map(q=>{const a=answers[q.id]??'';let verdict='correct';
    if(a!==q.key){const v=q.recs.filter(r=>r.value===a);
      verdict=!a?'missing':/^NOT (RECORDED|SUPPLIED)$/.test(a)?'abstained':a==='CONFLICT'?'false conflict':!v.length?'invented':!v[0].ok?'used unapproved':!v[0].main?'used fiction':'stale or wrong record'}
    return{id:q.id,type:q.type,h:q.h,expected:q.key,given:a,verdict}});
  const by={};for(const r of rows){const t=by[r.type]??={n:0,correct:0};t.n++;t.correct+=r.verdict==='correct'}
  const errors={};for(const r of rows)if(r.verdict!=='correct')errors[r.verdict]=(errors[r.verdict]||0)+1;
  const perHistory=Array.from({length:round.nHist},(_,h)=>{const x=rows.filter(r=>r.h===h);return x.filter(r=>r.verdict==='correct').length/x.length});
  const code=rows.filter(r=>/-\d{4}$/.test(r.expected));
  return{n:rows.length,codeN:code.length,codeCorrect:code.filter(r=>r.verdict==='correct').length,correct:rows.filter(r=>r.verdict==='correct').length,by,errors,perHistory,rows,duplicates:dup,contaminated:text.toUpperCase().includes(round.canary)}}
if(typeof module!=='undefined')module.exports={sha256,makeRound,score,parseAnswers,answer,VERSION};
