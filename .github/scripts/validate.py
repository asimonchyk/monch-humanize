"""Check plugin manifests, hooks, rules, skill frontmatter and changelog are consistent.

Generic for Monch plugin repos: checks for hooks/hooks.json and rules/default.json
run only when those files exist.
"""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
errors = []


def load(rel, required=True):
    path = root / rel
    if not path.is_file():
        if required:
            errors.append(f"{rel}: missing")
        return {}
    try:
        return json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001
        errors.append(f"{rel}: {e}")
        return {}


plugin = load(".claude-plugin/plugin.json")
market = load(".claude-plugin/marketplace.json")
hooks = load("hooks/hooks.json", required=False)
rules = load("rules/default.json", required=False)

version = plugin.get("version", "")
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    errors.append(f"plugin.json version is not semver: {version!r}")

entry = next((p for p in market.get("plugins", []) if p.get("name") == plugin.get("name")), None)
if entry is None:
    errors.append(f"marketplace.json has no entry named {plugin.get('name')!r}")
elif entry.get("version") != version:
    errors.append(f"version mismatch: plugin.json {version}, marketplace.json {entry.get('version')}")

icon = plugin.get("icon")
if icon and not (root / icon).is_file():
    errors.append(f"icon not found: {icon}")

changelog = root / "CHANGELOG.md"
if not changelog.is_file() or f"## [{version}]" not in changelog.read_text():
    errors.append(f"CHANGELOG.md has no section for {version}")

for groups in hooks.get("hooks", {}).values():
    for group in groups:
        for h in group.get("hooks", []):
            for script in re.findall(r"\}\"?/(\S+?\.(?:py|sh|js|mjs))", h.get("command", "")):
                if not (root / script).is_file():
                    errors.append(f"hooks.json: script not found: {script}")

names = {layer.get("name") for layer in rules.get("layers", [])}
for layer in rules.get("layers", []):
    for rx in layer.get("imports", []):
        try:
            re.compile(rx)
        except re.error as e:
            errors.append(f"rules/default.json layer {layer.get('name')}: bad regex {rx!r}: {e}")
    for dep in layer.get("may_import", []):
        if dep not in names:
            errors.append(f"rules/default.json layer {layer.get('name')}: unknown layer {dep!r} in may_import")
for rule in rules.get("forbid", []):
    for key in ("pattern", "when", "require"):
        if key in rule:
            try:
                re.compile(rule[key])
            except re.error as e:
                errors.append(f"rules/default.json rule {rule.get('id')}: bad {key} regex: {e}")

for skill in sorted((root / "skills").glob("*/SKILL.md")):
    text = skill.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{skill.relative_to(root)}: missing frontmatter")
        continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(\S+)", fm, re.M)
    if not name or name.group(1) != skill.parent.name:
        errors.append(f"{skill.relative_to(root)}: name must match folder {skill.parent.name!r}")
    if not re.search(r"^description:\s*\S", fm, re.M):
        errors.append(f"{skill.relative_to(root)}: missing description")

tag = sys.argv[1] if len(sys.argv) > 1 else ""
if tag.startswith("v") and tag[1:] != version:
    errors.append(f"tag {tag} does not match version {version}")

for e in errors:
    print(f"::error::{e}")
if errors:
    sys.exit(1)
print(f"OK: {plugin.get('name')} {version}")
