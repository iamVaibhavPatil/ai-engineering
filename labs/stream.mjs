import assert from 'node:assert/strict'

// NDJSON with a mandatory newline and an explicit final record.
function parse(chunks) {
  const decoder = new TextDecoder('utf-8', {fatal: true})
  let buffer = '', done = false, result = ''
  for (const chunk of chunks) {
    buffer += decoder.decode(chunk, {stream: true})
    let end
    while ((end = buffer.indexOf('\n')) !== -1) {
      const line = buffer.slice(0, end)
      buffer = buffer.slice(end+1)
      if (!line.trim()) continue
      if (done) throw Error('late frame')
      const item = JSON.parse(line)
      if (item.error) throw Error(item.error)
      result += item.message?.content ?? ''
      done = item.done === true
    }
    if (buffer.length > 65536) throw Error('oversized partial frame')
  }
  buffer += decoder.decode()
  if (!done || buffer.trim()) throw Error('incomplete')
  return result
}

const bytes = new TextEncoder().encode(
  '{"message":{"content":"café"},"done":false}\n{"done":true}\n')
for (let i=0; i<=bytes.length; i++) {
  assert.equal(parse([bytes.slice(0,i),bytes.slice(i)]), 'café')
}
assert.throws(()=>parse([bytes.slice(0,-2)]), /incomplete/)
assert.throws(()=>parse([bytes,bytes]), /late frame/)
console.log('NDJSON splits checked:',bytes.length+1)
