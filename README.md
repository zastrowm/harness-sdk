# changelog-data

Generated release notes for the [strandsagents.com changelog](https://strandsagents.com/changelog/).

The `Changelog: Sync` workflow writes this branch. It runs after each release, every 2 hours, and before each docs deploy. Don't edit these files by hand; the next sync can overwrite them.

- `changelog/<product>/<release>.md`: one file per published release, built from the GitHub compare API and each PR's labels and changed files.

To add a summary or notes to a release, add `site/src/content/changelog-curated/<product>/<release>.md` on `main` in a normal PR. The site build lays that file over the generated one. See `.github/workflows/CHANGELOG-SYNC.md` on `main`.
