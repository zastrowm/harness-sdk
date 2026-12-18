# Docs hosting on S3 + CloudFront (test)

A test stack for serving strandsagents.com from a private S3 bucket behind CloudFront, so old URLs get real 301s instead of meta-refresh stubs.

- `bin/app.mjs`: the CDK stack (private bucket with Origin Access Control, distribution, security headers, key value store, viewer-request function, GitHub OIDC deploy role).
- `function/viewer-request.js`: old-URL redirects from the key value store, trailing-slash redirects, `index.html`, and the live release folder.
- `scripts/deploy.py`: uploads a build to `releases/<sha>/`, syncs `site/dist/redirects.json` into the key value store, then switches `__release`. `--rollback <sha>` only switches.
- `scripts/compare.py`: checks every sitemap URL, `index.md` twin and old URL against the live site.

```sh
npm install
npm test
npx cdk deploy -c githubRepo=<owner>/<repo> -c githubEnvironment=<environment>
```

The account needs an IAM OIDC provider for `token.actions.githubusercontent.com` and a bootstrapped CDK. `cdk destroy` removes everything, bucket contents included.
