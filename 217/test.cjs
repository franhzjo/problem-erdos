const assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const [src,ui]=Array.from(html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g),m=>m[1]);
new Function(src+ui);
const {P,best,solve,ds,key}=new Function(src+'\nreturn {P,best,solve,ds,key}')();
function* permutations(a){if(!a.length)yield [];for(const i of a)for(const p of permutations(a.filter(j=>i!==j)))yield [i,...p]}
for(const n of [4,5,6]){
 let low=100,count=0;
 for(const A of permutations(best[n])){
   const [del]=solve(A);count++;low=Math.min(low,del.length);
   for(let i=0;i<n;i++)for(const d of [-1,1]){
    let prev=0;
    for(let j=i+d;j>=0&&j<n;j+=d)if(!del.includes(key(A[i],A[j]))){
      const r=ds(n,A[i],A[j]);assert(r>prev);prev=r
    }
   }
 }
 assert.equal(low,solve(best[n])[0].length);assert.equal(low,2*(n-4));
 console.log(n,count,low)
}
