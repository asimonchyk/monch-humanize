# Contributing

Thanks for helping improve Monch Humanize.

## Reporting a problem or suggesting a change

Open an [issue](https://github.com/asimonchyk/monch-humanize/issues/new/choose). For a rewrite that went wrong, include the input text, what Claude returned and what you expected. Before/after examples are the most useful thing you can send. Remove anything private first.

Security problems go through [private vulnerability reporting](https://github.com/asimonchyk/monch-humanize/security/advisories/new), not public issues.

## What's where

| Path | What it is |
| --- | --- |
| `skills/humanize-ai-text/SKILL.md` | The skill: everything Claude follows when humanizing text. |
| `.claude-plugin/plugin.json` | Plugin manifest: name, version, description, links. |
| `.claude-plugin/marketplace.json` | Lets this repository act as its own plugin marketplace. |
| `.claude-plugin/icon.png` | Plugin icon (512×512). |
| `.github/scripts/validate.py` | Checks manifests, versions, the icon, skill front matter and the changelog. Runs in CI. |

## Testing locally

1. Clone your fork.
2. In Claude Code, run `/plugin marketplace add ./path/to/clone`, then `/plugin install monch-humanize@monch-plugins`.
3. Ask Claude to humanize a few drafts of different kinds (formal, casual, technical, non-English) and check that the meaning is kept.
4. Run `python3 .github/scripts/validate.py` and `claude plugin validate .`.

## Changelog

Add a line under **Unreleased** in [CHANGELOG.md](CHANGELOG.md) for every change users would notice.

## Releasing (maintainer)

1. Bump `version` in `.claude-plugin/plugin.json` and in the plugin entry of `.claude-plugin/marketplace.json`.
2. Move the **Unreleased** notes into a new version section with today's date and update the compare links.
3. Run `python3 .github/scripts/validate.py` and `claude plugin validate .`.
4. Commit, push to `main`, and tag `v<version>`.

By contributing you agree that your contributions are licensed under the [MIT License](LICENSE) and that you follow the [Code of Conduct](CODE_OF_CONDUCT.md).
