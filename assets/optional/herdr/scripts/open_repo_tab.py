#!/usr/bin/env python3
"""Open or reuse a member agent tab; always leave the tab and conversation open."""

import argparse
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys


def herdr(*arguments):
    result = subprocess.run(["herdr", *arguments], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout).strip())
    response = json.loads(result.stdout) if result.stdout.strip() else {}
    if "error" in response:
        raise RuntimeError(str(response["error"]))
    return response.get("result", {})


def string_list(settings, key):
    value = settings.get(key, [])
    if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
        raise ValueError(f"{key} must be an array of non-empty strings")
    return value


def agent_settings(workspace, kind):
    configuration_directory = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
    host_config = (configuration_directory.expanduser() / "feature-specs/herdr.json").resolve()
    paths = [workspace / "herdr.json"]
    if host_config.exists():
        paths.append(host_config)
    settings = {}
    for path in paths:
        config = json.loads(path.read_text(encoding="utf-8"))
        agents = config["agents"]
        if not isinstance(agents, dict) or not isinstance(agents.get(kind, {}), dict):
            raise ValueError(f"agents and selected agent settings must be objects: {path}")
        settings.update(agents.get(kind, {}))
    return settings, paths


def override_native_option(arguments, option, value, short_option=None):
    configured_args = iter(arguments)
    result = []
    for argument in configured_args:
        if argument == option or (short_option is not None and argument == short_option):
            next(configured_args, None)
        elif argument.startswith(option + "=") or (short_option is not None and argument.startswith(short_option)):
            continue
        else:
            result.append(argument)
    return [*result, option, value]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", required=True, help="Explicit Herdr workspace ID.")
    parser.add_argument("--repo", required=True, help="Repository name from repositories.json.")
    parser.add_argument("--agent", choices=["codex", "claude"], default="codex")
    parser.add_argument("--model", help="Model for a new agent only; overrides configured model arguments.")
    parser.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"],
                        help="Claude effort for a new agent; defaults to max unless native args set it.")
    parser.add_argument("--prompt", help="Optional task for a ready agent; waits for a settled state.")
    parser.add_argument("--timeout-ms", type=int, default=60000)
    parser.add_argument("--dry-run", action="store_true", help="Describe the launch without calling Herdr.")
    args = parser.parse_args()
    outcome = {"workspace_id": args.workspace, "kept_open": True}

    try:
        if not 3000 < args.timeout_ms <= 300000:
            raise ValueError("--timeout-ms must be greater than 3000 and at most 300000")
        if args.model is not None and not args.model.strip():
            raise ValueError("--model must be non-empty")
        if args.effort is not None and args.agent != "claude":
            raise ValueError("--effort requires --agent claude")
        workspace = Path(__file__).resolve().parents[1]
        repositories = json.loads((workspace / "repositories.json").read_text(encoding="utf-8"))
        if not isinstance(repositories, dict) or args.repo not in repositories:
            raise ValueError(f"unknown member repository: {args.repo}")
        path = repositories[args.repo]
        if not isinstance(path, str) or not path.strip():
            raise ValueError("member checkout path must be a non-empty string")
        checkout = (workspace / Path(path).expanduser()).resolve()
        if not checkout.is_dir() or not (checkout / ".git").exists():
            raise ValueError(f"member checkout is missing or has no .git entry: {checkout}")
        settings, config_paths = agent_settings(workspace, args.agent)
        outcome["config_files"] = [str(path) for path in config_paths]
        preparation = string_list(settings, "before_start")
        native_args = string_list(settings, "args")
        if args.model is not None:
            native_args = override_native_option(native_args, "--model", args.model,
                                                 "-m" if args.agent == "codex" else None)
        if args.agent == "codex":
            native_args = ["--cd", str(checkout), "--add-dir", str(workspace), *native_args]
        else:
            if args.effort is not None:
                native_args = override_native_option(native_args, "--effort", args.effort)
            elif not any(argument == "--effort" or argument.startswith("--effort=") for argument in native_args):
                native_args.extend(["--effort", "max"])
            native_args = ["--add-dir", str(workspace), *native_args]
        label = f"fs:{args.repo}:{args.agent}"
        outcome.update(repository=args.repo, cwd=str(checkout), agent=args.agent)
        if args.dry_run:
            outcome.update(label=label, before_start=preparation, native_args=native_args, prompt=args.prompt)
            print(json.dumps(outcome, ensure_ascii=False, indent=2))
            return 0
        if os.environ.get("HERDR_ENV") != "1":
            raise ValueError("run inside a Herdr-managed pane (HERDR_ENV=1)")

        tabs = herdr("tab", "list", "--workspace", args.workspace)["tabs"]
        matches = [tab for tab in tabs if tab.get("label") == label]
        if len(matches) > 1:
            raise ValueError(f"multiple tabs match {label}; select the intended tab manually")
        outcome["reused_tab"] = bool(matches)
        if matches:
            tab_id = matches[0]["tab_id"]
            outcome["tab_id"] = tab_id
            panes = herdr("pane", "list", "--workspace", args.workspace)["panes"]
            panes = [pane for pane in panes if pane["tab_id"] == tab_id]
            if len(panes) != 1:
                raise ValueError("managed tab has multiple or missing panes; inspect it manually")
            pane_id = panes[0]["pane_id"]
        else:
            created = herdr("tab", "create", "--workspace", args.workspace, "--cwd", str(checkout),
                            "--label", label, "--no-focus")
            tab_id = created["tab"]["tab_id"]
            pane_id = created["root_pane"]["pane_id"]
            outcome["tab_id"] = tab_id
        outcome["pane_id"] = pane_id

        agents = herdr("agent", "list")["agents"]
        agent = next((item for item in agents if item.get("pane_id") == pane_id), None)
        outcome["reused_agent"] = agent is not None
        if agent is not None:
            if agent.get("agent") != args.agent or Path(agent["cwd"]).resolve() != checkout:
                raise ValueError("existing agent kind or cwd differs; inspect the retained tab")
        else:
            process = herdr("pane", "process-info", "--pane", pane_id)["process_info"]
            shell_pid = process["shell_pid"]
            foreground = process["foreground_processes"]
            shell = next((item for item in foreground if item.get("pid") == shell_pid), None)
            if process.get("foreground_process_group_id") != shell_pid or shell is None:
                raise ValueError("pane is not an available foreground shell; tab retained")
            if Path(shell["cwd"]).resolve() != checkout:
                raise ValueError("shell cwd differs from the member checkout; tab retained")
            for command in preparation:
                marker = "FS_BOOTSTRAP_" + secrets.token_hex(12)
                shell_code = ("{\n" + command + "\n}\nfs_bootstrap_status=$?\n"
                              + f"printf '\\n{marker}:%s\\n' \"$fs_bootstrap_status\"")
                herdr("pane", "run", pane_id, shell_code)
                completed = herdr("pane", "wait-output", pane_id, "--regex", f"^{marker}:[0-9]+$",
                                  "--timeout", str(args.timeout_ms))
                if completed["matched_line"].rsplit(":", 1)[1] != "0":
                    raise RuntimeError("agent preparation failed; agent not started and tab retained")
            name = "fs-" + args.agent + "-" + secrets.token_hex(6)
            outcome["agent_name"] = name
            started = herdr("agent", "start", name, "--kind", args.agent, "--pane", pane_id,
                            "--timeout", str(args.timeout_ms), "--", *native_args)
            agent = started["agent"]

        outcome["agent_name"] = agent.get("name") or outcome.get("agent_name")
        outcome["agent_status"] = agent["agent_status"]
        if (args.model is not None or args.effort is not None) and outcome["reused_agent"]:
            option = "--model" if args.model is not None else "--effort"
            raise ValueError(f"{option} only applies when starting a new agent; "
                             "existing conversation retained; no prompt submitted")
        if args.prompt is not None:
            if agent["agent_status"] not in ["idle", "done"] or agent.get("interactive_ready") is False:
                raise RuntimeError("agent is not ready for a new task; no prompt submitted; tab retained")
            prompted = herdr("agent", "prompt", pane_id, args.prompt, "--wait", "--timeout",
                             str(args.timeout_ms))
            outcome["agent_status"] = prompted["agent"]["agent_status"]
            outcome["prompt_submitted"] = True
        print(json.dumps(outcome, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
        outcome["error"] = str(error)
        print(json.dumps(outcome, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
