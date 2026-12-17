// Does OF-EXP-002 distinguish its methods? Tests run on the archived source text, unmodified except for the stated substitution.
const fs=require('fs');const src=fs.readFileSync(process.argv[2],'utf8').replace(/console\.log[^\n]*\n?$/,'');
const run=s=>new Function(s+';return run()')();
const base=run(src),J=JSON.stringify;
console.log('1. literals compared against m in source:',[...new Set([...src.matchAll(/m\s*(?:!==|===)\s*"(\w+)"/g)].map(x=>x[1]))]);
console.log('2. temporal==governed==replay:',J(base.totals.temporal)===J(base.totals.governed)&&J(base.totals.governed)===J(base.totals.equivalent_event_replay));
const s2=src.replace('"governed"','"nonsense_placeholder"');const r2=run(s2);
console.log('3. rename "governed" to a meaningless label -> scores unchanged:',J(r2.totals.nonsense_placeholder)===J(base.totals.governed));
console.log('4. delete the correction flag -> all scores unchanged:',J(run(src.replace(',correction:true','')).totals)===J(base.totals));
console.log('5. remove all 8 branch distractors -> all scores unchanged:',J(run(src.replace('j<8','j<0')).totals)===J(base.totals));
const ns=[1,10,2000].map(n=>J(run(src.replace('n=2000','n='+n)).totals));console.log('6. n=1, n=10, n=2000 identical scores:',ns[0]===ns[1]&&ns[1]===ns[2]);
const seeds=[1,2,3,99].map(s=>J(run(src.replace('seed=20261215;function','seed='+s+';function')).totals));console.log('7. four other seeds identical:',seeds.every(x=>x===ns[2]));
