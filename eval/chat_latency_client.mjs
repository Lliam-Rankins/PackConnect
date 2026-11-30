// Mirrors the load loop in frontend/src/Messaging.jsx for both delivery strategies.
import { createRequire } from 'node:module'
import { readFileSync, writeFileSync } from 'node:fs'

const require = createRequire(new URL('../frontend/package.json', import.meta.url))
const { createClient } = require('@supabase/supabase-js')
const [out, count = '60'] = process.argv.slice(2)
const { base, pairs } = JSON.parse(readFileSync(0, 'utf8'))
const sleep = (ms) => new Promise((done) => setTimeout(done, ms))

async function api(path, cookie, body) {
  const response = await fetch(base + path, {
    method: body ? 'POST' : 'GET',
    headers: { Cookie: cookie, 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  })
  if (!response.ok) throw new Error(`${path} -> ${response.status}`)
  return response.json()
}

async function run(mode) {
  const pair = pairs[mode]
  const path = `/api/requests/${pair.request}/messages`
  const waiting = new Map()
  let cursor = 0
  let connected = false
  let running = false
  let again = false
  let stopped = false
  let timer
  let fetches = 0
  async function load() {
    if (stopped) return
    if (running) { again = true; return }
    running = true
    clearTimeout(timer)
    let failed = false
    try {
      fetches++
      const data = await api(`${path}?after_id=${cursor}`, pair.recipient)
      const now = performance.now()
      for (const m of data.messages) {
        cursor = m.id
        waiting.get(m.body)?.(now)
      }
    } catch (error) {
      failed = true
      console.error(mode, error.message)
    }
    running = false
    if (again) { again = false; load() }
    else if (!stopped) timer = setTimeout(load, connected ? 30000 : failed ? 5000 : 3000)
  }

  let client
  if (mode === 'realtime') {
    const config = await api('/api/realtime', pair.recipient)
    client = createClient(config.url, config.key, { auth: { persistSession: false, autoRefreshToken: false } })
    await new Promise((done, fail) => {
      setTimeout(() => fail(new Error('subscribe timed out')), 20000).unref()
      client.channel(config.topic)
        .on('broadcast', { event: 'changed' }, () => load())
        .subscribe((status) => {
          if (status === 'SUBSCRIBED') { connected = true; done() }
        })
    })
  }
  await load()
  await sleep(2000)

  const samples = []
  let missed = 0
  const began = performance.now()
  const startFetches = fetches
  for (let i = 0; i < Number(count); i++) {
    // Random gap so sends land at an even spread of points in the polling cycle.
    await sleep(1000 + Math.random() * 6000)
    const body = `${mode}-${i}`
    const arrived = new Promise((done) => waiting.set(body, done))
    const sent = performance.now()
    await api(path, pair.sender, { body })
    const at = await Promise.race([arrived, sleep(45000).then(() => null)])
    if (at === null) missed++
    else samples.push(at - sent)
    if ((i + 1) % 10 === 0) console.log(mode, `${i + 1}/${count}`)
  }
  const minutes = (performance.now() - began) / 60000
  const perMinute = (fetches - startFetches) / minutes

  // Idle chat: background requests with no messages being sent.
  await sleep(3000)
  const idleStart = fetches
  await sleep(120000)
  const idlePerMinute = (fetches - idleStart) / 2
  stopped = true
  clearTimeout(timer)
  await client?.removeAllChannels()

  const sorted = [...samples].sort((a, b) => a - b)
  const q = (p) => {
    const at = (sorted.length - 1) * p
    const low = Math.floor(at)
    return sorted[low] + (sorted[Math.min(low + 1, sorted.length - 1)] - sorted[low]) * (at - low)
  }
  return {
    n: samples.length, missed,
    mean: samples.reduce((a, b) => a + b, 0) / samples.length,
    median: q(0.5), p95: q(0.95), min: sorted[0], max: sorted.at(-1),
    activeFetchesPerMinute: perMinute, idleFetchesPerMinute: idlePerMinute,
    samples,
  }
}

const [polling, realtime] = await Promise.all([run('polling'), run('realtime')])
writeFileSync(out, JSON.stringify({ measured: new Date().toISOString(), polling, realtime }, null, 1))
for (const [name, { samples, ...summary }] of Object.entries({ polling, realtime })) console.log(name, JSON.stringify(summary))
process.exit(0)
