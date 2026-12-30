import assert from 'node:assert/strict'
function experiment(stable) {
  const ledger=new Map()
  function submit(order,attempt){
    const key=stable?order:order+'-'+attempt
    if(!ledger.has(key))ledger.set(key,ledger.size+1)
    if(attempt===1)throw Error('Reply lost after commit')
    return ledger.get(key)
  }
  for(const order of ['order42','order43']){
    assert.throws(()=>submit(order,1),/Reply lost/)
    submit(order,2)
  }
  return ledger.size
}
console.log('Different keys:',experiment(false),'Stable keys:',experiment(true))
assert.equal(experiment(false),4)
assert.equal(experiment(true),2)
