// Run with node test_app.cjs. No third-party dependencies or network access.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const file=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
const arith=file.match(/<script id="arith">([\s\S]*?)<\/script>/)[1];
const ui=file.match(/<script id="interfaz">([\s\S]*?)<\/script>/)[1];
new Function(ui); // Parse the entire UI, without pretending to run a browser.
const {resolver,mahler,generar,records,certificado,raiz} =
  new Function(arith+'\nreturn {resolver,mahler,generar,records,certificado,raiz}')();
const c = n=>n*n*n;
const known=Array(10001).fill(0);
// Independent brute force on ordered triples, including duplicates.
for(let a=1;c(a)<=10000;a++)for(let b=1;c(b)<=10000;b++)for(let z=1;c(z)<=10000;z++){
  const n=c(a)+c(b)+c(z);
  if(n<=10000)known[n]++;
}
const rec=records(2000000);
for(let n=1;n<=10000;n++) {
  const q=resolver(n);
  assert.equal(q.total,known[n],'level '+n);
  assert.equal(q.total,rec.r[n]);
  const seen=new Set();
  for(const g of q.grupos)for(const t of g.perm){
    assert.equal(t.reduce((r,x)=>r+c(x),0),n);
    assert(!seen.has(t.join()));
    seen.add(t.join());
  }
  assert.equal(seen.size,q.total);
}
console.log('PASS  ordered brute force, permutation uniqueness and records through 10000');
assert.equal(rec.max,36);
assert.equal(rec.primero,1296378);
assert.equal(resolver(rec.primero).total,36);
for(let i=1;i<=10000;i++){
  assert.equal(raiz(c(i)),i);
  assert.equal(raiz(c(i)-1),i-1);
  const {lista}=mahler(c(i));
  const keys=lista.map(a=>[...a].sort((x,y)=>x-y).join());
  assert.equal(new Set(keys).size,lista.length);
  for(const a of lista) {
    assert(a.every(x=>x>0&&Number.isInteger(x)));
    assert.equal(new Set(a).size,3);
    assert.equal(a.map(c).reduce((u,w)=>u+w),c(i));
  }
}
console.log('PASS  first maximum at 1296378, Mahler parameters and roots through m=10000');
for(const value of [0,-1,0.5,NaN,Infinity,1000000000001])assert.throws(()=>resolver(value),RangeError);
for(const value of [1,2,3,4,10,36,729,1000000000000]){
  const q=resolver(value);
  assert(q.total>=6*q.f.T);
}
const expected=fs.readFileSync(path.join(__dirname,'results.txt'),'utf8').split(/\r?\n/).filter(s=>/^\d+,/.test(s));
assert.equal(expected.length,5);
for(const s of expected){
  const [v,m,n,f,total,other]=s.split(',').map(Number);
  const q=resolver(n);
  assert.deepEqual([q.f.m,6*q.f.T,q.total,q.total-6*q.f.T],[m,f,total,other]);
  for(let j=1;j<=q.f.T;j++){
    const a=generar(v,j);
    assert.deepEqual(a.bases,q.f.lista[j-1]);
    assert.equal(a.n,n);
    assert.equal(a.tope,q.f.T);
  }
  assert.throws(()=>generar(v,q.f.T+1),RangeError);
}
console.log('PASS  input limits, five levels against Python and every admissible pair v,j');
const z=certificado();
assert.equal(z.num,16807);
assert.deepEqual(z.casos.map(o=>[o.n,o.si,o.fallos]),[[2058,0,[1806,216,30,0,6]],[588,0,[500,78,9,1,0]]]);
console.log('PASS  2646 degree-ten polynomials, two residue checks and both mismatch histograms');
console.log('Finite checks only. The global conclusion in the manuscript is conditional.');
