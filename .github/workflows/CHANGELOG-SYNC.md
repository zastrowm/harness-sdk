# Changelog Sync — operations

The changelog pages on strandsagents.com are built from one file per release. Those files are generated, not hand-written, so they don't live on `main`:

| What | Where | Who writes it |
|---|---|---|
| Generated release files | `changelog/<product>/<release>.md` on the `changelog/data` branch | `changelog-sync.yml`, pushing directly with `GITHUB_TOKEN` |
| Curated highlights and notes | `site/src/content/changelog-curated/<product>/<release>.md` on `main` | People, in normal reviewed PRs |

Before every build and dev server, `npm run changelog:fetch` (`site/scripts/changelog/fetch.ts`) shallow-fetches the `changelog/data` branch, lays the curated files over it, and writes the result to `site/.build/changelog`, which the `changelog` content collection reads. The fetch is a plain `git fetch`, so it needs no token and doesn't count against GitHub API rate limits.

## Why generated files are cached at all

Each release file comes from the GitHub API: a compare between the release tag and the previous one, then a lookup per commit for its PR, and the PR's labels and changed files (which decide the stream, such as Python SDK or TypeScript SDK). That's about three API calls per commit. Regenerating every release on every build would need thousands of calls, well over `GITHUB_TOKEN`'s hourly limit, and past releases never change. So each release is generated once and kept on the data branch.

## When it runs

`changelog-sync.yml` generates the file for every published release of harness-sdk, evals, box, and shell that doesn't have one yet:

- after each harness-sdk release (the release workflows dispatch it),
- every 2 hours, as a backstop and to pick up evals, box, and shell releases, which can't dispatch it from their own repositories,
- at the start of every **Docs: Deploy to GitHub Pages** run, so a deploy never ships without a release's changelog.

Nothing waits on a person. To publish a release's changelog, run the docs deploy.

The branch name sits under `changelog/` because the "unrecognized branches — block creation" ruleset requires a PR for every branch outside a short list of patterns, and `changelog/**` is one of them. `github-actions[bot]` can push to it directly, as it does to `gh-pages`.

## Release process

1. Run the release workflow.
2. Run **Docs: Deploy to GitHub Pages**.

## Curating a release

To add a summary or longer notes to a release, open a PR on `main` that adds `site/src/content/changelog-curated/<product>/<release>.md`, using the same path as the release file on the data branch (for example `box/v0.1.0.md`):

```markdown
---
highlights: |
  One paragraph shown above the list of changes.
---

Optional markdown notes, shown below the list of changes.
```

Both parts are optional. Only `highlights` is allowed in the frontmatter, because every other field comes from the generated file. A curated file for a release that hasn't synced yet is skipped with a warning, so it can merge ahead of the release.

## Local development

`npm run dev` and `npm run build` fetch the data branch for you. To work offline, or against a local checkout of the data branch:

```bash
git worktree add ../changelog-data origin/changelog/data
CHANGELOG_DATA_SOURCE=../changelog-data npm run dev
```

If the fetch fails but an earlier `.build/changelog` exists, the build keeps it and warns.

To generate files yourself, run the sync against the fetched checkout (it writes to `.build/changelog-data` unless `--data-dir` says otherwise):

```bash
npm run changelog:fetch
npm run changelog:sync -- --mode backfill --skip-existing --source-repo strands-agents/box
```

## Forks

The fetch reads `$GITHUB_REPOSITORY`'s `changelog/data` branch when that repository has one, then upstream's, so a fork's own builds pick up its own data branch. Set `CHANGELOG_DATA_REPOSITORY=<owner/name>` to read only one repository. The 2-hourly schedule runs only upstream; a fork can dispatch `Changelog: Sync` by hand.

## Recovery

- **Missed release**: dispatch `Changelog: Sync`, wait for the 2-hourly run, or run the docs deploy, which syncs first.
- **Re-render a synced release**: dispatch `Changelog: Sync` with its tag.
- **Bad generated file**: dispatch `Changelog: Sync` with its tag to regenerate it, or fix it with a commit to `changelog/data`. A curated file on `main` overrides its highlights and notes.
- **GitHub API down during a deploy**: run the deploy with `skip_changelog_sync` checked. It publishes whatever the data branch already has.
- **Data branch missing** (for example in a new fork): create it with one commit holding `changelog/<product>/<release>.md` files, such as a copy of upstream's branch: `git fetch https://github.com/strands-agents/harness-sdk changelog/data && git push origin FETCH_HEAD:refs/heads/changelog/data`.
