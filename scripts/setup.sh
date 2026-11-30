#!/bin/sh
# ตั้งค่าครั้งแรกหลัง clone และหลังแก้ wiki.yaml (รันซ้ำได้):
# environment (.venv ด้วย uv) + dependency ของ pack ที่เปิด + git hooks + skill + index.md
set -e
cd "$(dirname "$0")/.."

enabled_packs() {
  sh scripts/py -c "import sys; sys.path.insert(0, 'scripts'); from wikilib import load_config, ROOT; print(' '.join(load_config(ROOT)['packs']))"
}

if command -v uv >/dev/null 2>&1; then
  uv sync --quiet                                  # แกนกลาง (ต้องมี pyyaml ก่อนจึงอ่าน wiki.yaml ได้)
  extras=""
  for pack in $(enabled_packs); do
    grep -q "^$pack = " pyproject.toml && extras="$extras --extra $pack"
  done
  # shellcheck disable=SC2086
  [ -z "$extras" ] || uv sync --quiet $extras
else
  echo "ไม่พบ uv ใช้ venv + pip แทน (แนะนำให้ติดตั้ง uv: brew install uv)"
  if [ ! -d .venv ]; then
    (command -v python3 >/dev/null 2>&1 && python3 -m venv .venv) || python -m venv .venv
  fi
  sh scripts/py scripts/deps.py --base | xargs sh scripts/py -m pip install -q
  sh scripts/py scripts/deps.py | xargs sh scripts/py -m pip install -q
fi

git config core.hooksPath .githooks
chmod +x .githooks/* scripts/py 2>/dev/null || true

sh scripts/py scripts/sync_skills.py
sh scripts/py scripts/build_index.py
sh scripts/py scripts/wiki_lint.py --quiet
echo "พร้อมใช้งาน · pack ที่เปิดดูใน wiki.yaml · รันสคริปต์ด้วย: uv run python scripts/<ชื่อ>.py"
