# Monch Humanize

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Turn stiff, AI-sounding drafts into writing that reads like a person wrote it, without changing what the text says.

Monch Humanize adds one skill, **humanize-ai-text**, to Claude. Paste a draft and ask Claude to humanize it, de-AI it, or make it sound more natural. Claude rewrites it in clear, natural language and keeps every fact, argument and intention from the original.

## What it does

- **Removes robotic patterns**: repetitive sentence openings, piled-up transitions ("Moreover", "Furthermore"), generic introductions and conclusions that only restate the point.
- **Fixes common AI tells** where they hurt the text: inflated words such as "delve", "leverage" or "tapestry", stock framings such as "It's not just X, it's Y", reflexive groups of three, heavy em dash use, and bullet lists that should be prose.
- **Varies rhythm and vocabulary** so the text flows the way people actually write.
- **Adapts to context**: academic, professional, conversational, creative or informal, keeping technical terms where they are needed.
- **Preserves meaning**: it never invents facts, statistics, references, examples or personal experiences, and it keeps roughly the original length.
- **Works in any language**: the rewrite stays in the language of the original.

## How to use it

After installing, just ask in any conversation:

- "Humanize this text: …"
- "Make this paragraph sound less like AI."
- "De-AI my cover letter but keep it formal."

Claude replies with three parts:

1. **Humanized Text**: the full rewrite.
2. **Key Improvements**: a short note on the most important changes.
3. **Meaning Preservation**: confirmation that the meaning was kept, with anything changed or dropped flagged.

You can add your own instructions, such as a tone, a target length or an audience, and Claude follows them.

## Installation

**From the Claude plugin directory:** open Customize in Claude, find *Monch Humanize* and add it.

**In Claude Code, from this repository's marketplace:**

```
/plugin marketplace add asimonchyk/monch-humanize
/plugin install monch-humanize@monch-plugins
```

On Claude Code 2.1.275 or later you can do it in one step:

```
/plugin install monch-humanize --marketplace https://github.com/asimonchyk/monch-humanize.git
```

## What runs on your machine

Nothing. This plugin contains a single instruction file, [skills/humanize-ai-text/SKILL.md](skills/humanize-ai-text/SKILL.md). It runs no code, has no hooks or scripts, connects to no external services or MCP servers, uses no network, and stores nothing. The text you ask Claude to rewrite is handled by Claude like any other message in your conversation. See [PRIVACY.md](PRIVACY.md) and [SECURITY.md](SECURITY.md).

## Limitations

The goal is clear, natural writing, not evading AI detectors; no rewrite is guaranteed to pass any detection tool. Please follow the rules of your school, employer or publisher about disclosing AI assistance.

## Support

Report issues or suggest improvements at https://github.com/asimonchyk/monch-humanize/issues. Security problems: see [SECURITY.md](SECURITY.md).

## Contributing

Suggestions and before/after examples are welcome: open an issue or a pull request that changes [SKILL.md](skills/humanize-ai-text/SKILL.md). See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

MIT © 2026 Aliaksandr Simonchyk. See [LICENSE](LICENSE).
