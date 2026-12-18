// Viewer-request function for the docs site (cloudfront-js-2.0).
// 1. Old URLs listed in the key value store get a real 301.
// 2. Folder URLs without a trailing slash get a 301 to the slash form, as GitHub Pages does.
// 3. Everything else is served from the live release folder, releases/<sha>/.
import cf from 'cloudfront';

const kvs = cf.kvs('__KVS_ID__');

// Only these endings mean "file". Python API folders such as strands.telemetry.config/ have dots too.
const FILE = /\.(html?|md|txt|xml|json|js|mjs|css|svg|png|jpe?g|gif|webp|avif|ico|woff2?|ttf|otf|mp4|webm|pdf|webmanifest|map|wasm|pagefind|pf_fragment|pf_index|pf_meta|nojekyll)$/i;

function querystring(qs) {
  const parts = [];
  for (const key in qs) {
    const entry = qs[key];
    const values = entry.multiValue ? entry.multiValue.map((v) => v.value) : [entry.value];
    // The CloudFront runtime has no for...of.
    for (let i = 0; i < values.length; i++) {
      parts.push(values[i] === '' ? key : `${key}=${values[i]}`);
    }
  }
  return parts.length ? `?${parts.join('&')}` : '';
}

function redirect(location, request) {
  return {
    statusCode: 301,
    statusDescription: 'Moved Permanently',
    headers: {
      location: { value: location + (location.indexOf('?') === -1 ? querystring(request.querystring) : '') },
      'cache-control': { value: 'public, max-age=3600' },
    },
  };
}

async function lookup(key) {
  try {
    return await kvs.get(key);
  } catch (e) {
    return null;
  }
}

async function handler(event) {
  const request = event.request;
  const uri = request.uri;
  const last = uri.slice(uri.lastIndexOf('/') + 1);
  const isFile = FILE.test(last);

  // Redirect keys are folder paths with a trailing slash. index.md twins follow their page.
  let key = uri;
  let suffix = '';
  if (uri.endsWith('/index.md')) {
    key = uri.slice(0, -'index.md'.length);
    suffix = 'index.md';
  } else if (uri.endsWith('/index.html')) {
    key = uri.slice(0, -'index.html'.length);
  } else if (!isFile && !uri.endsWith('/')) {
    key = `${uri}/`;
  }
  const target = await lookup(`r:${key}`);
  if (target !== null) {
    return redirect(suffix && target.endsWith('/') ? target + suffix : target, request);
  }

  if (!isFile && !uri.endsWith('/')) {
    return redirect(`${uri}/`, request);
  }

  const release = await lookup('__release');
  if (release === null) {
    return { statusCode: 503, statusDescription: 'Service Unavailable' };
  }
  request.uri = `/releases/${release}${uri.endsWith('/') ? `${uri}index.html` : uri}`;
  return request;
}
