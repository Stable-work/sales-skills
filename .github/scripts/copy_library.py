"""Write the published library into this repository: README.md, LICENSE and skills/<slug>/SKILL.md.

The files come from the library itself (https://stableos.ai/skills), so this copy never drifts from the site.
Only those three kinds of path are ever written. A skill that is taken down is removed here too.
"""
import json
import os
import re
import shutil
import sys
import urllib.request

SOURCE = "https://api.stableos.ai/api/v1/library/repo.json"
ALLOWED = re.compile(r"^(README\.md|LICENSE|skills/[a-z0-9-]{1,80}/SKILL\.md)$")

req = urllib.request.Request(SOURCE, headers={"User-Agent": "sales-skills-repo-copy"})
with urllib.request.urlopen(req, timeout=60) as resp:
    files = json.load(resp)["files"]

bad = [p for p in files if not ALLOWED.match(p)]
if bad or "README.md" not in files:
    sys.exit(f"Refusing to write unexpected files: {bad or 'no README.md'}")

if os.path.isdir("skills"):
    shutil.rmtree("skills")
for path, text in files.items():
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
print(f"wrote {sum(1 for p in files if p.endswith('SKILL.md'))} skills")
