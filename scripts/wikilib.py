"""Shared helpers: find the vault, read wiki.yaml, merge the schema layers, read notes.

A vault is a clone of llm-wiki-base. Its behaviour comes from three kinds of layer, merged in order:
core/  ->  packs/<name>/ for every pack listed in wiki.yaml  ->  local/ (owned by the vault).
Each layer may hold schema.yaml, skills/, agents/, templates/, AGENTS.md and lint_rules.py.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
# Folders that never hold wiki notes.
SKIP_DIRS = {"core", "packs", "local", "scripts", "templates", "node_modules", "raw", "assets", "data",
             ".obsidian", ".claude", ".agents", ".git", ".githooks", ".venv", "venv"}
# index.md is generated from the notes (scripts/build_index.py), so it is never linted.
GENERATED = {"index.md"}
# Files at the vault root that link to notes but do not count as inbound links.
ROOT_FILES = {"index.md", "log.md"}
# Documentation at the vault root: not notes, never linted.
ROOT_DOCS = {"README.md", "AGENTS.md", "AGENTS.packs.md", "CLAUDE.md"}


def load_config(vault: Path) -> dict:
    path = vault / "wiki.yaml"
    config = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}) if path.is_file() else {}
    config["packs"] = list(config.get("packs") or [])
    return config


def layers(vault: Path, packs: list[str] | None = None) -> list[tuple[str, Path]]:
    """(name, dir) of every active layer that exists. A vault without core/ borrows this repo's."""
    base = vault if (vault / "core").is_dir() else ROOT
    if packs is None:
        packs = load_config(vault)["packs"]
    out = [("core", base / "core")]
    for name in packs:
        path = base / "packs" / name
        if not path.is_dir():
            raise SystemExit(f"wiki.yaml: ไม่มี pack '{name}' ใน packs/ (มี: {available_packs(base)})")
        out.append((name, path))
    out.append(("local", vault / "local"))
    return [(name, path) for name, path in out if path.is_dir()]


def available_packs(base: Path = ROOT) -> list[str]:
    return sorted(p.name for p in (base / "packs").iterdir() if p.is_dir()) if (base / "packs").is_dir() else []


def load_schema(vault: Path, packs: list[str] | None = None) -> dict[str, dict]:
    """Merge schema.yaml of every layer. Later layers add types, required fields and enum values."""
    types: dict[str, dict] = {}
    for _, path in layers(vault, packs):
        file = path / "schema.yaml"
        if not file.is_file():
            continue
        for name, spec in ((yaml.safe_load(file.read_text(encoding="utf-8")) or {}).get("types") or {}).items():
            spec = spec or {}
            cur = types.setdefault(name, {"folder": None, "required": [], "recommended": [], "enums": {},
                                          "orphan_ok": False, "stale_after_days": None})
            for key in ("folder", "orphan_ok", "stale_after_days"):
                if key in spec:
                    cur[key] = spec[key]
            for key in ("required", "recommended"):
                cur[key] += [f for f in spec.get(key) or [] if f not in cur[key]]
            for fname, values in (spec.get("enums") or {}).items():
                have = cur["enums"].setdefault(fname, [])
                have += [v for v in ("" if v is None else v for v in values) if v not in have]
    for name, spec in types.items():
        if not spec["folder"]:
            raise SystemExit(f"schema: type '{name}' ไม่มี folder")
    return types


def split_frontmatter(text: str) -> tuple[dict | None, str]:
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    meta = yaml.safe_load(text[3:end]) or {}
    return (meta if isinstance(meta, dict) else None), text[end + 4:]


@dataclass
class Note:
    path: Path
    rel: str
    folder: str            # first path component ("" for files at the vault root)
    text: str
    meta: dict | None = None
    body: str = ""
    yaml_error: str = ""
    links: list[str] = field(default_factory=list)   # wikilink targets as stems

    @property
    def stem(self) -> str:
        return self.path.stem


def read_notes(vault: Path) -> list[Note]:
    notes = []
    for path in sorted(vault.rglob("*.md")):
        parts = path.relative_to(vault).parts
        if SKIP_DIRS.intersection(parts[:-1]) or (len(parts) == 1 and parts[0] in ROOT_DOCS | GENERATED):
            continue
        text = path.read_text(encoding="utf-8")
        note = Note(path, path.relative_to(vault).as_posix(), parts[0] if len(parts) > 1 else "", text)
        try:
            note.meta, note.body = split_frontmatter(text)
        except yaml.YAMLError as exc:
            note.yaml_error = exc.__class__.__name__
        note.links = [t.strip() for t in WIKILINK.findall(text)]
        notes.append(note)
    return notes


def empty(value) -> bool:
    return value is None or value == "" or value == []
