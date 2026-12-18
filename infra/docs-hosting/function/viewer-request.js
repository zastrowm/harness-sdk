// Viewer-request function for the docs site (cloudfront-js-2.0).
// 1. Folder URLs without a trailing slash get a 301 to the slash form, as GitHub Pages does.
// 2. Everything else is served from the live release folder, releases/<sha>/.
// Old-URL redirects are not here: each release stores them on its stub files (see viewer-response.js).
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

async function handler(event) {
  const request = event.request;
  const uri = request.uri;
  const last = uri.slice(uri.lastIndexOf('/') + 1);

  if (!FILE.test(last) && !uri.endsWith('/')) {
    return {
      statusCode: 301,
      statusDescription: 'Moved Permanently',
      headers: {
        location: { value: `${uri}/${querystring(request.querystring)}` },
        'cache-control': { value: 'public, max-age=3600' },
      },
    };
  }

  let release;
  try {
    release = await kvs.get('__release');
  } catch (e) {
    return { statusCode: 503, statusDescription: 'Service Unavailable' };
  }
  request.uri = `/releases/${release}${uri.endsWith('/') ? `${uri}index.html` : uri}`;
  return request;
}
