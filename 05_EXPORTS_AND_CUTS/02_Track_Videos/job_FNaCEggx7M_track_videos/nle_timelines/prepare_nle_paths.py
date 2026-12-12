#!/usr/bin/env python3
"""
Replace __REPO_ROOT__ placeholders in NLE templates with this machine's local repository path,
writing gitignored *_LOCAL.fcpxml / *_LOCAL.xml / *_LOCAL.otio files with zero Media Offline errors.
Supports `--mode proxy` (default if .autotube/proxy_map.json exists) or `--mode original` for
Resolve/Premiere XML/OTIO templates while preserving FCPXML dual-media <media-rep> tags.
"""
import argparse
import json
from pathlib import Path
from urllib.parse import quote

TEMPLATE_SUFFIXES = (".fcpxml", ".xml", ".otio")


def find_repo_root(start: Path) -> Path:
    cur = start.resolve()
    for candidate in [cur, *cur.parents]:
        if (candidate / ".git").exists() or (candidate / ".autotube").exists():
            return candidate
    # Fallback: 2 levels up from 04_EDIT_PROJECTS/02_FCPXML_Interchange
    return cur.parents[1] if len(cur.parents) >= 2 else cur


def load_proxy_pairs(repo_root: Path) -> list[tuple[str, str]]:
    pm_path = repo_root / ".autotube" / "proxy_map.json"
    if not pm_path.exists():
        return []
    try:
        data = json.loads(pm_path.read_text(encoding="utf-8"))
        pairs = []
        for e in data.get("entries") or []:
            orig = str(e.get("original_rel_path") or "").lstrip("/")
            prox = str(e.get("proxy_rel_path") or "").lstrip("/")
            if orig and prox and orig != prox:
                pairs.append((orig, prox))
        return pairs
    except Exception:
        return []


def main():
    parser = argparse.ArgumentParser(description="Prepare local NLE paths for autoTube timelines.")
    parser.add_argument("--mode", choices=["auto", "proxy", "original"], default="auto")
    args = parser.parse_args()

    here = Path(__file__).resolve().parent
    repo_root = find_repo_root(here)
    posix_root = repo_root.as_posix().rstrip("/")
    uri_root = quote(posix_root, safe="/:")
    proxy_pairs = load_proxy_pairs(repo_root)
    mode = "proxy" if (args.mode == "auto" and proxy_pairs) else ("original" if args.mode == "auto" else args.mode)

    updated = []
    for p in sorted(here.iterdir()):
        if not p.is_file() or p.suffix not in TEMPLATE_SUFFIXES:
            continue
        if p.stem.endswith("_LOCAL"):
            continue
        raw = p.read_text(encoding="utf-8")
        if "__REPO_ROOT__" not in raw:
            continue
        replaced = raw
        # For single-rep Resolve/Premiere XML and OTIO, swap original <-> proxy paths when requested
        if p.suffix in (".xml", ".otio") and proxy_pairs:
            for orig, prox in proxy_pairs:
                if mode == "proxy":
                    replaced = replaced.replace(f"__REPO_ROOT__/{orig}", f"__REPO_ROOT__/{prox}")
                elif mode == "original":
                    replaced = replaced.replace(f"__REPO_ROOT__/{prox}", f"__REPO_ROOT__/{orig}")
        replaced = replaced.replace("file://__REPO_ROOT__", f"file://{uri_root}").replace("__REPO_ROOT__", posix_root)
        out_p = p.with_name(f"{p.stem}_LOCAL{p.suffix}")
        out_p.write_text(replaced, encoding="utf-8")
        updated.append(out_p.name)

    print(f"Prepared {len(updated)} local NLE file(s) (mode={mode}) for repo root {posix_root}:")
    for name in updated:
        print(f"  - {name}")


if __name__ == "__main__":
    main()
