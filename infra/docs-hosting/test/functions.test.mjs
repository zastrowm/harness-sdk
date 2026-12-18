// Runs the CloudFront functions under Node with a stand-in for the key value store.
import assert from 'node:assert/strict'
import fs from 'node:fs'
import { test } from 'node:test'

function source(name) {
  return fs.readFileSync(new URL(`../function/${name}`, import.meta.url), 'utf8')
}

async function load(name, store = {}) {
  const code = source(name)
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

const store = { __release: 'abc123' }

function request(uri, querystring = {}) {
  return { request: { uri, querystring, headers: {} } }
}

function response(headers, querystring = {}) {
  return { request: { uri: '/x/', querystring, headers: {} }, response: { statusCode: 200, headers } }
}

test('folder without a trailing slash gets a 301 to the slash form', async () => {
  const handler = await load('viewer-request.js', store)
  const res = await handler(request('/docs'))
  assert.equal(res.statusCode, 301)
  assert.equal(res.headers.location.value, '/docs/')
})

test('trailing-slash redirect keeps the query string', async () => {
  const handler = await load('viewer-request.js', store)
  const res = await handler(request('/docs', { a: { value: '1' }, b: { value: 'x', multiValue: [{ value: 'x' }, { value: 'y' }] } }))
  assert.equal(res.headers.location.value, '/docs/?a=1&b=x&b=y')
})

test('dotted folder names are folders, not files', async () => {
  const handler = await load('viewer-request.js', store)
  const res = await handler(request('/docs/api/python/strands.telemetry.config/'))
  assert.equal(res.uri, '/releases/abc123/docs/api/python/strands.telemetry.config/index.html')
  const bare = await handler(request('/docs/api/python/strands.telemetry.config'))
  assert.equal(bare.headers.location.value, '/docs/api/python/strands.telemetry.config/')
})

test('pages and files are served from the live release', async () => {
  const handler = await load('viewer-request.js', store)
  assert.equal((await handler(request('/'))).uri, '/releases/abc123/index.html')
  assert.equal((await handler(request('/box/index.md'))).uri, '/releases/abc123/box/index.md')
  assert.equal((await handler(request('/_astro/app.B1x2.css'))).uri, '/releases/abc123/_astro/app.B1x2.css')
  assert.equal((await handler(request('/pagefind/wasm.en.pagefind'))).uri, '/releases/abc123/pagefind/wasm.en.pagefind')
})

test('no live release means 503', async () => {
  const handler = await load('viewer-request.js', {})
  assert.equal((await handler(request('/'))).statusCode, 503)
})

test('a stub with redirect metadata becomes a 301 with no body', async () => {
  const handler = await load('viewer-response.js')
  const res = await handler(
    response({
      'x-amz-meta-redirect-location': { value: '/docs/user-guide/sdk/quickstart/overview/' },
      'content-type': { value: 'text/html; charset=utf-8' },
      'content-length': { value: '0' },
      'x-amz-version-id': { value: 'v1' },
      'x-cache': { value: 'Hit from cloudfront' },
    })
  )
  assert.equal(res.statusCode, 301)
  assert.equal(res.headers.location.value, '/docs/user-guide/sdk/quickstart/overview/')
  assert.equal(res.body, '')
  assert.equal(res.headers['content-type'], undefined)
  assert.equal(res.headers['x-amz-meta-redirect-location'], undefined)
  assert.equal(res.headers['x-amz-version-id'], undefined)
  assert.equal(res.headers['x-cache'].value, 'Hit from cloudfront')
})

test('redirects keep the query string unless the target has one', async () => {
  const handler = await load('viewer-response.js')
  const qs = { utm: { value: 'x' } }
  const plain = await handler(response({ 'x-amz-meta-redirect-location': { value: '/new/' } }, qs))
  assert.equal(plain.headers.location.value, '/new/?utm=x')
  const own = await handler(response({ 'x-amz-meta-redirect-location': { value: 'https://example.com/?a=1' } }, qs))
  assert.equal(own.headers.location.value, 'https://example.com/?a=1')
})

test('responses without redirect metadata pass through unchanged', async () => {
  const handler = await load('viewer-response.js')
  const event = response({ 'content-type': { value: 'text/html' } })
  assert.equal(await handler(event), event.response)
})
