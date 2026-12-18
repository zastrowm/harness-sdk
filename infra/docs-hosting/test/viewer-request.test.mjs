// Runs the viewer-request function under Node with a stand-in for CloudFront's key value store.
import assert from 'node:assert/strict'
import fs from 'node:fs'
import { test } from 'node:test'

const source = fs.readFileSync(new URL('../function/viewer-request.js', import.meta.url), 'utf8')

async function load(store) {
  const code = source
    .replace("import cf from 'cloudfront';", 'const cf = globalThis.__cf;')
    .concat('\nexport { handler };\n')
  globalThis.__cf = {
    kvs: () => ({
      get: async (key) => {
        if (!(key in store)) throw new Error('not found')
        return store[key]
      },
    }),
  }
  return (await import(`data:text/javascript,${encodeURIComponent(code)}#${Math.random()}`)).handler
}

const store = {
  __release: 'abc123',
  'r:/docs/user-guide/quickstart/': '/docs/user-guide/sdk/quickstart/overview/',
  'r:/docs/old-external/': 'https://example.com/new/',
}

function event(uri, querystring = {}) {
  return { request: { uri, querystring, headers: {} } }
}

test('old folder URL gets a 301 to its new page', async () => {
  const handler = await load(store)
  const res = await handler(event('/docs/user-guide/quickstart/'))
  assert.equal(res.statusCode, 301)
  assert.equal(res.headers.location.value, '/docs/user-guide/sdk/quickstart/overview/')
})

test('old URL without a trailing slash redirects in one hop', async () => {
  const handler = await load(store)
  const res = await handler(event('/docs/user-guide/quickstart'))
  assert.equal(res.headers.location.value, '/docs/user-guide/sdk/quickstart/overview/')
})

test('index.md and index.html twins follow their page', async () => {
  const handler = await load(store)
  assert.equal(
    (await handler(event('/docs/user-guide/quickstart/index.md'))).headers.location.value,
    '/docs/user-guide/sdk/quickstart/overview/index.md'
  )
  assert.equal(
    (await handler(event('/docs/user-guide/quickstart/index.html'))).headers.location.value,
    '/docs/user-guide/sdk/quickstart/overview/'
  )
})

test('query strings are kept on redirects', async () => {
  const handler = await load(store)
  const res = await handler(
    event('/docs/user-guide/quickstart/', { a: { value: '1' }, b: { value: 'x', multiValue: [{ value: 'x' }, { value: 'y' }] } })
  )
  assert.equal(res.headers.location.value, '/docs/user-guide/sdk/quickstart/overview/?a=1&b=x&b=y')
})

test('external redirect targets pass through', async () => {
  const handler = await load(store)
  assert.equal((await handler(event('/docs/old-external/'))).headers.location.value, 'https://example.com/new/')
})

test('folder without a trailing slash gets a 301 to the slash form', async () => {
  const handler = await load(store)
  const res = await handler(event('/docs'))
  assert.equal(res.statusCode, 301)
  assert.equal(res.headers.location.value, '/docs/')
})

test('dotted folder names are folders, not files', async () => {
  const handler = await load(store)
  const res = await handler(event('/docs/api/python/strands.telemetry.config/'))
  assert.equal(res.uri, '/releases/abc123/docs/api/python/strands.telemetry.config/index.html')
  const bare = await handler(event('/docs/api/python/strands.telemetry.config'))
  assert.equal(bare.headers.location.value, '/docs/api/python/strands.telemetry.config/')
})

test('pages and files are served from the live release', async () => {
  const handler = await load(store)
  assert.equal((await handler(event('/'))).uri, '/releases/abc123/index.html')
  assert.equal((await handler(event('/box/index.md'))).uri, '/releases/abc123/box/index.md')
  assert.equal((await handler(event('/_astro/app.B1x2.css'))).uri, '/releases/abc123/_astro/app.B1x2.css')
  assert.equal((await handler(event('/pagefind/wasm.en.pagefind'))).uri, '/releases/abc123/pagefind/wasm.en.pagefind')
})

test('no live release means 503', async () => {
  const handler = await load({})
  assert.equal((await handler(event('/'))).statusCode, 503)
})
