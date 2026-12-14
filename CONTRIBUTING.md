# Contributing

Thanks for helping improve Monch Humanize.

## Reporting a problem

Open an [issue](https://github.com/asimonchyk/monch-humanize/issues/new/choose). The most useful reports include:

- the text you gave Claude (or a short excerpt),
- what you got back,
- what you expected instead.

Please remove anything private from the text before posting it.

## Changing the skill

The whole plugin is one instruction file: [`skills/humanize-ai-text/SKILL.md`](skills/humanize-ai-text/SKILL.md).

1. Fork the repository and create a branch.
2. Edit the skill, then test it locally in Claude Code:
   ```
   /plugin marketplace add ./path/to/your/clone
   /plugin install monch-humanize@monch-plugins
   ```
   Try it on a few real drafts and compare before and after.
3. Add a line under **Unreleased** in [`CHANGELOG.md`](CHANGELOG.md).
4. Open a pull request that describes the change and shows one before/after example.

Keep changes focused: one idea per pull request is easier to review.

## Releases

Maintainers bump `version` in both `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`, move the **Unreleased** entries under the new version in the changelog, and tag the commit `vX.Y.Z`. CI checks that these versions match.
