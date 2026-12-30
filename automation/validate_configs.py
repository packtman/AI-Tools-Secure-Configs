#!/usr/bin/env python3
"""Check that configs parse, commented copies match and relative links resolve.

Run from anywhere: python3 automation/validate_configs.py
Needs Python 3.11+ and PyYAML.
"""

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)[^)]*\)|(?:src|href|srcset)=\"([^\"]+)\"")
# Generated from vendor pages, so its links are relative to their sites.
SKIP_LINKS = {"automation/config-discovery/reports/latest-config-discovery.md"}
FENCE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)


def check_config(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".jsonc":
        check_commented_copy(path)
    elif path.suffix == ".json":
        json.loads(text)
    elif path.suffix == ".toml":
        tomllib.loads(text)
    elif path.suffix in {".yaml", ".yml"}:
        list(yaml.safe_load_all(text))
    elif path.suffix == ".sh":
        result = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
        if result.returncode:
            raise ValueError(result.stderr.strip())


def load_plain(text):
    """Parse JSON or JSONC, ignoring whole-line comments and top-level _ keys."""
    lines = (line for line in text.splitlines() if not line.lstrip().startswith("//"))
    data = json.loads("\n".join(lines))
    return {key: value for key, value in data.items() if not key.startswith("_")}


def check_commented_copy(path):
    plain = path.with_suffix(".json")
    if not plain.exists():
        raise ValueError(f"no matching {plain.name}")
    if load_plain(path.read_text(encoding="utf-8")) != load_plain(plain.read_text(encoding="utf-8")):
        raise ValueError(f"differs from {plain.name}")


def broken_links(path):
    text = FENCE.sub("", path.read_text(encoding="utf-8"))
    for match in LINK.finditer(text):
        target = match.group(1) or match.group(2)
        if re.match(r"[a-z][a-z0-9+.-]*:|#|//", target, re.I):
            continue
        # Links such as ../../issues point at GitHub pages, not files.
        if target.startswith("../../") and path.parent == ROOT:
            continue
        file = unquote(target.split("#")[0].split("?")[0])
        if not (path.parent / file).exists():
            yield target


def main():
    files = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split("\0")
    errors, configs, docs = [], 0, 0
    for name in sorted(filter(None, files)):
        path = ROOT / name
        if not path.is_file():
            continue
        if path.suffix in {".json", ".jsonc", ".toml", ".yaml", ".yml", ".sh"}:
            configs += 1
            try:
                check_config(path)
            except (ValueError, yaml.YAMLError) as exc:
                errors.append(f"{name}: {exc}")
        elif path.suffix == ".md" and name not in SKIP_LINKS:
            docs += 1
            errors += [f"{name}: broken link {link}" for link in broken_links(path)]
    for error in errors:
        print(f"ERROR {error}")
    print(f"Checked {configs} configs and {docs} Markdown files, {len(errors)} errors")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
