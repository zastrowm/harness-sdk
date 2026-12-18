#!/usr/bin/env python3
"""Compare the CloudFront copy of the site with the live site, URL by URL.

compare.py --test https://dXXXX.cloudfront.net [--live https://strandsagents.com] [--redirects site/dist/redirects.json]

Checks, without following redirects:
- every URL in the live sitemap and its index.md twin: status, Content-Type, body hash
- every old URL in redirects.json: CloudFront should answer 301 to the listed target, live answers 200 with a stub
- a few fixed cases (trailing slash, dotted folders, 404 page, headers)
Writes a JSON report next to --out and prints a summary.
"""

import argparse
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'strands-docs-hosting-compare'})
    try:
        with OPENER.open(request, timeout=30) as response:
            body = response.read()
            status, headers = response.status, response.headers
    except urllib.error.HTTPError as error:
        body, status, headers = error.read(), error.code, error.headers
    except Exception as error:  # network errors are results too
        return {'status': 0, 'error': str(error)}
    return {
        'status': status,
        'type': headers.get('Content-Type', ''),
        'location': headers.get('Location', ''),
        'sha': hashlib.sha256(body).hexdigest()[:16],
        'headers': {k.lower(): v for k, v in headers.items()},
    }


def sitemap_paths(live):
    index = urllib.request.urlopen(f'{live}/sitemap-index.xml', timeout=30).read().decode()
    paths = []
    for sitemap in re.findall(r'<loc>([^<]+)</loc>', index):
        body = urllib.request.urlopen(sitemap, timeout=30).read().decode()
        paths += [urlsplit(loc).path for loc in re.findall(r'<loc>([^<]+)</loc>', body)]
    return paths


def pairs(live, test, paths, workers):
    def both(path):
        return path, fetch(live + path), fetch(test + path)

    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(both, paths))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--test', required=True)
    parser.add_argument('--live', default='https://strandsagents.com')
    parser.add_argument('--redirects')
    parser.add_argument('--out', default='compare-report.json')
    parser.add_argument('--workers', type=int, default=16)
    args = parser.parse_args()
    live, test = args.live.rstrip('/'), args.test.rstrip('/')

    pages = sitemap_paths(live)
    twins = [p + 'index.md' for p in pages if p.endswith('/')]
    report = {'pages': [], 'twins': [], 'redirects': [], 'cases': []}
    problems = []

    for name, paths in (('pages', pages), ('twins', twins)):
        for path, a, b in pairs(live, test, paths, args.workers):
            same = a.get('sha') == b.get('sha')
            row = {'path': path, 'live': a.get('status'), 'test': b.get('status'),
                   'live_type': a.get('type'), 'test_type': b.get('type'), 'same_body': same}
            report[name].append(row)
            if a.get('status') != b.get('status'):
                problems.append(f'{name}: {path} live {a.get("status")} test {b.get("status")}')

    if args.redirects:
        redirects = json.load(open(args.redirects))
        sources = [s if s.endswith('.html') else s.rstrip('/') + '/' for s in redirects]
        for path, a, b in pairs(live, test, sources, args.workers):
            target = redirects.get(path.rstrip('/')) or redirects.get(path)
            ok = b.get('status') == 301 and b.get('location') == target
            report['redirects'].append({'path': path, 'target': target, 'live': a.get('status'),
                                        'test': b.get('status'), 'location': b.get('location'), 'ok': ok})
            if not ok:
                problems.append(f'redirect: {path} -> got {b.get("status")} {b.get("location")!r}, want 301 {target!r}')

    cases = [
        ('/blog', 301, '/blog/'),
        ('/docs/api/python/strands.telemetry.config/', 200, None),
        ('/docs/api/python/strands.telemetry.config', 301, '/docs/api/python/strands.telemetry.config/'),
        ('/does-not-exist/', 404, None),
        ('/index.md', 200, None),
        ('/llms.txt', 200, None),
        ('/latest/llms.txt', 200, None),
        ('/sitemap-index.xml', 200, None),
        ('/docs/api/rust/reference/strands/index.html', 200, None),
    ]
    for path, status, location in cases:
        b = fetch(test + path)
        ok = b.get('status') == status and (location is None or b.get('location') == location)
        report['cases'].append({'path': path, 'want': status, 'got': b.get('status'),
                                'location': b.get('location'), 'type': b.get('type'), 'ok': ok})
        if not ok:
            problems.append(f'case: {path} got {b.get("status")} {b.get("location")!r}, want {status} {location!r}')
    report['headers'] = fetch(test + '/').get('headers', {})

    json.dump(report, open(args.out, 'w'), indent=2)

    def summary(rows):
        statuses = Counter((r['live'], r['test']) for r in rows)
        same = sum(r['same_body'] for r in rows)
        return f'{len(rows)} URLs, (live, test) status pairs {dict(statuses)}, identical bodies {same}'

    print('pages:', summary(report['pages']))
    print('index.md twins:', summary(report['twins']))
    if args.redirects:
        good = sum(r['ok'] for r in report['redirects'])
        print(f'redirects: {good}/{len(report["redirects"])} answer 301 to the listed target')
    print(f'cases: {sum(c["ok"] for c in report["cases"])}/{len(report["cases"])} as expected')
    types = Counter((r['live_type'], r['test_type']) for r in report['pages'] + report['twins'] if r['live_type'] != r['test_type'])
    for (a, b), n in types.most_common(10):
        print(f'content-type differs ({n}): live {a!r} test {b!r}')
    print(f'{len(problems)} problems')
    for line in problems[:40]:
        print('  ' + line)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
