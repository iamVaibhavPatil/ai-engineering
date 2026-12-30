// Synthetic fixtures only. No filesystem or shell tools.
import assert from 'node:assert/strict'
const local=process.argv.includes('--local')
const db={payment:{receipt:'p17',status:'settled'},access:{status:'inactive'}}
const seen={}
function read(action){
  if(!['payment','access'].includes(action))throw Error('Denied')
  if(Object.hasOwn(seen,action))throw Error('Repeated read, stopping')
  seen[action]=db[action]
}
const options=['payment','access','finish']
async function choose(){
  if(!local)return options.find(x=>!Object.hasOwn(seen,x))
  const prompt='Investigate missing access. Read payment and access in turn. When both are known finish. Return JSON with action payment, access or finish. Current evidence: '+JSON.stringify(seen)
  const r=await fetch('http://127.0.0.1:11434/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},signal:AbortSignal.timeout(120000),body:JSON.stringify({
    model:process.env.MODEL||'qwen3.5:9b',messages:[{role:'user',content:prompt}],
    stream:false,think:false,options:{temperature:0,num_predict:128},
    format:{type:'object',properties:{action:{type:'string',enum:options}},required:['action'],additionalProperties:false}
  })})
  if(!r.ok)throw Error('Ollama HTTP '+r.status)
  const proposed=JSON.parse((await r.json()).message.content)
  if(Object.keys(proposed).length!==1||!options.includes(proposed.action))throw Error('Invalid proposal')
  return proposed.action
}
assert.throws(()=>read('refund'),/Denied/)
let verified=false
for(let step=1;step<=4;step++){
  const action=await choose()
  console.log(step,action)
  if(action==='finish'){
    if(!seen.payment||!seen.access)throw Error('Incomplete evidence')
    console.log('Receipt',seen.payment.receipt,seen.payment.status,'• access',seen.access.status)
    verified=true
    break
  }
  read(action)
  console.log(seen[action])
}
assert.ok(verified,'Budget exhausted')
