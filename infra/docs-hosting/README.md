# Docs hosting on S3 + CloudFront (test)

A test stack for serving strandsagents.com from a private S3 bucket behind CloudFront, so old URLs get real 301s instead of meta-refresh stubs.

- `bin/app.mjs`: the CDK stack (private bucket with Origin Access Control, distribution, security headers, key value store for the live-release pointer, two CloudFront Functions, GitHub OIDC deploy role).
- `function/viewer-request.js`: trailing-slash redirects, `index.html`, and the live release folder.
- `function/viewer-response.js`: turns an old URL's stub file into a 301, using the `redirect-location` metadata the deploy stores on it.
- `scripts/deploy.py`: uploads a build to `releases/<sha>/`, rewrites each old URL in `site/dist/redirects.json` as an empty stub (`index.html` and `index.md`) with that metadata, then switches `__release`. Redirects live in the release, so they switch and roll back with it. `--rollback <sha>` only switches.
- `scripts/test_function.py`: runs both functions in CloudFront's own runtime.
- `scripts/compare.py`: checks every sitemap URL, `index.md` twin and old URL against the live site.

```sh
npm install
npm test
npx cdk deploy -c githubRepo=<owner>/<repo> -c githubEnvironment=<environment>
```

The account needs an IAM OIDC provider for `token.actions.githubusercontent.com` and a bootstrapped CDK. `cdk destroy` removes everything, bucket contents included.
