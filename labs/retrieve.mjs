const docs=[
  ['A','p1','The user cannot access the subscription.'],
  ['A','p2','The bank accepted the payment.'],
  ['B','p3','The entitlement has expired.']
]
const allowed=docs.filter(([tenant])=>tenant==='A')
const input=['Why is my entitlement inactive?',...allowed.map(row=>row[2])]
const r=await fetch('http://127.0.0.1:11434/api/embed',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({model:'qwen3-embedding:0.6b',input})})
if(!r.ok)throw Error('Check embedding model and Ollama: '+r.status)
const [q,...v]=(await r.json()).embeddings
function cosine(a,b){
  const dot=(x,y)=>x.reduce((s,n,i)=>s+n*y[i],0)
  return dot(a,b)/Math.sqrt(dot(a,a)*dot(b,b))
}
console.table(allowed.map((row,i)=>({source:row[1],text:row[2],score:cosine(q,v[i])})).sort((a,b)=>b.score-a.score))
