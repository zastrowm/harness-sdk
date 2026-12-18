// Viewer-response function for the docs site (cloudfront-js-2.0).
// An old URL's stub file in the release folder carries its new URL as S3 metadata
// (x-amz-meta-redirect-location). This turns that response into a 301, so redirects
// switch and roll back together with the release.
const HEADER = 'x-amz-meta-redirect-location';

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

function handler(event) {
  const response = event.response;
  const target = response.headers[HEADER];
  if (!target) {
    return response;
  }
  const location = target.value;
  const headers = {};
  for (const name in response.headers) {
    // The stub's body is dropped, so its body headers go too.
    if (name.indexOf('x-amz-') !== 0 && name.indexOf('content-') !== 0 && name !== 'etag' && name !== 'last-modified') {
      headers[name] = response.headers[name];
    }
  }
  headers.location = {
    value: location + (location.indexOf('?') === -1 ? querystring(event.request.querystring) : ''),
  };
  headers['cache-control'] = { value: 'public, max-age=3600' };
  return { statusCode: 301, statusDescription: 'Moved Permanently', headers, body: '' };
}
