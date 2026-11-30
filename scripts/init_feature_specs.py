#!/usr/bin/env python3
"""Safely initialize project specs or an optional cross-repository workspace."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize evidence-driven specs without overwriting differing files."
    )
    parser.add_argument(
        "repo_root",
        nargs="?",
        default=".",
        help="Project or coordination workspace root (default: current directory).",
    )
    parser.add_argument(
        "--cross-repo",
        action="store_true",
        help="Also create coordination guidance, a member map, an index, and a Codex launcher.",
    )
    parser.add_argument(
        "--herdr",
        action="store_true",
        help="Include optional Herdr member-tab tooling (requires --cross-repo).",
    )
    parser.add_argument(
        "--paseo",
        action="store_true",
        help="Include optional Paseo native-agent guidance (requires --cross-repo).",
    )
    parser.add_argument(
        "--repo",
        action="append",
        default=[],
        metavar="NAME=PATH",
        help="Member checkout; repeat per member. Relative paths resolve from the workspace root.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report planned changes without creating files.",
    )
    args = parser.parse_args()
    if args.herdr and not args.cross_repo:
        parser.error("--herdr requires --cross-repo")
    if args.paseo and not args.cross_repo:
        parser.error("--paseo requires --cross-repo")
    if args.repo and not args.cross_repo:
        parser.error("--repo requires --cross-repo")
    if args.cross_repo and not args.repo:
        parser.error("--cross-repo requires at least one --repo NAME=PATH")
    return args


def member_map(entries: list[str], workspace: Path) -> dict[str, str]:
    repositories: dict[str, str] = {}
    for entry in entries:
        name, separator, raw_path = entry.partition("=")
        name = name.strip()
        if not separator or not name or not raw_path.strip():
            raise ValueError(f"expected --repo NAME=PATH, got: {entry}")
        if name in repositories:
            raise ValueError(f"duplicate repository name: {name}")
        path = Path(raw_path).expanduser()
        root = (workspace / path).resolve()
        if root == workspace:
            raise ValueError(f"coordination root cannot also be a member checkout: {name}")
        if not root.is_dir() or not (root / ".git").exists():
            raise ValueError(f"member checkout is missing or has no .git entry: {name} -> {root}")
        repositories[name] = os.path.relpath(root, workspace)
    return repositories


def main() -> int:
    args = parse_args()
    repo_root = Path(args.repo_root).expanduser().resolve()
    if (not args.cross_repo and not repo_root.is_dir()) or (repo_root.exists() and not repo_root.is_dir()):
        print(f"error: repository root is not a directory: {repo_root}", file=sys.stderr)
        return 2

    skill_root = Path(__file__).resolve().parent.parent
    asset_roots = [(skill_root / "assets" / "specs", Path("specs"))]
    files: dict[Path, bytes] = {}
    if args.cross_repo:
        try:
            repositories = member_map(args.repo, repo_root)
        except ValueError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        asset_roots.append((skill_root / "assets" / "optional" / "cross-repo", Path(".")))
        if args.herdr:
            asset_roots.append((skill_root / "assets" / "optional" / "herdr", Path(".")))
        if args.paseo:
            asset_roots.append((skill_root / "assets" / "optional" / "paseo", Path(".")))
        files[Path("repositories.json")] = (
            json.dumps(repositories, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        ).encode("utf-8")

    for source_root, prefix in asset_roots:
        if not source_root.is_dir():
            print(f"error: bundled assets are missing: {source_root}", file=sys.stderr)
            return 2
        for source in sorted(path for path in source_root.rglob("*") if path.is_file()):
            files[prefix / source.relative_to(source_root)] = source.read_bytes()

    conflicts: list[Path] = []
    unchanged: list[Path] = []
    pending: list[tuple[Path, bytes]] = []

    for relative, content in sorted(files.items()):
        target = repo_root / relative
        if target.exists():
            if target.is_file() and target.read_bytes() == content:
                unchanged.append(target)
            else:
                conflicts.append(target)
        else:
            blocked = next((parent for parent in target.parents if parent.exists() and not parent.is_dir()), None)
            if blocked is not None:
                conflicts.append(blocked)
            else:
                pending.append((target, content))

    if conflicts:
        print("error: refusing to overwrite differing paths:", file=sys.stderr)
        for target in sorted(set(conflicts)):
            print(f"  {target}", file=sys.stderr)
        return 2

    action = "would create" if args.dry_run else "created"
    for target, content in pending:
        if not args.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        print(f"{action}: {target}")

    for target in unchanged:
        print(f"unchanged: {target}")

    if not pending:
        print("feature specs are already initialized")
    elif not args.dry_run:
        if args.cross_repo:
            print("next: adapt workspace guidance, register existing features, and connect member navigation")
        else:
            print("next: adapt specs/README.md and add a project AGENTS.md routing rule if needed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
