"""Check the skill's structure: SKILL.md frontmatter, referenced files, and JSON validity."""
import json
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "au-individual-tax-return-prep"
errors = []

text = (SKILL / "SKILL.md").read_text()
m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
if not m:
    errors.append("SKILL.md has no YAML frontmatter")
else:
    fields = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    name = fields.get("name", "").strip()
    desc = fields.get("description", "").strip()
    if name != SKILL.name:
        errors.append(f"frontmatter name {name!r} does not match folder {SKILL.name!r}")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        errors.append("name must be lowercase letters, digits and hyphens, at most 64 characters")
    if not desc or len(desc) > 1024:
        errors.append(f"description must be 1-1024 characters (is {len(desc)})")

for ref in sorted(set(re.findall(r"`((?:references|scripts|assets)/[\w./-]+)`", text))):
    if not (SKILL / ref).exists():
        errors.append(f"SKILL.md refers to missing file {ref}")

for path in SKILL.rglob("*.json"):
    try:
        json.loads(path.read_text())
    except ValueError as e:
        errors.append(f"invalid JSON in {path.relative_to(SKILL)}: {e}")

if errors:
    print("\n".join(f"FAIL: {e}" for e in errors))
    sys.exit(1)
print(f"OK: {SKILL.name} structure is valid")
