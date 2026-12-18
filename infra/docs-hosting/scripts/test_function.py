#!/usr/bin/env python3
"""Run function/viewer-request.js in CloudFront's own runtime before it goes live.

Uploads the local code to the function's DEVELOPMENT stage (LIVE is untouched until cdk deploy),
then runs sample requests with test-function against the real key value store.

test_function.py --name <function name> --kvs-id <key value store id>
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# (uri, query string, expected status or None for "forwarded to origin", Location or forwarded uri suffix)
CASES = [
    ('/blog', {}, 301, '/blog/'),
    ('/blog', {'a': {'value': '1'}}, 301, '/blog/?a=1'),
    ('/blog/', {}, None, '/blog/index.html'),
    ('/docs/api/python/strands.telemetry.config/', {}, None, '/docs/api/python/strands.telemetry.config/index.html'),
    ('/docs/api/python/strands.telemetry.config', {}, 301, '/docs/api/python/strands.telemetry.config/'),
    ('/_astro/app.css', {}, None, '/_astro/app.css'),
    ('/box/index.md', {}, None, '/box/index.md'),
    ('/pagefind/wasm.en.pagefind', {}, None, '/pagefind/wasm.en.pagefind'),
]


def aws(*args):
    out = subprocess.run(['aws', *args], check=True, text=True, capture_output=True).stdout
    return json.loads(out) if out.strip() else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--name', required=True)
    parser.add_argument('--kvs-id', required=True)
    parser.add_argument('--redirect', action='append', default=[],
                        help='old=new pair already in the store, e.g. /docs/user-guide/quickstart/=/docs/...')
    args = parser.parse_args()

    code = (HERE / 'function/viewer-request.js').read_text().replace('__KVS_ID__', args.kvs_id)
    described = aws('cloudfront', 'describe-function', '--name', args.name, '--stage', 'DEVELOPMENT')
    config = described['FunctionSummary']['FunctionConfig']
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'fn.js').write_text(code)
        (Path(tmp) / 'config.json').write_text(json.dumps({
            'Comment': config.get('Comment', ''),
            'Runtime': config['Runtime'],
            'KeyValueStoreAssociations': config['KeyValueStoreAssociations'],
        }))
        etag = aws('cloudfront', 'update-function', '--name', args.name, '--if-match', described['ETag'],
                   '--function-config', f'file://{tmp}/config.json',
                   '--function-code', f'fileb://{tmp}/fn.js')['ETag']

        cases = list(CASES)
        for pair in args.redirect:
            old, new = pair.split('=', 1)
            cases += [(old, {}, 301, new), (old + 'index.md', {}, 301, new + 'index.md'),
                      (old.rstrip('/'), {}, 301, new)]

        failures = 0
        for uri, qs, status, want in cases:
            event = {'version': '1.0', 'context': {'eventType': 'viewer-request'}, 'viewer': {'ip': '192.0.2.1'},
                     'request': {'method': 'GET', 'uri': uri, 'querystring': qs, 'headers': {}, 'cookies': {}}}
            (Path(tmp) / 'event.json').write_text(json.dumps(event))
            result = aws('cloudfront', 'test-function', '--name', args.name, '--if-match', etag,
                         '--stage', 'DEVELOPMENT', '--event-object', f'fileb://{tmp}/event.json')['TestResult']
            if result.get('FunctionErrorMessage'):
                print(f'FAIL {uri}: {result["FunctionErrorMessage"]}')
                failures += 1
                continue
            output = json.loads(result['FunctionOutput'])
            response, request = output.get('response'), output.get('request')
            if status is None:
                got = request and request['uri']
                ok = bool(got) and got.startswith('/releases/') and got.endswith(want)
            else:
                got = response and (response.get('statusCode'), response['headers'].get('location', {}).get('value'))
                ok = bool(got) and got[0] == status and got[1] == want
            print(f'{"ok  " if ok else "FAIL"} {uri} -> {got} (compute {result.get("ComputeUtilization")}%)')
            failures += not ok
    print(f'{len(cases)} cases, {failures} failed')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
