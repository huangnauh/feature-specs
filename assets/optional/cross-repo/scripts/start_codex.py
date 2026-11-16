#!/usr/bin/env python3
"""Start Codex in this workspace with write access to its mapped member checkouts."""

import argparse
import json
import os
import shlex
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Print the command without starting Codex.")
    parser.add_argument("codex_args", nargs=argparse.REMAINDER, help="Pass arguments after -- to Codex.")
    args = parser.parse_args()
    workspace = Path(__file__).resolve().parents[1]
    try:
        repositories = json.loads((workspace / "repositories.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.error(f"cannot read repositories.json: {error}")
    if not isinstance(repositories, dict) or not repositories:
        parser.error("repositories.json must be a non-empty object mapping names to checkout paths")

    command = ["codex", "--cd", str(workspace), "--sandbox", "workspace-write"]
    for name, path in repositories.items():
        if not name.strip() or not isinstance(path, str) or not path.strip():
            parser.error("each repository needs a non-empty name and a string checkout path")
        root = (workspace / Path(path).expanduser()).resolve()
        if not root.is_dir() or not (root / ".git").exists():
            parser.error(f"member checkout is missing or has no .git entry: {name} -> {root}")
        command.extend(["--add-dir", str(root)])

    forwarded = args.codex_args
    if forwarded[:1] == ["--"]:
        forwarded = forwarded[1:]
    command.extend(forwarded)
    if args.dry_run:
        print(shlex.join(command))
        return
    os.execvp(command[0], command)


if __name__ == "__main__":
    main()
