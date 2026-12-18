#!/usr/bin/env python3
"""Run function/*.js in CloudFront's own runtime before they go live.

Uploads the local code to each function's DEVELOPMENT stage (LIVE is untouched until cdk deploy),
then runs sample events with test-function. The viewer-request function reads the real key value store.

test_function.py --request-name <name> --response-name <name> --kvs-id <key value store id>
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# (uri, query string, expected status or None for "forwarded to origin", Location or forwarded uri suffix)
REQUEST_CASES = [
    ('/blog', {}, 301, '/blog/'),
    ('/blog', {'a': {'value': '1'}}, 301, '/blog/?a=1'),
    ('/blog/', {}, None, '/blog/index.html'),
    ('/docs/api/python/strands.telemetry.config/', {}, None, '/docs/api/python/strands.telemetry.config/index.html'),
    ('/docs/api/python/strands.telemetry.config', {}, 301, '/docs/api/python/strands.telemetry.config/'),
    ('/_astro/app.css', {}, None, '/_astro/app.css'),
    ('/box/index.md', {}, None, '/box/index.md'),
    ('/pagefind/wasm.en.pagefind', {}, None, '/pagefind/wasm.en.pagefind'),
]

# (response headers, query string, expected status, expected Location)
RESPONSE_CASES = [
    ({'x-amz-meta-redirect-location': {'value': '/new/'}, 'content-type': {'value': 'text/html'}}, {}, 301, '/new/'),
    ({'x-amz-meta-redirect-location': {'value': '/new/'}}, {'u': {'value': '1'}}, 301, '/new/?u=1'),
    ({'content-type': {'value': 'text/html'}}, {}, 200, None),
]


def aws(*args):
    out = subprocess.run(['aws', *args], check=True, text=True, capture_output=True).stdout
    return json.loads(out) if out.strip() else None


def stage(name, code, tmp):
    """Put code on the DEVELOPMENT stage and return its ETag."""
    described = aws('cloudfront', 'describe-function', '--name', name, '--stage', 'DEVELOPMENT')
    config = described['FunctionSummary']['FunctionConfig']
    fields = {'Comment': config.get('Comment', ''), 'Runtime': config['Runtime']}
    if config.get('KeyValueStoreAssociations'):
        fields['KeyValueStoreAssociations'] = config['KeyValueStoreAssociations']
    (tmp / f'{name}.json').write_text(json.dumps(fields))
    (tmp / f'{name}.js').write_text(code)
    return aws('cloudfront', 'update-function', '--name', name, '--if-match', described['ETag'],
               '--function-config', f'file://{tmp}/{name}.json', '--function-code', f'fileb://{tmp}/{name}.js')['ETag']


def run(name, etag, event, tmp):
    (tmp / 'event.json').write_text(json.dumps(event))
    result = aws('cloudfront', 'test-function', '--name', name, '--if-match', etag,
                 '--stage', 'DEVELOPMENT', '--event-object', f'fileb://{tmp}/event.json')['TestResult']
    if result.get('FunctionErrorMessage'):
        return None, result['FunctionErrorMessage'], result.get('ComputeUtilization')
    return json.loads(result['FunctionOutput']), None, result.get('ComputeUtilization')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--request-name', required=True)
    parser.add_argument('--response-name', required=True)
    parser.add_argument('--kvs-id', required=True)
    args = parser.parse_args()

    failures = 0
    with tempfile.TemporaryDirectory() as raw:
        tmp = Path(raw)
        code = (HERE / 'function/viewer-request.js').read_text().replace('__KVS_ID__', args.kvs_id)
        etag = stage(args.request_name, code, tmp)
        for uri, qs, status, want in REQUEST_CASES:
            event = {'version': '1.0', 'context': {'eventType': 'viewer-request'}, 'viewer': {'ip': '192.0.2.1'},
                     'request': {'method': 'GET', 'uri': uri, 'querystring': qs, 'headers': {}, 'cookies': {}}}
            output, error, compute = run(args.request_name, etag, event, tmp)
            if error:
                ok, got = False, error
            elif status is None:
                got = output.get('request', {}).get('uri')
                ok = bool(got) and got.startswith('/releases/') and got.endswith(want)
            else:
                res = output.get('response') or {}
                got = (res.get('statusCode'), res.get('headers', {}).get('location', {}).get('value'))
                ok = got == (status, want)
            print(f'{"ok  " if ok else "FAIL"} request {uri} {qs or ""} -> {got} (compute {compute}%)')
            failures += not ok

        etag = stage(args.response_name, (HERE / 'function/viewer-response.js').read_text(), tmp)
        for headers, qs, status, want in RESPONSE_CASES:
            event = {'version': '1.0', 'context': {'eventType': 'viewer-response'}, 'viewer': {'ip': '192.0.2.1'},
                     'request': {'method': 'GET', 'uri': '/old/', 'querystring': qs, 'headers': {}, 'cookies': {}},
                     'response': {'statusCode': 200, 'statusDescription': 'OK', 'headers': headers, 'cookies': {}}}
            output, error, compute = run(args.response_name, etag, event, tmp)
            if error:
                ok, got = False, error
            else:
                res = output.get('response') or {}
                got = (res.get('statusCode'), res.get('headers', {}).get('location', {}).get('value'))
                ok = got == (status, want)
            print(f'{"ok  " if ok else "FAIL"} response {list(headers)} {qs or ""} -> {got} (compute {compute}%)')
            failures += not ok

    total = len(REQUEST_CASES) + len(RESPONSE_CASES)
    print(f'{total} cases, {failures} failed')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
