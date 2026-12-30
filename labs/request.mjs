// Node 20+. Defaults to loopback. Hosted modes make billable requests.
const env = process.env, vendor = env.PROVIDER || 'local'
const input = 'Separate known facts and unknowns. Payment p17 settled. Access inactive.'
const messages = [{ role:'user', content:input }]
const model = env.MODEL || (vendor === 'local' ? 'qwen3.5:9b' : '')
if(!model) throw Error('Set MODEL to an available hosted model ID')
const routes = {
  local:['http://127.0.0.1:11434/api/chat',{}, {model,messages,stream:false,think:false,options:{num_predict:512}}],
  openai:['https://api.openai.com/v1/responses',{Authorization:'Bearer '+env.OPENAI_API_KEY},{model,input,max_output_tokens:512,store:false}],
  claude:['https://api.anthropic.com/v1/messages',{'x-api-key':env.ANTHROPIC_API_KEY,'anthropic-version':'2023-06-01'},{model,messages,max_tokens:512}]
}
if(!Object.hasOwn(routes,vendor)) throw Error('Use local, openai or claude')
if(vendor==='openai'&&!env.OPENAI_API_KEY || vendor==='claude'&&!env.ANTHROPIC_API_KEY)throw Error('Missing provider credential')
const [url,headers,payload] = routes[vendor]
const start=performance.now()
const r=await fetch(url,{method:'POST',headers:{...headers,'Content-Type':'application/json'},body:JSON.stringify(payload),signal:AbortSignal.timeout(120000)})
if(!r.ok)throw Error('HTTP '+r.status+' Check model, credentials and limits')
const result=await r.json()
console.log(JSON.stringify(result,null,2))
console.log('Wall ms',Math.round(performance.now()-start))
if(result.eval_duration) console.log('Decode tokens/s',result.eval_count*1e9/result.eval_duration)
