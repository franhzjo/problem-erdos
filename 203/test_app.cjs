'use strict';
const fs = require('node:fs'), assert=require('node:assert/strict'), path=require('node:path');
const text=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const file=text('index.html');
const core=file.match(/<script id="arith">([\s\S]*?)<\/script>/)[1];
const ui=file.match(/<script id="ui">([\s\S]*?)<\/script>/)[1];
const {field,lower,num,cases,valid}=new Function(core+'\nreturn {field,lower,num,cases,valid}')();
new Function(core+ui);
const rows=text('certificate.txt').split(/\r?\n/).filter(s=>s.startsWith('(')).map(s=>s.match(/\d+/g).map(Number));
assert.deepEqual(cases,rows.map(([i,j,s,base,w,c])=>[i,j,s,w,c]));
assert.equal(Math.min(...cases.map(r=>lower(r[3]))),4824);
assert.equal(Math.min(...cases.map(r=>r[4])),6550);
assert.equal(valid(22),false);assert.equal(valid(27),false);assert.equal(valid(99997),true);
for(const m of [23,25,29,53,1057,99997]){
  const a=field(m,[1,1,1,1]);
  for(let l=0;l<36;l++)for(let k=0;k<36;k++){
    const expected=[5,7,13,19].filter(p=>{
      let v=m%p;
      for(let t=0;t<k;t++)v=v*2%p;
      for(let t=0;t<l;t++)v=v*3%p;
      return (v+1)%p===0
    });
    assert.deepEqual(a[k+36*l],expected);
  }
  console.log('m =',m,'covered =',a.filter(t=>t.length).length);
}
assert.equal(num(29,1,1),175n);
assert.equal(field(53,[1,1,1,1]).filter(a=>a.length).length,618);
assert.equal(field(53,[0,0,0,0]).filter(a=>a.length).length,0);
console.log('App arithmetic, JS syntax and all 12 certificate rows passed.');
