# Maintaining Curious Life

Write project documentation in English. Keep this repository independent. Only publish deliberately reviewed, portable methods, synthetic examples and public sources. No personal context, raw logs, account IDs, private links, user profiles, secrets or credentials. Never add automated publication, telemetry or live scheduling as a side effect of building a release.

Edit the source skill folders under `plugins/curious-life/skills`. Keep the name aligned with its folder. Add reader-facing examples to `catalog.json`. A recurring method also needs exactly two text blocks in its `routines/` card, covering one-time and repeated use. Keep schedule settings separate. Update the dates and version in the manifest and change log when behavior changes.

From the root, run `python3 tools/package.py` and `python3 tools/package.py --check` with Python 3.10 or newer. Run `node tools/check-guide.cjs` with Node 20 or newer. Review the generated files and read each scenario in [EXAMPLES.md](EXAMPLES.md). Inspect the Git diff including every archive member before release. Never install a release into someone’s daily environment during a test.

Test the exact commands in [SETUP.md](SETUP.md) from a clean copy in an isolated Codex profile. Check that the plugin appears as available, then installed and enabled. Compare the cached skill files with the release copy.
