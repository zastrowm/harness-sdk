#!/usr/bin/env python3
"""Deploy a built site to the docs hosting stack.

1. Upload dist/ to s3://<bucket>/releases/<release>/ with explicit Content-Type and Cache-Control.
2. Copy 404.html to the bucket root (CloudFront error pages read a fixed path).
3. Sync dist/redirects.json into the key value store as r:<old path> -> <new path>.
4. Point __release at the new folder. This is the switch; everything before it is invisible.
5. Delete release folders beyond the newest --keep.

Rollback: deploy.py --rollback <release> only moves __release.
Needs the AWS CLI v2 (KeyValueStore calls are SigV4A).
"""

import argparse
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

BATCH = 50  # UpdateKeys limit
HASHED = 'public, max-age=31536000, immutable'
# Release paths never change content, so the edge keeps them; browsers recheck after 5 minutes.
PAGES = 'public, max-age=300, s-maxage=31536000'
TYPED = [
    ('*.html', 'text/html; charset=utf-8'),
    ('*.md', 'text/markdown; charset=utf-8'),
    ('*.txt', 'text/plain; charset=utf-8'),
]


def aws(*args, capture=True):
    result = subprocess.run(['aws', *args], check=True, text=True, capture_output=capture)
    return json.loads(result.stdout) if capture and result.stdout.strip() else None


def s3_copy(src, dest, cache, *filters, content_type=None):
    args = ['s3', 'cp', src, dest, '--recursive', '--only-show-errors', '--cache-control', cache, *filters]
    if content_type:
        args += ['--content-type', content_type]
    aws(*args, capture=False)


def upload(dist, bucket, release):
    dest = f's3://{bucket}/releases/{release}/'
    s3_copy(str(dist / '_astro'), f'{dest}_astro/', HASHED)
    for pattern, content_type in TYPED:
        s3_copy(str(dist), dest, PAGES, '--exclude', '*', '--include', pattern, '--exclude', '_astro/*',
                content_type=content_type)
    excludes = ['--exclude', '_astro/*', '--exclude', 'redirects.json']
    for pattern, _ in TYPED:
        excludes += ['--exclude', pattern]
    s3_copy(str(dist), dest, PAGES, *excludes)
    # /release.txt tells anyone which release is live.
    with tempfile.NamedTemporaryFile('w', suffix='.txt') as marker:
        marker.write(f'{release}\n')
        marker.flush()
        aws('s3', 'cp', marker.name, f'{dest}release.txt', '--only-show-errors', '--cache-control', PAGES,
            '--content-type', 'text/plain; charset=utf-8', capture=False)
    aws('s3', 'cp', str(dist / '404.html'), f's3://{bucket}/404.html', '--only-show-errors',
        '--cache-control', 'public, max-age=60', '--content-type', 'text/html; charset=utf-8', capture=False)


def redirect_keys(dist):
    redirects = json.loads((dist / 'redirects.json').read_text())
    keys = {}
    for source, target in redirects.items():
        path = source if source.endswith('.html') else source.rstrip('/') + '/'
        key = f'r:{path}'
        if len(key.encode()) > 512 or len(target.encode()) > 1024:
            sys.exit(f'redirect too long for the key value store: {source} -> {target}')
        keys[key] = target
    return keys


def list_keys(kvs):
    keys, token = {}, None
    while True:
        args = ['cloudfront-keyvaluestore', 'list-keys', '--kvs-arn', kvs, '--max-results', '50']
        if token:
            args += ['--next-token', token]
        page = aws(*args)
        keys.update({item['Key']: item['Value'] for item in page.get('Items', [])})
        token = page.get('NextToken')
        if not token:
            return keys


def update_keys(kvs, puts=(), deletes=()):
    puts, deletes = list(puts), list(deletes)
    while puts or deletes:
        batch_puts, puts = puts[:BATCH], puts[BATCH:]
        room = BATCH - len(batch_puts)
        batch_deletes, deletes = deletes[:room], deletes[room:]
        etag = aws('cloudfront-keyvaluestore', 'describe-key-value-store', '--kvs-arn', kvs)['ETag']
        with tempfile.TemporaryDirectory() as tmp:
            args = ['cloudfront-keyvaluestore', 'update-keys', '--kvs-arn', kvs, '--if-match', etag]
            if batch_puts:
                (Path(tmp) / 'puts.json').write_text(json.dumps([{'Key': k, 'Value': v} for k, v in batch_puts]))
                args += ['--puts', f'file://{tmp}/puts.json']
            if batch_deletes:
                (Path(tmp) / 'deletes.json').write_text(json.dumps([{'Key': k} for k in batch_deletes]))
                args += ['--deletes', f'file://{tmp}/deletes.json']
            aws(*args)


def sync_redirects(dist, kvs):
    wanted = redirect_keys(dist)
    current = {k: v for k, v in list_keys(kvs).items() if k.startswith('r:')}
    puts = [(k, v) for k, v in wanted.items() if current.get(k) != v]
    deletes = [k for k in current if k not in wanted]
    started = time.monotonic()
    update_keys(kvs, puts, deletes)
    print(f'redirects: {len(wanted)} wanted, {len(puts)} written, {len(deletes)} deleted '
          f'in {time.monotonic() - started:.1f}s')


def releases(bucket):
    page = aws('s3api', 'list-objects-v2', '--bucket', bucket, '--prefix', 'releases/', '--delimiter', '/')
    folders = [p['Prefix'] for p in page.get('CommonPrefixes', [])]
    dated = []
    for folder in folders:
        first = aws('s3api', 'list-objects-v2', '--bucket', bucket, '--prefix', f'{folder}index.html')
        stamp = first['Contents'][0]['LastModified'] if first.get('Contents') else ''
        dated.append((stamp, folder.split('/')[1]))
    return [name for _, name in sorted(dated, reverse=True)]


def prune(bucket, keep, live):
    for name in releases(bucket)[keep:]:
        if name != live:
            print(f'deleting old release {name}')
            aws('s3', 'rm', f's3://{bucket}/releases/{name}/', '--recursive', '--only-show-errors', capture=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--bucket', required=True)
    parser.add_argument('--kvs-arn', required=True)
    parser.add_argument('--release', required=True, help='release folder name, usually the commit SHA')
    parser.add_argument('--dist', type=Path, default=Path('site/dist'))
    parser.add_argument('--keep', type=int, default=5)
    parser.add_argument('--rollback', action='store_true', help='only point __release at an existing release')
    args = parser.parse_args()

    if args.rollback:
        if args.release not in releases(args.bucket):
            sys.exit(f'no release folder {args.release}')
    else:
        upload(args.dist, args.bucket, args.release)
        sync_redirects(args.dist, args.kvs_arn)
    update_keys(args.kvs_arn, [('__release', args.release)])
    print(f'live release: {args.release}')
    if not args.rollback:
        prune(args.bucket, args.keep, args.release)


if __name__ == '__main__':
    main()
