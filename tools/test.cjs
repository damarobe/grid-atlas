const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert')
const ui={},ctx=vm.createContext({console,assert,setTimeout,clearTimeout,setInterval,clearInterval,location:{hash:''},scrollTo(){},document:{querySelector(k){return k==='#hero'?null:ui[k]??={value:'',selectedIndex:0}},createElement(){return {}}}})
let doc=ctx.document;delete ctx.document;vm.runInContext(fs.readFileSync('site/d3.js','utf8'),ctx)
ctx.document=doc;vm.runInContext('document.querySelector= (f=>s=>s==="#hero"?null:f(s))(document.querySelector)',ctx)
for(let n of ['data','app','charts'])vm.runInContext(fs.readFileSync('site/'+n+'.js','utf8'),ctx,{filename:n+'.js'})
vm.runInContext(`
assert.equal(R.length,123);assert.equal(cited.length,45);assert.equal(T.length,87);assert.equal(B.length,226)
assert.equal(uniq(R.map(r=>r.uid)).length,123)
assert(B.flat().every(byKey))
function valid(s,n){
 assert(s&&s.length>50,n+' empty')
 let m=s.match(/.{0,50}(NaN|undefined|#term\\/-1|Infinity).{0,45}/)
 assert(!m,n+' '+m?.[0])
}
for(let i=1;i<=66;i++){
 for(let D of [cited,R,R.slice(0,1),R.filter(r=>!r.c.length)]){
 if(i>=20&&i<=32)D=D.filter(r=>r.has)
 valid(render(i,D),'Fig '+i)
 }
}
M.forEach(m=>valid(concept(m),m.name));R.forEach(r=>valid(study(r),r.uid));T.forEach((t,i)=>valid(tab(i),t.key))
console.log('Passed',M.length,'terms,',R.length,'records,',T.length,'tables, 66 figures in four sample configurations')
`,ctx)
