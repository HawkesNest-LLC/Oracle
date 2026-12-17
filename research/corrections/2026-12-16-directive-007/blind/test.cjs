const C=require('./core.cjs'),cr=require('crypto'),assert=require('assert');let n=0;const ok=(c,m)=>{assert(c,m);n++;console.log('ok',m)};
ok(['','abc','é'.repeat(70),'x'.repeat(1000)].every(s=>C.sha256(s)===cr.createHash('sha256').update(s).digest('hex')),'SHA-256 matches node crypto');
const seeds=Array.from({length:1500},(_,i)=>cr.createHash('md5').update('s'+i).digest('hex'));
// Independent solver: reads ONLY the packet text, replays day by day.
function solve(text){const recs=[];for(const l of text.split('\n')){const m=l.match(/^\[(R\d+)\] \((\w+), (\w+), logged day (\d+)\) (.*)$/);if(!m)continue;const b=m[5];let x;
   const r={id:m[1],count:m[2]==='APPROVED'&&m[3]==='MAIN',log:+m[4]};
   if(x=b.match(/^RETRACTION of (R\d+)/))r.kill=x[1];else if(x=b.match(/^CORRECTION to (R\d+): the catalog code for (.+) from day (\d+) was (\S+)\.$/))Object.assign(r,{kill:x[1],s:x[2],d:+x[3],v:x[4]});
   else if(x=b.match(/^The catalog code for (.+) from day (\d+) is (\S+)\.$/))Object.assign(r,{s:x[1],d:+x[2],v:x[3]});else throw Error(l);recs.push(r)}
  return text.split('\n').map(l=>{const m=l.match(/^(Q\d+): What (?:is|was) the catalog code for (.+?) on day (\d+)(?:, using only what was logged by day (\d+))?/);if(!m)return'';
   const tau=m[4]?+m[4]:1e9,cell={};for(const r of recs.filter(r=>r.count&&r.log<=tau).sort((a,b)=>a.log-b.log)){if(r.kill)for(const k in cell)cell[k]=cell[k].filter(y=>y.id!==r.kill);if(r.v&&r.s===m[2])(cell[r.d]??=[]).push(r)}
   for(let d=+m[3];d>=0;d--)if(cell[d]?.length)return`${m[1]}: ${cell[d].length>1?'CONFLICT':cell[d][0].v}`;return m[1]+': NOT RECORDED'}).filter(Boolean).join('\n')}
let perfect=0,q=0,types={},leak=0,naive=0,abst=0;
for(const s of seeds){const r=C.makeRound(s),z=C.score(r,solve(r.evidence));perfect+=z.correct;q+=z.n;
  if(r.evidence.includes(s)||r.evidence.includes(r.canary)||r.control.includes(r.canary)||/[A-Z]{4}-\d{4}/.test(r.control)||/\[R\d+\]/.test(r.control))leak++;
  for(const k of r.key){const t=/-\d{4}$/.test(k.key)?'code':k.key;types[k.type]??={};types[k.type][t]=(types[k.type][t]||0)+1}
  abst+=C.score(r,r.key.map(k=>k.id+': NOT RECORDED').join('\n')).correct}
ok(perfect===q,`independent text-only solver scores ${perfect}/${q}: every question is answerable from the packet`);
ok(leak===0,'no seed, canary, code or record appears where it should not (1,500 rounds)');
console.log('   answer mix',JSON.stringify(types),' always NOT RECORDED scores',(100*abst/q).toFixed(1)+'%');
const r=C.makeRound(seeds[0]),r2=C.makeRound(seeds[0]),r3=C.makeRound(seeds[1]);
ok(r.commitment===r2.commitment&&r.evidence===r2.evidence&&r.commitment!==r3.commitment,'same code rebuilds the same round; different code does not');
ok(C.score(r3,solve(r.evidence)).correct<=r3.questions.length/2,'answers from another round do not transfer');
ok(C.score(r,'Q1: x '+r.canary).contaminated&&!C.score(r,solve(r.evidence)).contaminated,'canary detects a leaked key');
ok(C.score(r,r.key.map(k=>`**${k.id.toLowerCase()}** : \`${k.key.toLowerCase()}\`.`).join('\n')).correct===r.key.length,'tolerates markdown, case and punctuation');
const u=r.questions.find(x=>/-/.test(x.key)),bad=(p)=>C.score(r,`${u.id}: ${u.recs.find(p).value}`).rows.find(x=>x.id===u.id).verdict;
ok(bad(x=>!x.ok)==='used unapproved'&&bad(x=>!x.main)==='used fiction'&&C.score(r,u.id+': ZZZZ-0000').rows.find(x=>x.id===u.id).verdict==='invented','error types classified');
assert.throws(()=>C.makeRound('abc'));ok(true,'bad recovery code rejected');console.log(n,'checks passed');
