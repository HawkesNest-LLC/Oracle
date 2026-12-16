function run(){
let s=20261215;const rng=()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return s/4294967296};
const a=d=>.2*Number(d===3)+.8*.125**d*.875**(3-d);
const p=Array.from({length:4},(_,k)=>a(3-k)/(a(k)+a(3-k)));
const b=Array.from({length:4},(_,k)=>.7**k*.3**(3-k)/(.7**k*.3**(3-k)+.3**k*.7**(3-k)));
const counts=Array.from({length:4},()=>[1,1]);function sample(){let y=Number(rng()<.5),shock=rng()<.2,k=0;for(let j=0;j<3;j++)k+=y^Number(shock||rng()<.125);return [k,y]}
for(let i=0;i<50000;i++){let [k,y]=sample();counts[k][y]++}
const empirical=counts.map(c=>c[1]/(c[0]+c[1]));
const models={joint:p,independence:b,empirical};const results={};for(const name in models)results[name]={brier:0,cost:0,accepted:0,errors:0};
for(let i=0;i<50000;i++){let [k,y]=sample();for(const name in models){let v=models[name][k],r=results[name],wrong=Number(Number(v>=.5)!==y),accept=Math.max(v,1-v)>=.75;r.brier+=(v-y)**2;r.cost+=accept?wrong:.25;r.accepted+=Number(accept);r.errors+=wrong}}
for(const r of Object.values(results)){r.brier/=50000;r.cost/=50000;r.coverage=r.accepted/50000;r.accuracy=1-r.errors/50000}
if(!(results.joint.brier<results.independence.brier&&results.joint.cost<results.independence.cost))throw Error("failed");
return {seed:20261215,n:50000,p,b,empirical,results}}
console.log(JSON.stringify(run(),null,2));
