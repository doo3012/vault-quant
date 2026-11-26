#!/bin/sh
# ตั้งค่าครั้งแรกหลัง clone (รันซ้ำได้): venv + dependency, git hooks, skill ของ pack ที่เปิด, index.md
set -e
cd "$(dirname "$0")/.."

if [ ! -d .venv ]; then
  (command -v python3 >/dev/null 2>&1 && python3 -m venv .venv) || python -m venv .venv
fi
sh scripts/py -m pip install -q -r requirements.txt
# dependency ของ pack ที่เปิดใน wiki.yaml
for pack in $(sh scripts/py -c "import sys; sys.path.insert(0, 'scripts'); from wikilib import load_config, ROOT; print(' '.join(load_config(ROOT)['packs']))"); do
  [ -f "packs/$pack/requirements.txt" ] && sh scripts/py -m pip install -q -r "packs/$pack/requirements.txt"
done

git config core.hooksPath .githooks
chmod +x .githooks/* scripts/py 2>/dev/null || true

sh scripts/py scripts/sync_skills.py
sh scripts/py scripts/build_index.py
sh scripts/py scripts/wiki_lint.py --quiet
echo "พร้อมใช้งาน · pack ที่เปิดดูใน wiki.yaml · เปิด agent ที่ root ของ vault ได้เลย"
