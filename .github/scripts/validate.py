"""Check plugin manifests, skill frontmatter and changelog are consistent."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
errors = []

plugin = json.loads((root / ".claude-plugin/plugin.json").read_text())
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())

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

if f"## [{version}]" not in (root / "CHANGELOG.md").read_text():
    errors.append(f"CHANGELOG.md has no section for {version}")

for skill in (root / "skills").glob("*/SKILL.md"):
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
print(f"OK: monch-humanize {version}")
